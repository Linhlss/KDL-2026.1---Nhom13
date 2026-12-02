from pathlib import Path
import json,hashlib,struct,zlib,urllib.parse
from PIL import Image
import xml.etree.ElementTree as E

HERE=Path('/private/tmp/nhom13-l309-completed-20261130')
OUT=Path('/Users/thao/Downloads/DW_BI_Nhom13_2_tai_lieu/outputs/L3_09_completed_20261130')
xml=(OUT/'files/diagrams/09_dw_physical_overall.drawio').read_bytes()
png=OUT/'files/diagrams/09_dw_physical_overall.png'
data=png.read_bytes();assert data[:8]==b'\x89PNG\r\n\x1a\n'
def parts(data):
 pos=8;chunks=[]
 while pos<len(data):
  n=struct.unpack('>I',data[pos:pos+4])[0];typ=data[pos+4:pos+8];payload=data[pos+8:pos+8+n]
  assert zlib.crc32(typ+payload)&0xffffffff==struct.unpack('>I',data[pos+8+n:pos+12+n])[0]
  chunks.append((typ,payload,data[pos:pos+n+12]));pos+=n+12
 return chunks
old=parts(data)
payload=b'mxfile\x00'+urllib.parse.quote(xml.decode(),safe="~!*'()").encode()
chunk=struct.pack('>I',len(payload))+b'tEXt'+payload+struct.pack('>I',zlib.crc32(b'tEXt'+payload)&0xffffffff)
new=data[:8];inserted=False
for typ,body,raw in old:
 if typ==b'IDAT' and not inserted:new+=chunk;inserted=True
 new+=raw
png.write_bytes(new);assert inserted
assert [p for t,p,_ in old if t==b'IDAT']==[p for t,p,_ in parts(new) if t==b'IDAT']
with Image.open(png) as im:
 restored=urllib.parse.unquote(im.info['mxfile']).encode()
 assert restored==xml
 assert im.size==(5200,5440)

# Check every displayed model cell came from the private draw.io, including geometry.
tree=E.fromstring(xml);source={c.get('id'):c for c in tree.findall('.//mxCell') if c.get('vertex') or c.get('edge')}
render=json.loads((HERE/'rendered_model.json').read_text())
assert set(source)=={c['id'] for c in render['cells']}
for c in render['cells']:
 original=source[c['id']];assert c.get('value','')==original.get('value','')
 if c['vertex']:
  g=original.find('mxGeometry')
  for k in ['x','y','width','height']:assert c['geometry'][k]==float(g.get(k))
vertices=[c for c in render['cells'] if c['vertex'] and 'fillColor=white' in c['style']]
def intersects(a,b,r):
 x0,y0,x1,y1=r
 # Liang-Barsky segment/rectangle intersection, with four-pixel interior margin.
 dx=b['x']-a['x'];dy=b['y']-a['y'];lo,hi=0.,1.
 for p,q in [(-dx,a['x']-x0),(dx,x1-a['x']),(-dy,a['y']-y0),(dy,y1-a['y'])]:
  if p==0:
   if q<0:return False
  elif p<0:lo=max(lo,q/p)
  else:hi=min(hi,q/p)
  if lo>hi:return False
 return True
collisions=[]
for e in [c for c in render['cells'] if c['edge']]:
 points=e['absolutePoints']
 for v in vertices:
  if v['id'] in [e['source'],e['target']]:continue
  g=v['geometry'];rect=(g['x']+4,g['y']+4,g['x']+g['width']-4,g['y']+g['height']-4)
  if any(intersects(a,b,rect) for a,b in zip(points,points[1:])):collisions.append(dict(edge=e['id'],table=v['id']))
assert not collisions,collisions
result=dict(result='PASS',png_size=[5200,5440],source_xml_sha256=hashlib.sha256(xml).hexdigest(),embedded_xml_sha256=hashlib.sha256(restored).hexdigest(),png_sha256=hashlib.sha256(new).hexdigest(),png_bytes=len(new),pixel_chunks_unchanged_by_xml_embedding=True,model_cells_verified=len(source),label_and_vertex_geometry_match=True,edge_table_body_collisions=collisions,external_project_payload_transmitted=False,source_embedded_chunk='tEXt mxfile, URI-encoded draw.io XML')
(OUT/'evidence/png_verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
print(json.dumps(result),flush=True)
