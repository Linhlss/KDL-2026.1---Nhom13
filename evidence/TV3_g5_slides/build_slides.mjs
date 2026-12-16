// Expand the TV3 section with the approved editable Template A body layout.
import fs from 'node:fs/promises';
import path from 'node:path';
import crypto from 'node:crypto';
import {createRequire} from 'node:module';
import {fileURLToPath,pathToFileURL} from 'node:url';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'../..');
const {RUNTIME_NODE_MODULES:modules,PRESENTATIONS_SKILL_DIR:skill,RUNTIME_PYTHON:python}=process.env;
if(!modules||!skill||!python)throw Error('Set bundled runtime paths');
const require=createRequire(path.join(modules,'package.json'));
const {FileBlob,PresentationFile}=await import(pathToFileURL(require.resolve('@oai/artifact-tool')).href);
const {makeSpeakerNotesParagraphs,finalizePresentation}=await import(pathToFileURL(path.join(skill,'container_tools/artifact_tool_utils.mjs')).href);
const data=JSON.parse(await fs.readFile(path.join(root,'handoff/TV3_G5_SLIDES/slide_content.json'),'utf8'));
const template=path.join(root,'handoff/G5_SLIDES/Template_A_Nhom13.pptx');
const build=path.join(root,'.qa/TV3_G5_20261216/deck');await fs.mkdir(build,{recursive:true});
const out=path.join(root,'handoff/TV3_G5_SLIDES');await fs.mkdir(out,{recursive:true});
const p=await PresentationFile.importPptx(await FileBlob.load(template));
// Section 45–69 starts at its designated architecture slide, without an extra cover.
p.slides.keep([1]);
const keep=new Set(['Title','Subtitle','Chương','Nguồn']);
const all=(await p.inspect({select:'$.slides[0].elements[*]',include:['id','name','kind','editable']})).records;
p.delete(all.filter(e=>!keep.has(e.name)&&e.editable!==false));
const seed=p.slides.items[0];for(let i=1;i<25;i++)p.slides.addCopy(seed.copy());
const inspected=(await p.inspect({select:'$.slides[*]',include:['id','index','elements.id','elements.name','elements.text']})).records;
const C={ink:'#102B46',blue:'#235D83',grey:'#475F71',pale:'#E8F2F8',line:'#CBDDE8',white:'#FFFFFF'};
const base={fontFamily:'Arial',insets:0,verticalAlignment:'top'};
function txt(s,name,value,x,y,w,h,size=17,bold=false,color=C.ink){
 const q=s.shapes.add({name,geometry:'textbox',position:{left:x,top:y,width:w,height:h},fill:'none',line:{style:'solid',fill:'none',width:0}});
 q.text=value;q.text.style={...base,fontSize:`${size}pt`,bold,color};return q;
}
function rect(s,name,x,y,w,h,fill=C.white){return s.shapes.add({name,geometry:'rect',position:{left:x,top:y,width:w,height:h},fill,line:{style:'solid',fill:C.line,width:1}});}
function node(s,name,heading,body,x,y,w,h=180){
 const q=rect(s,name,x,y,w,h);rect(s,name+' accent',x+1,y+1,w-2,6,C.blue);
 txt(s,'Panel heading',heading,x+13,y+17,w-26,40,18,true);
 txt(s,name+' detail',body,x+13,y+65,w-26,h-75,17,false,C.grey);return q;
}
function arrow(s,a,b,fromSide='right',toSide='left',color=C.blue){return s.shapes.connect(a,b,{kind:'straight',fromSide,toSide,line:{style:'solid',fill:color,width:2},tail:{type:'triangle',width:'sm',length:'sm'}});}
function claim(s,value,y=552){
 if(!value)return;rect(s,'Supporting note',63,y,1154,90,C.pale);
 txt(s,'Panel heading',value[0],83,y+10,1114,26,17,true,C.blue);
 txt(s,'Supporting explanation',value[1],83,y+42,1114,44,17);
}
const widths={46:[260,330,564],47:[260,470,424],49:[260,455,439],50:[280,430,444],52:[470,200,484],53:[350,370,434],55:[250,500,404],57:[390,200,200,364],60:[250,490,414],61:[390,330,434],62:[310,380,464],63:[220,233,233,233,235],64:[310,500,344],66:[500,327,327],67:[260,520,374]};
const tableOwners=[];
function table(s,values,{x=63,y=220,w=1154,h=410,cols,aligns=[]}={}){
 cols??=Array(values[0].length).fill(w/values[0].length);
 const t=s.tables.add({rows:values.length,columns:values[0].length,left:x,top:y,width:w,height:h,columnWidths:cols,values});
 t.borders.assign({style:'solid',fill:C.line,width:1});
 for(let r=0;r<values.length;r++)for(let c=0;c<values[r].length;c++){
  const cell=t.getCell(r,c);cell.fill=r===0?C.ink:(r%2?C.white:C.pale);
  cell.text.style={fontFamily:'Arial',fontSize:'17pt',bold:r===0,color:r===0?C.white:C.ink,
   alignment:aligns[c]??'left',verticalAlignment:'middle'};
 }
 tableOwners.push(p.slides.items.indexOf(s)+1);return t;
}
const repo='https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/';
const sourceURL=file=>file.startsWith('https:')?file:repo+data.main_commit+'/'+file;
// New output paths are anchored to this delivery branch until the PR is merged.
const currentURL=file=>/^(reports\/TV3_G5_20261216|docs\/TV3_g5_demo_runbook)/.test(file)?repo+'tv3/g5-slides-45-69/'+file:sourceURL(file);
for(const[i,item]of data.slides.entries()){
 const s=p.slides.items[i],r=inspected[i];
 function set(name,value,newName){const found=r.elements.find(e=>e.name===name);if(!found)throw Error('Missing template role '+name);const q=p.resolve(found.id);q.text.replace(found.text,value);if(newName)q.name=newName;return q;}
 const title=set('Title',item.title);title.text.style={...base,fontSize:'34.5pt',bold:true,color:C.ink};
 const sub=set('Subtitle',item.subtitle);sub.text.style={...base,fontSize:'17pt',color:C.grey};
 const kicker=set('Chương',`${item.id}${item.primary?' ★':''}  ${item.section}`, 'Section kicker');kicker.text.style={...base,fontSize:'15.5pt',bold:true,color:C.blue};
 const credit=item.sources.some(x=>x==='reports/TV3_G5_20261216/technical_evidence.json')?
  'Nguồn: TV3, hồ sơ 13/12 và đối chiếu dữ liệu G5 ngày 16/12/2026':
  item.sources.some(x=>x.startsWith('evidence/TV3_week5/run_'))?'Nguồn: TV3, lượt kiểm 13/12/2026 và mã ETL/SQL G5':'Nguồn: DDL, mapping, SQL và runbook G5 của Nhóm 13';
 const foot=set('Nguồn',credit,'Source footnote');foot.text.style={...base,fontSize:'11pt',color:C.grey};
 if(item.kind==='table'){
  const aligns=item.id===63?['left','right','right','right','right']:item.id===66?['left','right','right']:item.id===57?['left','right','right','left']:[];
  table(s,item.body,{cols:widths[item.id],h:item.claim?310:410,aligns});claim(s,item.claim,item.claim?548:552);
 }else if(item.kind==='flow'){
  const step=(1154-24*(item.body.length-1))/item.body.length;
  const nodes=item.body.map((b,j)=>node(s,'Flow '+j,b[0],b[1],63+j*(step+24),245,step,190));
  nodes.slice(1).forEach((n,j)=>arrow(s,nodes[j],n));
  claim(s,item.claim??['Luồng đọc dữ liệu','Chốt cùng version, kỳ và bộ lọc khi đối chiếu nguồn, SQL và Power BI'],510);
 }else if(item.kind==='lineage'){
  const step=(1154-28*3)/4;
  const nodes=item.body.map((b,j)=>node(s,'Lineage '+j,b[0],b.slice(1).join('\n'),63+j*(step+28),240,step,220));
  nodes.slice(1).forEach((n,j)=>arrow(s,nodes[j],n));
  claim(s,item.claim??['Truy vết cùng điều kiện','Mẫu dòng nguồn minh họa lineage; tổng KPI lấy trên toàn bộ tập đã lọc'],520);
 }else if(item.kind==='compare'){
  item.body.forEach((b,j)=>{rect(s,'Scope '+j,63+j*590,225,564,360,j?C.pale:C.white);txt(s,'Panel heading',b[0],87+j*590,250,516,38,22,true);txt(s,'Scope detail '+j,b[1],87+j*590,312,516,235,20);});
  txt(s,'Scope caption','Schema-only giữ cấu trúc; kho đầy đủ cần dữ liệu Parquet hoặc full backup',63,612,1154,30,17,false,C.grey);
 }else if(item.kind==='sql'){
  txt(s,'Panel heading','SQL trên Mart',63,225,650,34,20,true);
  rect(s,'SQL background',63,274,710,260,C.pale);txt(s,'SQL query',item.body.query,85,295,666,215,18);
  table(s,item.body.rows,{x:805,y:225,w:412,h:309,cols:[245,167]});
  claim(s,['Đọc theo kỳ','Cố định month_key trước khi cộng các dòng headcount'],553);
 }else if(item.kind==='jobs'){
  const rows=[item.body.slice(0,3),item.body.slice(3,6)];
  rows.forEach((bs,row)=>{const nodes=bs.map((b,j)=>node(s,'Job '+b[0],b[0]+' '+b[1],b[2],63+j*395,225+row*174,364,148));nodes.slice(1).forEach((n,j)=>arrow(s,nodes[j],n));});
  rect(s,'J06',63,581,1154,57,C.pale);txt(s,'Job J06','J06 Đối soát count, KPI và ghi audit sau xuất bản',84,595,1112,32,18,true,C.blue);
 }else if(item.kind==='physical'){
  const dims=[['Month','PK month_key'],['Agency','PK agency_key\nUNIQUE month + code'],['Category','PK category_key\nUNIQUE month + family + code']];
  dims.forEach((b,j)=>node(s,'Dim '+j,b[0],b[1],63+j*395,218,364,145));
  table(s,[['Fact','FK Month','FK Agency','FK Category'],['Employment','report, snapshot','agency_key','Không sử dụng'],['Accessions','report, effective','agency_key','category_key'],['Separations','report, effective','agency_key','category_key']],{y:405,h:208,cols:[280,330,270,274]});
  txt(s,'Physical caption','PK Fact: file_id + source_row_ordinal; FK lineage về ODS cùng cặp khóa',63,628,1154,28,17,false,C.grey);
 }else if(item.kind==='restore'){
  const nodes=item.body.steps.map((b,j)=>node(s,'Restore '+j,b[0]+' '+b[1],b[2],63+j*295,225,269,164));
  nodes.slice(1).forEach((n,j)=>arrow(s,nodes[j],n));
  table(s,item.body.rows,{y:420,h:210,cols:[620,534]});
 }else throw Error('Unknown exhibit '+item.kind);
 if(item.issue)txt(s,'Data issue',item.issue,63,650,1154,22,11,false,'#C00000');
 s.speakerNotes.text=makeSpeakerNotesParagraphs({cues:[item.primary?`Thời lượng mục tiêu: ${item.seconds} giây. `+item.cue:'Trang tra cứu khi được hỏi. '+item.cue],sources:item.sources.map(currentURL)});
 const png=await p.export({slide:s,format:'png',scale:1});await fs.writeFile(path.join(build,`slide-${item.id}.png`),new Uint8Array(await png.arrayBuffer()));
 const layout=await s.export({format:'layout',detail:'full'});await fs.writeFile(path.join(build,`slide-${item.id}.layout.json`),await layout.text());
}
if(p.slides.items.length!==25)throw Error('Expected exactly the section 45–69');
const candidate=path.join(build,'candidate.pptx');await(await PresentationFile.exportPptx(p)).save(candidate);
const revision=process.env.BUILD_REVISION??'r4';
const finalPath=path.join(build,revision,'output','TV3_G5_C06_C07_P1_45_69.pptx');await fs.mkdir(path.dirname(finalPath),{recursive:true});
await finalizePresentation({workspaceDir:root,candidatePath:candidate,finalPath,pythonExecutable:python,
 integrityValidatorPath:path.join(skill,'container_tools/inspect_presentation_package_integrity.py'),layoutValidatorPath:path.join(skill,'container_tools/inspect_presentation_layout_geometry.py'),
 explicitTotalSlideCount:25,maxTotalSlideCount:25,coverOmissionRequestQuote:'45 ★ | Kiến trúc xuyên suốt từ Parquet tới Power BI',
 sourceTemplatePath:template,
 layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry','--cover-role','none',...[...new Set(tableOwners)].flatMap(n=>['--require-native-table-slide',String(n)]),'--require-data-issue-slide','24','--require-data-issue-slide','25'],
 requiredNativeTableOwnerSlides:[...new Set(tableOwners)],requiredNativeChartOwnerSlides:[],fontPolicy:{basis:'reference',families:['Arial'],referencePath:template,referenceSha256:crypto.createHash('sha256').update(await fs.readFile(template)).digest('hex')},
 verifyArtifactToolImport:true,receiptPath:path.join(build,revision,'validation.json')});
await fs.copyFile(finalPath,path.join(out,'TV3_G5_C06_C07_P1_45_69.pptx'));
await fs.writeFile(path.join(build,'render_manifest.json'),JSON.stringify({slides:25,ids:data.slides.map(x=>x.id),tableOwnerSlides:[...new Set(tableOwners)],primarySlides:data.slides.filter(x=>x.primary).map(x=>x.id),draftIssues:[68,69],template_sha256:crypto.createHash('sha256').update(await fs.readFile(template)).digest('hex')},null,2));
console.log('PASS expanded editable section 45–69, 25 slides; convert the validated PPTX to PDF with bundled LibreOffice');
