"""Keep editable draw.io geometry and export matching native-text SVG / 200-DPI PNG.

The limited renderer supports the shapes/HTML text used by these three repository
diagrams. It records text overflow instead of silently clipping it. PNG export
uses bundled Node/sharp; set RUNTIME_NODE and RUNTIME_NODE_MODULES if necessary.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree as E

ROOT=Path(__file__).resolve().parents[2]
NAMES=('06_architecture_components','06_etl_data_flow','09_dw_physical_overall')


def card(kicker,title,body):
    return f'<font style="font-size:15px" color="#235eaa"><b>{kicker}</b></font><br><font style="font-size:23px" color="#16273d"><b>{title}</b></font><br><font style="font-size:19px" color="#52647a">'+body+'</font>'


def update(tree,name):
    cells={c.get('id'):c for c in tree.findall('.//mxCell')}
    def set_(key,value): cells[key].set('value',value)
    if name=='06_architecture_components':
        tree.find('.//diagram').set('name','Kiến trúc thành phần G3')
        set_('project','NHÓM 13 / TV3 G3 / 12 FILE 03–06/2025')
        set_('title','Kiến trúc thành phần G3')
        set_('subtitle','Nguồn, xử lý, kho dữ liệu và gói Power BI có cùng version/checksum')
        set_('mac-title','Máy chạy ETL · TV3 / người nhận')
        set_('mac-sub','Python 3.12 · PostgreSQL theo cấu hình đã chốt')
        set_('windows-sub','MVP đã nhận, DAX chờ TV4/TV5')
        set_('source',card('ĐẦU VÀO TV2','Parquet + manifest','data/raw/ · 12 file 03–06/2025<br>Employment v4<br>Accessions / Separations v5<br>Inventory + SHA-256 từng file<br>9.181.290 dòng qua bốn kỳ'))
        set_('python',card('ETL G3','Python pipeline','PyArrow · batch đọc nguồn<br>psycopg · COPY<br>J00/J01/J02<br>J03/J04/J05/J06<br>Config cục bộ, không vào Git'))
        set_('postgres',card('7 SCHEMA','PostgreSQL','raw_meta / staging / ods<br>ref / audit<br>dw · 3 Fact + 3 Dimension<br>mart · 4 bảng tổng hợp<br>run_id + file_id + ordinal'))
        set_('powerbi',card('TV4 / TV5','Power BI Desktop','Restore aggregate 7 bảng<br>Month / agency / category<br>SQL tham chiếu cùng filter<br>K10 chính thức có điều kiện<br>Actual DAX và QA độc lập'))
        set_('scope','Grain và phạm vi theo catalog/SCD đã chốt; nghề, địa điểm và Pay Plan–Grade đang hoãn.')
        set_('repository',card('GÓI BÀN GIAO','Repo GitHub · main + PR theo issue','Mã ETL/DDL/tests, manifest, log, sơ đồ, runbook và checksum.<br>TV3 cung cấp SQL; TV4 điền DAX; TV5 tự kiểm; TV1 chốt bản demo.'))
        set_('footer','Nét đứt: chuyển giao aggregate. Lượt dựng từ Parquet và SQL–DAX có bằng chứng riêng theo người chạy.')
    elif name=='06_etl_data_flow':
        tree.find('.//diagram').set('name','Luồng ETL G3 và checkpoint')
        set_('project','NHÓM 13 / TV3 G3 / 12 FILE 03–06/2025')
        set_('title','Luồng ETL G3 và checkpoint')
        set_('j03',card('REF / ODS → DIM','J03 · Build Dimension','Month / Agency / Category<br>derived_lookup + label_review<br>READY / REVIEW benign hợp lệ<br>HOLD / mã lỗi giữ Unknown<br>Coverage audit gắn SHA nguồn'))
        set_('j05',card('FACT → MART','J05 · Build 4 Mart','Workforce / personnel flows<br>Category cho D2<br>DQ coverage cho K10<br>Aggregate riêng từng Fact<br>Kiểm tổng và grain'))
        set_('j06',card('SOURCE → SQL KPI','J06 · Đối soát bốn kỳ','Source / ODS / Fact / Mart<br>Snapshot vs report/effective<br>84 PASS + 12 DAX PENDING<br>Quality 152 + rerun 17 bảng<br>Log thực đo theo version'))
        set_('footer','SQL–DAX cần actual TV4/TV5. Rerun cùng hash bỏ qua nạp nguồn; rebuild May phải giữ count/digest.')
    else:
        set_('project','NHÓM 13 / TV3 G3 / 03–06/2025 / RÀ SOÁT 05/12/2026')
        set_('subtitle','3 Fact / 3 Dimension / 4 Mart; khóa và grain theo DDL, catalog và chính sách SCD hiện hành')
        set_('lookup',card('LOOKUP CÓ PROVENANCE','ref.derived_lookup','UQ (relation, report_month, code)<br>Partial unique index khi READY<br>Group toàn bộ khóa trước lookup<br>REVIEW chỉ khi label_review benign<br>PARTIAL / REVIEWED_TV2<br>HOLD hoặc mã lỗi dùng key 0'))
        for key in ('label_review','lookup_cov','category_mart','dq_mart'):
            value=cells[key].get('value').replace('MỚI 27/11 · ','')
            cells[key].set('value',value)


class Runs(HTMLParser):
    def __init__(self,style):
        super().__init__(convert_charrefs=True)
        self.state=dict(size=float(style.get('fontSize',18)),color=style.get('fontColor','#16273d'),bold=style.get('fontStyle')=='1')
        self.stack=[];self.lines=[[]]
    def handle_starttag(self,tag,attrs):
        if tag=='br': self.lines.append([]);return
        attrs=dict(attrs);self.stack.append((tag,dict(self.state)))
        if tag in ('b','strong'):self.state['bold']=True
        if tag=='font':
            size=re.search(r'font-size:\s*([0-9.]+)',attrs.get('style',''))
            if size:self.state['size']=float(size.group(1))
            if attrs.get('color'):self.state['color']=attrs['color']
    def handle_endtag(self,tag):
        for i in range(len(self.stack)-1,-1,-1):
            if self.stack[i][0]==tag:
                self.state=self.stack[i][1];self.stack=self.stack[:i];break
    def handle_data(self,data):
        if data:self.lines[-1].append(dict(text=data,**self.state))


def styles(cell):
    return dict(part.split('=',1) for part in cell.get('style','').split(';') if '=' in part)


def wrapped(lines,width):
    result=[]
    for line in lines:
        chunks=[];used=0
        for run in line:
            for word in re.findall(r'\S+\s*',run['text']):
                estimate=len(word)*run['size']*.56
                if chunks and used+estimate>width:
                    result.append(chunks);chunks=[];used=0
                chunks.append(dict(run,text=word));used+=estimate
        result.append(chunks)
    return result


def render(tree):
    cells={c.get('id'):c for c in tree.findall('.//mxCell')}
    bounds={}
    for key,c in cells.items():
        g=c.find('mxGeometry')
        if c.get('vertex')=='1' and g is not None:
            bounds[key]=tuple(float(g.get(a,'0')) for a in ('x','y','width','height'))
    width=max(x+w for x,y,w,h in bounds.values())+50
    height=max(y+h for x,y,w,h in bounds.values())+50
    svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
         '<rect width="100%" height="100%" fill="#f5f8fc"/>']
    overflow=[]
    # Draw large background containers before connections, so their opaque fill
    # cannot cover the arrows between the child nodes.
    background_ids=set()
    for key,(x,y,w,h) in bounds.items():
        c=cells[key];s=styles(c)
        if not c.get('value') and w>1000 and h>500:
            background_ids.add(key)
            svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{s.get("fillColor","white")}" stroke="{s.get("strokeColor","#c4d1e1")}" stroke-width="{s.get("strokeWidth",2)}"/>')
    for key,c in cells.items():
        if c.get('edge')!='1' or c.get('source') not in bounds or c.get('target') not in bounds:continue
        s=styles(c);a=bounds[c.get('source')];b=bounds[c.get('target')]
        horizontal=abs((b[0]+b[2]/2)-(a[0]+a[2]/2))>abs((b[1]+b[3]/2)-(a[1]+a[3]/2))
        ex=float(s.get('exitX',1 if horizontal else .5));ey=float(s.get('exitY',.5 if horizontal else 1))
        ix=float(s.get('entryX',0 if horizontal else .5));iy=float(s.get('entryY',.5 if horizontal else 0))
        x1,y1=a[0]+ex*a[2],a[1]+ey*a[3];x2,y2=b[0]+ix*b[2],b[1]+iy*b[3]
        color=s.get('strokeColor','#235eaa');marker='arrow'+key
        svg.append(f'<defs><marker id="{marker}" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto" markerUnits="strokeWidth"><path d="M0,0 L0,6 L8,3 z" fill="{color}"/></marker></defs>')
        points=[(x1,y1)]
        for p in c.findall('.//Array[@as="points"]/mxPoint'):points.append((float(p.get('x')),float(p.get('y'))))
        points.append((x2,y2))
        path=' '.join(('M' if i==0 else 'L')+f'{x},{y}' for i,(x,y) in enumerate(points))
        dash=' stroke-dasharray="8,6"' if s.get('dashed')=='1' else ''
        arrow=f' marker-end="url(#{marker})"' if s.get('endArrow','block')!='none' else ''
        svg.append(f'<path d="{path}" fill="none" stroke="{color}" stroke-width="{s.get("strokeWidth",2)}"{dash}{arrow}/>')
    for key,(x,y,w,h) in bounds.items():
        c=cells[key];s=styles(c);is_text=c.get('style','').startswith('text;')
        if not is_text and key not in background_ids:
            fill=s.get('fillColor','white');stroke=s.get('strokeColor','#c4d1e1')
            svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{8 if s.get("rounded")=="1" else 0}" fill="{fill}" stroke="{stroke}" stroke-width="{s.get("strokeWidth",2)}"/>')
        value=c.get('value','')
        if not value:continue
        parser=Runs(s);parser.feed(value)
        left=float(s.get('spacingLeft',0 if is_text else 18));top=float(s.get('spacingTop',0 if is_text else 18))
        lines=wrapped(parser.lines,w-left-18)
        cursor=y+top
        for line in lines:
            size=max((r['size'] for r in line),default=18);cursor+=size
            spans=[]
            for run in line:
                spans.append(f'<tspan font-size="{run["size"]}" fill="{run["color"]}" font-weight="{700 if run["bold"] else 400}">{escape(run["text"])}</tspan>')
            svg.append(f'<text x="{x+left}" y="{cursor}" font-family="Arial" xml:space="preserve">'+''.join(spans)+'</text>')
            cursor+=size*.25
        if cursor-y>h+2: overflow.append(dict(cell=key,needed=round(cursor-y,1),height=h))
    svg.append('</svg>')
    return '\n'.join(svg),dict(width=width,height=height,text_overflow=overflow)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--update',action='store_true',help='update G2 captions to the current G3 scope')
    parser.add_argument('--manifest',type=Path,default=ROOT/'diagrams/TV3_week4_render_manifest.json')
    args=parser.parse_args();records=[]
    for name in NAMES:
        path=ROOT/'diagrams'/(name+'.drawio');tree=E.parse(path)
        if args.update:
            update(tree,name);E.indent(tree,space='  ');tree.write(path,encoding='utf-8',xml_declaration=True)
        svg,meta=render(tree)
        target=path.with_suffix('.svg');target.write_text(svg,encoding='utf-8')
        records.append(dict(name=name,drawio_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),svg_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),**meta))
    args.manifest.write_text(json.dumps(dict(renderer='native SVG from draw.io geometry',png_density_dpi=200,diagrams=records),indent=2)+'\n',encoding='utf-8')
    if any(record['text_overflow'] for record in records):
        raise ValueError('Text overflow: '+json.dumps(records,ensure_ascii=False))
    print('PASS draw.io/SVG geometry exports; no detected text clipping. Render PNG with render_diagram_png.mjs.')


if __name__=='__main__': main()
