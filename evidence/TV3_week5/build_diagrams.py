"""Build editable G5 architecture, ETL and physical diagrams from the live catalog."""
import argparse
import hashlib
from html import escape
import json
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as E

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'evidence/TV3_week4'))
from render_current_diagrams import render


def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()


class Diagram:
    def __init__(self,name,title,subtitle,width=1280,height=720):
        self.name=name;self.width=width;self.height=height;self.bounds={}
        self.file=E.Element('mxfile',host='app.diagrams.net')
        page=E.SubElement(self.file,'diagram',id=name,name=title)
        model=E.SubElement(page,'mxGraphModel',grid='1',gridSize='10',page='1',pageWidth=str(width),pageHeight=str(height))
        self.root=E.SubElement(model,'root');E.SubElement(self.root,'mxCell',id='0');E.SubElement(self.root,'mxCell',id='1',parent='0')
        self.text('title',title,50,30,width-100,60,32,True)
        self.text('subtitle',subtitle,50,105,width-100,80,21)
    def text(self,key,value,x,y,w,h,size=21,bold=False):
        return self.node(key,escape(value),x,y,w,h,
            f'text;html=1;align=left;spacing=0;fontFamily=Arial;fontSize={size};fontColor=#0E2841;fontStyle={1 if bold else 0};')
    def node(self,key,value,x,y,w,h,style=None):
        c=E.SubElement(self.root,'mxCell',id=key,value=value,parent='1',vertex='1',
            style=style or 'rounded=0;html=1;align=left;verticalAlign=top;spacingLeft=14;spacingTop=14;fontFamily=Arial;fontSize=20;fillColor=#F0F6F9;strokeColor=#CFDEE7;')
        E.SubElement(c,'mxGeometry',x=str(x),y=str(y),width=str(w),height=str(h),attrib={'as':'geometry'})
        self.bounds[key]=(x,y,w,h);return c
    def card(self,key,title,lines,x,y,w,h,size=20):
        value=f'<font style="font-size:{size+3}px" color="#156082"><b>{escape(title)}</b></font><br><br>'+'<br>'.join(escape(s) for s in lines)
        return self.node(key,value,x,y,w,h,
            f'rounded=0;html=1;align=left;verticalAlign=top;spacingLeft=14;spacingTop=14;fontFamily=Arial;fontSize={size};fillColor=#F0F6F9;strokeColor=#CFDEE7;')
    def edge(self,key,source,target,points=(),*,color='#156082',dashed=False,exit_x=1,exit_y=.5,entry_x=0,entry_y=.5):
        c=E.SubElement(self.root,'mxCell',id=key,parent='1',edge='1',source=source,target=target,
            style=f'edgeStyle=orthogonalEdgeStyle;endArrow=block;html=1;strokeColor={color};strokeWidth=1.6;dashed={1 if dashed else 0};exitX={exit_x};exitY={exit_y};entryX={entry_x};entryY={entry_y};')
        g=E.SubElement(c,'mxGeometry',relative='1',attrib={'as':'geometry'})
        if points:
            arr=E.SubElement(g,'Array',attrib={'as':'points'})
            for x,y in points:E.SubElement(arr,'mxPoint',x=str(x),y=str(y))
    def export(self):
        path=ROOT/'diagrams'/(self.name+'.drawio');E.indent(self.file,space='  ')
        E.ElementTree(self.file).write(path,encoding='utf-8',xml_declaration=True)
        svg,meta=render(E.ElementTree(self.file));path.with_suffix('.svg').write_text(svg)
        if meta['text_overflow']:raise ValueError('Text clipping: '+json.dumps(meta['text_overflow']))
        return dict(name=self.name,drawio_sha256=sha(path),svg_sha256=sha(path.with_suffix('.svg')),**meta)


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--catalog',type=Path,required=True);a=p.parse_args()
    catalog=json.loads(a.catalog.read_text())['relations'];by_name={r['schema']+'.'+r['table']:r for r in catalog}
    constraints=[c for r in catalog for c in r['constraints']]
    pk=sum(c[1]=='p' for c in constraints);fk=sum(c[1]=='f' for c in constraints)
    dw_cols=sum(len(r['columns']) for r in catalog if r['schema'] in ('dw','mart'))
    d=Diagram('TV3_week5_architecture_components','Kiến trúc G5: từ OPM đến Power BI',
              '15 file, 03–07/2025; PostgreSQL chứa 3 Fact, 3 Dimension và 5 Mart',1280,760)
    cards=[('opm','OPM / Parquet',['12 file baseline','3 file kỳ 07 mới','Manifest + SHA-256']),
           ('etl','Python ETL',['PyArrow / COPY','J00–J06 và P1','Log theo lượt']),
           ('pg','PostgreSQL',['7 schema','3 Fact + 3 Dim','5 Mart']),
           ('handoff','Gói bàn giao',['8 bảng aggregate','Schema, checksum','Runbook, SQL']),
           ('bi','Power BI Desktop',['PBIP / PBIX v18','D1–D3 và D4','Refresh trên Windows'])]
    for i,(key,title,lines) in enumerate(cards):d.card(key,title,lines,50+i*247,235,210,205,19)
    for (left,*_), (right,*_) in zip(cards,cards[1:]):d.edge('flow_'+left,left,right)
    d.text('p1','P1: catalog OPM, kiểm đủ ba họ, nạp kỳ mới trong một giao dịch',50,485,1180,65,23,True)
    d.text('roles','TV3 cung cấp kho/SQL. TV4 thao tác Power BI. TV5 tự kiểm. TV1 chốt bản demo.',50,575,1180,70,21)
    d.text('note','Baseline 12 file được giữ nguyên. Tổng dòng qua nhiều kỳ được tách khỏi headcount một kỳ.',50,680,1180,60,18)
    records=[d.export()]
    d=Diagram('TV3_week5_etl_data_flow','Luồng ETL G5 và điểm kiểm',
              'Lineage (file_id, source_row_ordinal) đi xuyên Staging, ODS và Fact',1280,1120)
    steps=[('j00','J00 kiểm nguồn',['Tên / tháng / version','SHA-256 và schema']),
           ('j01','J01 nạp Staging',['COPY theo lô','Giữ nguyên raw text']),
           ('j02','J02 chuẩn hóa ODS',['Kiểu, trạng thái lương','Giữ report / effective']),
           ('j03','J03 dựng Dimension',['Month / Agency / Category','Nhãn có provenance']),
           ('j04','J04 dựng 3 Fact',['Một dòng nguồn / Fact','Kiểm khóa và Unknown']),
           ('j05','J05 dựng 5 Mart',['Aggregate từng Fact','Timing theo hai vai trò tháng']),
           ('j06','J06 đối soát',['105 kiểm kỹ thuật','190 quality, 55 kiểm nối'])]
    positions=[(50,230),(465,230),(880,230),(880,490),(465,490),(50,490),(50,750)]
    for (key,title,lines),(x,y) in zip(steps,positions):d.card(key,title,lines,x,y,350,180,20)
    for i in range(len(steps)-1):
        left,right=steps[i][0],steps[i+1][0];x1,y1=positions[i];x2,y2=positions[i+1]
        if y1==y2 and x2<x1:d.edge('e'+str(i),left,right,exit_x=0,entry_x=1)
        elif y1!=y2:d.edge('e'+str(i),left,right,exit_x=.5,exit_y=1,entry_x=.5,entry_y=0)
        else:d.edge('e'+str(i),left,right)
    d.card('p1','P1 nạp kỳ 07/2025',['Discover → preflight → apply','Ba họ cùng transaction','Nạp 2.254.844 dòng; lặp lại 0'],465,750,350,230,20)
    d.card('replay','Bằng chứng chạy lại',['May và P1: 18 bảng không đổi','10 ca kiểm P1 trong DB fixture','DAX/QA TV5 ghi ở phạm vi riêng'],880,750,350,230,20)
    d.text('note','Lỗi file/version/schema chặn công bố. Chạy lại cùng dữ liệu giữ nguyên khóa và số liệu.',50,1030,1180,60,19)
    records.append(d.export())
    d=Diagram('TV3_week5_dw_physical','Mô hình vật lý G5 theo catalog PostgreSQL',
              f'23 bảng, {pk} PK, {fk} FK và 1 view; hiển thị đủ {dw_cols} cột DW/Mart, các tầng raw/ODS ghi khóa và số cột raw',3360,2500)
    positions={}
    for i,family in enumerate(('employment','accessions','separations')):
        y=240+i*580
        positions['staging.'+family+'_record']=(600,y,450)
        positions['ods.ods_'+family+'_record']=(1140,y,450)
        fact='fact_employment_snapshot' if family=='employment' else 'fact_'+family
        positions['dw.'+fact]=(1680,y,450)
    positions.update({'raw_meta.source_file':(60,240,450),'ref.derived_lookup':(60,590,450),
        'ref.label_review':(60,900,450),'audit.load_run':(60,1160,450),'audit.dq_issue':(60,1470,450),
        'audit.lookup_coverage_snapshot':(60,1780,450),'audit.fk_lookup_coverage':(60,2110,450),
        'dw.dim_month':(2220,240,450),'dw.dim_agency':(2220,820,450),'dw.dim_action_category':(2220,1400,450)})
    y=240
    for name in ('workforce_monthly','personnel_flows_monthly','personnel_flows_category_monthly','dq_coverage_monthly','personnel_action_timing_monthly'):
        relation='mart.'+name;positions[relation]=(2760,y,520);y+=len(by_name[relation]['columns'])*23+116
    names=[]
    for name,r in by_name.items():
        x,y,w=positions[name];keys=set();foreign=set()
        for _,kind,definition,_ in r['constraints']:
            cols=re.search(r'\(([^)]+)\)',definition)
            if cols:
                (keys if kind=='p' else foreign if kind=='f' else set()).update(c.strip() for c in cols[1].split(','))
        all_columns=r['schema'] in ('dw','mart')
        columns=r['columns'] if all_columns else [c for c in r['columns'] if c[0] in keys|foreign or c[0] in
            ('family','report_month','version','sha256','is_active','status','relation','code','load_status','label','provenance',
             'lookup_field','lookup_status','reference_coverage','job','count_value','effective_month','pay_state','dq_flags')]
        # Keep the auxiliary metadata lane compact; exact full definitions ship in the schema backup.
        if not all_columns:columns=columns[:9]
        lines=[]
        for col,kind,notnull in columns:
            marks=('PK ' if col in keys else '')+('FK ' if col in foreign else '')
            lines.append(marks+col+' : '+kind+(' NOT NULL' if notnull else ''))
        if not all_columns:lines.append(f'{len(r["columns"])} cột tổng cộng; đầy đủ trong schema SQL')
        if r['kind']=='v':lines.append('VIEW tổng hợp audit, không tạo FK')
        h=len(lines)*23+76
        d.card(name.replace('.','__'),name,lines,x,y,w,h,16)
        names.append(name)
    edge_count=0
    for name,r in by_name.items():
        source=name.replace('.','__');sx,sy,sw,sh=d.bounds[source]
        for key,kind,definition,_ in r['constraints']:
            if kind!='f':continue
            target_name=re.search(r'REFERENCES ([a-z_]+\.[a-z_]+)',definition)[1]
            if target_name not in by_name:raise ValueError('FK target omitted: '+target_name)
            target=target_name.replace('.','__');tx,ty,tw,th=d.bounds[target]
            edge_count+=1;lane=(edge_count%8)*3
            if target_name=='raw_meta.source_file' and sx!=tx:
                rail=sx-35-lane;bus=185-lane
                d.edge('fk_'+key,source,target,[(rail,sy+sh/2),(rail,bus),(tx+tw*.25,bus)],
                    color='#698390',exit_x=0,entry_x=.25,entry_y=0)
            elif sx==tx:
                rail=max(12,sx-25-lane)
                d.edge('fk_'+key,source,target,[(rail,sy+sh/2),(rail,ty+th/2)],color='#698390',exit_x=0,entry_x=0)
            elif sx>tx:
                rail=sx-35-lane
                d.edge('fk_'+key,source,target,[(rail,sy+sh/2),(rail,ty+th/2)],exit_x=0,entry_x=1)
            else:
                rail=sx+sw+35+lane
                d.edge('fk_'+key,source,target,[(rail,sy+sh/2),(rail,ty+th/2)],exit_x=1,entry_x=0)
    d.text('legend','Mũi tên: FK từ bảng con về bảng cha. PK/FK ghi ngay cạnh cột. Mã dẫn xuất giữ PARTIAL; key 0 giữ Unknown trong tổng.',600,2220,2680,100,25)
    d.text('scope','Nguồn: catalog DB G5 đã dựng lại và schema restore khớp. Những cột raw được giữ đầy đủ trong Staging/ODS, không tạo khóa nhân viên giả.',600,2340,2680,100,24)
    record=d.export();record.update(physical_tables=sum(r['kind']=='r' for r in catalog),views=1,primary_keys=pk,
        foreign_keys=fk,foreign_key_edges=edge_count,dw_mart_columns=dw_cols,represented_relations=names)
    if set(names)!=set(by_name) or edge_count!=fk:raise ValueError('Physical diagram coverage is incomplete')
    records.append(record)
    manifest=ROOT/'diagrams/TV3_week5_render_manifest.json'
    manifest.write_text(json.dumps(dict(renderer='draw.io geometry to native SVG',catalog_sha256=sha(a.catalog),
        png_density_dpi=200,diagrams=records),ensure_ascii=False,indent=2)+'\n')
    print('PASS three editable draw.io/SVG diagrams; physical FK coverage:',edge_count)


if __name__=='__main__':main()
