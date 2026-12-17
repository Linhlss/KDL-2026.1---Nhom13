// Expand the TV3 section with the approved editable Template A body layout.
import fs from 'node:fs/promises';
import path from 'node:path';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';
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
const build=path.join(root,'.qa/TV3_review_20261217/deck');await fs.mkdir(build,{recursive:true});
const out=path.join(root,'handoff/TV3_G5_SLIDES');await fs.mkdir(out,{recursive:true});
// Edit the exact deck reviewed by TV1, preserving its 25 slides, masters and layout roles.
const source=path.join(root,'.qa/TV3_review_20261217/original/TV3_G5_C06_C07_P1_45_69.pptx');
await fs.mkdir(path.dirname(source),{recursive:true});
try{await fs.access(source);}catch{await fs.writeFile(source,execFileSync('git',['show','7de9272fae5a42e57a9635cb550954d7d696f090:handoff/TV3_G5_SLIDES/TV3_G5_C06_C07_P1_45_69.pptx'],{cwd:root}));}
const p=await PresentationFile.importPptx(await FileBlob.load(source));
const keep=new Set(['Title','Subtitle','Section kicker','Source footnote']);
const all=(await p.inspect({select:'$.slides[*].elements[*]',include:['id','name','kind','editable']})).records;
p.delete(all.filter(e=>!keep.has(e.name)&&e.editable!==false));
const inspected=(await p.inspect({select:'$.slides[*]',include:['id','index','elements.id','elements.name','elements.text']})).records;
const C={ink:'#102B46',blue:'#235D83',grey:'#475F71',pale:'#E8F2F8',line:'#CBDDE8',white:'#FFFFFF',k01:'#087C87'};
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
const widths={46:[260,310,584],47:[260,470,424],49:[260,455,439],50:[260,410,484],52:[450,190,514],53:[350,300,504],55:[240,490,424],60:[250,490,414],61:[390,330,434],62:[300,360,494],63:[220,233,233,233,235],64:[300,490,364],66:[500,327,327],67:[260,520,374]};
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
 const kicker=set('Section kicker',`${item.id}${item.primary?' ★':''}  ${item.section}`);kicker.text.style={...base,fontSize:'15.5pt',bold:true,color:C.blue};
 const credit=item.sources.some(x=>x==='reports/TV3_G5_20261216/technical_evidence.json')?
  'Nguồn: TV3, hồ sơ 13/12 và đối chiếu dữ liệu G5 ngày 16/12/2026':
  item.sources.some(x=>x.startsWith('evidence/TV3_week5/run_'))?'Nguồn: TV3, lượt kiểm 13/12/2026 và mã ETL/SQL G5':'Nguồn: DDL, mapping, SQL và runbook G5 của Nhóm 13';
 const foot=set('Source footnote',credit);foot.text.style={...base,fontSize:'11pt',color:C.grey};
 if(item.kind==='architecture'){
  const xs=[63,247,476,770,1044],ws=[160,205,270,250,173];
  const bs=[['Employment','04/2025, AF\nTệp nguồn'],['Staging / ODS',"count = '1'\ncount_value = 1"],['Fact Employment','Snapshot 202504\nAgency AF'],['Mart Workforce','Tháng × cơ quan\nTổng headcount'],['D1, K01','170.447\nngười']];
  const nodes=bs.map((b,j)=>{const q=rect(s,'K01 layer '+j,xs[j],240,ws[j],230);rect(s,'K01 accent '+j,xs[j]+1,241,ws[j]-2,6,C.k01);txt(s,'Panel heading',b[0],xs[j]+10,257,ws[j]-20,50,17,true);txt(s,'K01 detail '+j,b[1],xs[j]+10,320,ws[j]-20,130,17);return q;});
  nodes.slice(1).forEach((n,j)=>arrow(s,nodes[j],n,'right','left',C.k01));
  txt(s,'K01 physical path','Employment → dw.fact_employment_snapshot → mart.workforce_monthly → D1',63,485,1154,30,17,true,C.k01);
  claim(s,item.claim,525);
 }else if(item.kind==='reconcile'){
  rect(s,'Real transformation',63,215,1154,86,C.pale);
  txt(s,'Panel heading','Employment AF, 04/2025, file 4 / dòng 26',79,225,1122,28,17,true,C.k01);
  txt(s,'Before after',"Staging count='1'   →   ODS count_value=1   →   Fact snapshot_month_key=202504",79,263,1122,30,17);
  table(s,item.body,{y:320,h:212,cols:widths[63],aligns:['left','right','right','right','right']});
  claim(s,item.claim,548);
 }else if(item.kind==='receipts'){
  table(s,item.body,{y:220,h:255,cols:widths[66],aligns:['left','right','right']});
  item.receipts.forEach((r,j)=>{
   const time=new Date(r.started_at).toLocaleString('en-GB',{timeZone:'Asia/Ho_Chi_Minh',hour12:false});
   const label=j===0?'APPLIED, 07/2025':'NO_NEW_MONTH, thêm 0 dòng';
   const x=63+j*590;rect(s,'Receipt panel '+j,x,495,564,102,C.pale);
   const link=txt(s,'Receipt JSON '+r.status,label,x+16,507,532,34,19,true,C.k01);
   link.hyperlink={uri:currentURL(r.path),isExternal:true};link.text.underline='sng';
   txt(s,'Receipt time '+j,`${time} UTC+7, bắt đầu lượt`,x+16,555,532,28,15);
  });
  txt(s,'Count distinction','2.254.844 bản ghi ba họ. D1 kỳ 07/2025: 2.224.444 người.',63,615,1154,30,17);
 }else if(item.kind==='benchmark'){
  txt(s,'Panel heading','Fact và Mart, cùng K01 theo Agency tháng 04/2025',63,215,1154,30,18,true);
  table(s,item.body.fact_mart,{y:255,h:100,cols:[650,252,252],aligns:['left','right','right']});
  txt(s,'Panel heading','Trước và sau khi thêm index thử nghiệm',63,380,1154,30,18,true);
  table(s,item.body.indexes,{y:420,h:162,cols:[360,200,200,394],aligns:['left','right','right','left']});
  txt(s,'Method note','Một warm-up + 3 lượt, không reset cache. Đã gỡ index thử nghiệm sau đo.',63,615,1154,30,17);
 }else if(item.kind==='table'){
  const aligns=item.id===63?['left','right','right','right','right']:item.id===66?['left','right','right']:item.id===57?['left','right','right','left']:[];
  const t=table(s,item.body,{cols:widths[item.id],h:item.claim?310:410,aligns});claim(s,item.claim,item.claim?548:552);
  if(item.id===55)for(let c=0;c<3;c++){t.getCell(1,c).fill='#D7F0EF';t.getCell(1,c).text.color=C.k01;t.getCell(1,c).text.bold=true;}
  if(item.id===52)txt(s,'Lineage example reference','Mẫu dòng thật ở slide 48: file 4 / dòng 26',63,646,1154,27,16,false,C.blue);
 }else if(item.kind==='flow'){
  const step=(1154-24*(item.body.length-1))/item.body.length;
  const nodes=item.body.map((b,j)=>node(s,'Flow '+j,b[0],b[1],63+j*(step+24),245,step,190));
  nodes.slice(1).forEach((n,j)=>arrow(s,nodes[j],n));
  claim(s,item.claim??['Luồng đọc dữ liệu','Chốt cùng version, kỳ và bộ lọc khi đối chiếu nguồn, SQL và Power BI'],510);
 }else if(item.kind==='lineage'||item.kind==='trace'){
  const step=(1154-28*3)/4;
  const nodes=item.body.map((b,j)=>{const x=63+j*(step+28);const q=rect(s,'Lineage '+j,x,240,step,220);rect(s,'Lineage accent '+j,x+1,241,step-2,6,C.k01);txt(s,'Panel heading',b[0],x+12,257,step-24,40,18,true);txt(s,'Lineage detail '+j,b.slice(1).join('\n'),x+12,305,step-24,140,item.kind==='trace'&&j===2?15:17);return q;});
  nodes.slice(1).forEach((n,j)=>arrow(s,nodes[j],n,'right','left',C.k01));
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
  const pts=[[63,220],[458,220],[853,220],[853,385],[458,385],[63,385]];
  const nodes=item.body.slice(0,6).map((b,j)=>{const[x,y]=pts[j];const q=rect(s,'Job '+b[0],x,y,364,100);txt(s,'Panel heading',b[0]+' '+b[1],x+13,y+11,338,32,18,true);txt(s,'Job detail '+b[0],b[2],x+13,y+55,338,34,17);return q;});
  arrow(s,nodes[0],nodes[1]);arrow(s,nodes[1],nodes[2]);arrow(s,nodes[2],nodes[3],'bottom','top');
  arrow(s,nodes[3],nodes[4],'left','right');arrow(s,nodes[4],nodes[5],'left','right');
  txt(s,'Model audit','J03–J05: một lượt dựng mô hình trong audit baseline',63,345,760,30,17,true,C.blue);
  const j6=rect(s,'Job J06',63,535,364,88,C.pale);txt(s,'Panel heading','J06 sau baseline',78,545,334,30,18,true);txt(s,'J06 detail','Đối soát count và KPI',78,585,334,28,17);
  arrow(s,nodes[5],j6,'bottom','top');
  rect(s,'P1 transaction',458,510,759,118,C.pale);txt(s,'Panel heading','P1, cùng giao dịch trước commit',474,521,727,32,18,true,C.k01);
  txt(s,'P1 boundary','Nạp 3 họ, dựng Fact/Mart và so tổng Fact–Mart. Lỗi ở một họ thì rollback cả kỳ.',474,568,727,57,17);
 }else if(item.kind==='physical'){
  const colors=[C.blue,C.k01,'#9C601D'];
  const dims=[['dw.dim_month','PK month_key'],['dw.dim_agency','PK agency_key'],['dw.dim_action_category','PK category_key']].map((b,j)=>{const x=63+j*395;const q=rect(s,'Dimension '+j,x,225,364,92);txt(s,'Panel heading',b[0],x+12,238,340,30,17,true,colors[j]);txt(s,'Dimension PK '+j,b[1]+'  (1)',x+12,281,340,27,17);return q;});
  const facts=[['dw.fact_employment_snapshot','report_month_key\nsnapshot_month_key\nagency_key'],['dw.fact_accessions','report_month_key, effective_month_key\nagency_key, category_key'],['dw.fact_separations','report_month_key, effective_month_key\nagency_key, category_key']].map((b,j)=>{const x=63+j*395;const q=rect(s,'Fact '+j,x,457,364,150);txt(s,'Panel heading',b[0],x+12,469,340,28,16,true);txt(s,'Fact FK '+j,b[1],x+12,517,340,82,15);return q;});
  // Separate orthogonal buses keep the eight FK paths visible instead of overpainting one elbow.
  const segment=(name,x1,y1,x2,y2,color)=>s.shapes.add({name,geometry:'connector',kind:'straight',position:{left:Math.min(x1,x2),top:Math.min(y1,y2),width:Math.abs(x2-x1),height:Math.abs(y2-y1)},line:{style:'solid',fill:color,width:1.5}});
  const buses=[{x:245,y:350,targets:[125,520,915]},{x:640,y:384,targets:[245,640,1035]},{x:1035,y:418,targets:[760,1155]}];
  buses.forEach((b,j)=>{segment('FK trunk '+j,b.x,317,b.x,b.y,colors[j]);segment('FK bus '+j,Math.min(b.x,...b.targets),b.y,Math.max(b.x,...b.targets),b.y,colors[j]);b.targets.forEach((x,k)=>{segment('FK relationship '+j+' '+k,x,b.y,x,457,colors[j]);txt(s,'FK many '+j+' '+k,'N',x+5,434,22,22,13,true,colors[j]);});});
  txt(s,'Physical cardinality','1:N từ Dimension tới Fact, màu đường theo Dimension',63,635,1154,26,16,false,C.grey);
  txt(s,'Physical lineage','PK mỗi Fact: (file_id, source_row_ordinal), FK ghép về đúng bảng ODS',63,611,1154,26,16,false,C.grey);
 }else if(item.kind==='restore'){
  const nodes=item.body.steps.map((b,j)=>node(s,'Restore '+j,b[0]+' '+b[1],b[2],63+j*295,225,269,164));
  nodes.slice(1).forEach((n,j)=>arrow(s,nodes[j],n));
  table(s,item.body.rows,{y:420,h:210,cols:[570,584]});
 }else if(item.kind==='bi_route'){
  const nodes=item.body.map((b,j)=>node(s,'BI route '+j,b[0],b[1],63+j*295,235,269,220));
  nodes.slice(1).forEach((n,j)=>arrow(s,nodes[j],n));
  claim(s,item.claim,515);
 }else throw Error('Unknown exhibit '+item.kind);
 if(item.issue)txt(s,'Data issue',item.issue,63,650,1154,22,11,false,'#C00000');
 s.speakerNotes.text=makeSpeakerNotesParagraphs({cues:[item.primary?`Thời lượng mục tiêu: ${item.seconds} giây. `+item.cue:'Trang tra cứu khi được hỏi. '+item.cue],sources:item.sources.map(currentURL)});
 const png=await p.export({slide:s,format:'png',scale:1});await fs.writeFile(path.join(build,`slide-${item.id}.png`),new Uint8Array(await png.arrayBuffer()));
 const layout=await s.export({format:'layout',detail:'full'});await fs.writeFile(path.join(build,`slide-${item.id}.layout.json`),await layout.text());
}
if(p.slides.items.length!==25)throw Error('Expected exactly the section 45–69');
const candidate=path.join(build,'candidate.pptx');await(await PresentationFile.exportPptx(p)).save(candidate);
const revision=process.env.BUILD_REVISION??'r1';
const finalPath=path.join(build,revision,'output','TV3_G5_C06_C07_P1_45_69.pptx');await fs.mkdir(path.dirname(finalPath),{recursive:true});
await finalizePresentation({workspaceDir:root,candidatePath:candidate,finalPath,pythonExecutable:python,
 integrityValidatorPath:path.join(skill,'container_tools/inspect_presentation_package_integrity.py'),layoutValidatorPath:path.join(skill,'container_tools/inspect_presentation_layout_geometry.py'),
 explicitTotalSlideCount:25,maxTotalSlideCount:25,sourcePresentationPath:source,
 sourceTemplatePath:template,
 layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry','--cover-role','preserve',...[...new Set(tableOwners)].flatMap(n=>['--require-native-table-slide',String(n)]),'--require-data-issue-slide','24','--require-data-issue-slide','25'],
 requiredNativeTableOwnerSlides:[...new Set(tableOwners)],requiredNativeChartOwnerSlides:[],fontPolicy:{basis:'reference',families:['Arial'],referencePath:template,referenceSha256:crypto.createHash('sha256').update(await fs.readFile(template)).digest('hex')},
 verifyArtifactToolImport:true,receiptPath:path.join(build,revision,'validation.json')});
await fs.copyFile(finalPath,path.join(out,'TV3_G5_C06_C07_P1_45_69.pptx'));
await fs.writeFile(path.join(build,'render_manifest.json'),JSON.stringify({slides:25,ids:data.slides.map(x=>x.id),tableOwnerSlides:[...new Set(tableOwners)],primarySlides:data.slides.filter(x=>x.primary).map(x=>x.id),draftIssues:[68,69],template_sha256:crypto.createHash('sha256').update(await fs.readFile(template)).digest('hex')},null,2));
console.log('PASS expanded editable section 45–69, 25 slides; convert the validated PPTX to PDF with bundled LibreOffice');
