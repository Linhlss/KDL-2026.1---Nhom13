// Editable TV3 technical section. Run with the bundled Node/artifact-tool runtime.
import fs from 'node:fs/promises';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath, pathToFileURL } from 'node:url';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'../..');
const modules=process.env.RUNTIME_NODE_MODULES;
const skill=process.env.PRESENTATIONS_SKILL_DIR;
const python=process.env.RUNTIME_PYTHON;
if (!modules || !skill || !python) throw new Error('Set RUNTIME_NODE_MODULES, PRESENTATIONS_SKILL_DIR and RUNTIME_PYTHON from load_workspace_dependencies');
const require=createRequire(path.join(modules,'package.json'));
const {Presentation,PresentationFile}=await import(pathToFileURL(require.resolve('@oai/artifact-tool')).href);
const {defineLayoutSlot,fillLayoutSlot}=await import(pathToFileURL(path.join(skill,'container_tools/native_layout_slots.mjs')).href);
const {makeSpeakerNotesParagraphs,finalizePresentation}=await import(pathToFileURL(path.join(skill,'container_tools/artifact_tool_utils.mjs')).href);
const data=JSON.parse(await fs.readFile(path.join(root,'handoff/TV3_FINAL/slide_sources.json'),'utf8'));
if(data.quality_pass!==152 || data.rerun_pass!==17 || data.source_rows!==9181290) throw new Error('Unverified slide figures');
const build=path.join(root,'.qa/TV3_week4_20261205/slides');
const out=path.join(build,'output');
await fs.mkdir(out,{recursive:true});
const finalName=process.env.SLIDE_OUTPUT_NAME??'TV3_week4_v1.pptx';
const finalPath=path.join(out,finalName);
const p=Presentation.create({slideSize:{width:1280,height:720}});
p.theme.defaultFont='Arial';
p.theme.colorScheme={name:'Nhom13 technical',themeColors:{
 accent1:'#156082',accent2:'#E97132',accent3:'#196B24',accent4:'#0F9ED5',accent5:'#A02B93',accent6:'#4EA72E',
 bg1:'#FFFFFF',bg2:'#F4F8FA',tx1:'#0E2841',tx2:'#52647A',dk1:'#000000',dk2:'#0E2841',lt1:'#FFFFFF',lt2:'#E8E8E8',hlink:'#467886',folHlink:'#96607D'}};
const FONT='Arial',INK='#0E2841',BLUE='#156082',GREY='#52647A',PALE='#F0F6F9';
const base={fontFamily:FONT,insets:0,verticalAlignment:'top'};
const bodyMaster=p.masters.add('TV3 Body master');
bodyMaster.background.ref={index:1001,schemeColor:'bg1'};
const bodyLayout=p.layouts.add('TV3 Technical body');bodyLayout.setParentLayoutId(bodyMaster.id);
const titleSlot=defineLayoutSlot(bodyLayout,{name:'Title',type:'title',index:0,position:{left:60,top:45,width:1160,height:65},style:{...base,fontSize:'32pt',bold:true,color:INK}});
const subtitleSlot=defineLayoutSlot(bodyLayout,{name:'Subtitle',type:'subtitle',index:1,position:{left:60,top:122,width:1160,height:62},style:{...base,fontSize:'17.5pt',color:GREY}});
const footerSlot=defineLayoutSlot(bodyLayout,{name:'Source footnote',type:'body',index:2,position:{left:60,top:668,width:1160,height:26},style:{...base,fontSize:'10pt',italic:true,color:GREY}});
const coverMaster=p.masters.add('TV3 Cover master');coverMaster.background.ref={index:1001,schemeColor:'dk2'};
const coverLayout=p.layouts.add('TV3 Cover');coverLayout.setParentLayoutId(coverMaster.id);
const coverTitle=defineLayoutSlot(coverLayout,{name:'Title',type:'title',index:0,position:{left:65,top:213,width:1150,height:165},style:{...base,fontSize:'46pt',bold:true,color:'#FFFFFF'}});
const coverSub=defineLayoutSlot(coverLayout,{name:'Subtitle',type:'subtitle',index:1,position:{left:65,top:412,width:1150,height:75},style:{...base,fontSize:'25pt',color:'#D8E8EF'}});
function text(slide,name,value,left,top,width,height,size=20,color=INK,bold=false){
 const s=slide.shapes.add({name,geometry:'textbox',position:{left,top,width,height},fill:'none',line:{style:'solid',fill:'none',width:0}});
 s.text=value;s.text.style={...base,fontSize:`${size}pt`,color,bold};return s;
}
function rect(slide,name,left,top,width,height,fill=PALE){
 return slide.shapes.add({name,geometry:'rect',position:{left,top,width,height},fill,line:{style:'solid',fill:'#CFDEE7',width:1.3}});
}
function node(slide,name,heading,body,left,top,width,height=145){
 const r=rect(slide,name,left,top,width,height);
 text(slide,name+' heading',heading,left+14,top+16,width-28,46,19,BLUE,true);
 if(body)text(slide,name+' detail',body,left+14,top+64,width-28,height-70,17.5,GREY);
 return r;
}
function arrow(slide,from,to,kind='straight',fromSide='right',toSide='left',dashed=false){
 return slide.shapes.connect(from,to,{kind,fromSide,toSide,line:{style:dashed?'dashed':'solid',fill:BLUE,width:2},tail:{type:'triangle',width:'sm',length:'sm'}});
}
function body(title,subtitle,source){
 const s=p.slides.add({layoutId:bodyLayout.id});fillLayoutSlot(s,titleSlot,title);fillLayoutSlot(s,subtitleSlot,subtitle);fillLayoutSlot(s,footerSlot,source);return s;
}
function table(slide,values,top=215,widths=[400,350,410],height=340,aligns=[]){
 const t=slide.tables.add({rows:values.length,columns:values[0].length,left:60,top,width:1160,height,columnWidths:widths,values});
 t.borders.assign({style:'solid',fill:'#D5E1E8',width:1});
 for(let r=0;r<values.length;r++)for(let c=0;c<values[0].length;c++){
  const cell=t.getCell(r,c);cell.fill=r===0?INK:(r%2?PALE:'#FFFFFF');
  cell.text.style={fontFamily:FONT,fontSize:'18pt',bold:r===0,color:r===0?'#FFFFFF':INK,alignment:aligns[c]??'left',verticalAlignment:'middle'};
 }
 return t;
}
const repo='https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week4-delivery/';
const sources=(...paths)=>paths.map(file=>repo+file);
function notes(slide,cues,files){slide.speakerNotes.text=makeSpeakerNotesParagraphs({cues,sources:sources(...files)});}
// 1: Plain technical cover, matching the Arial/navy style of TV1's source deck.
{
 const s=p.slides.add({layoutId:coverLayout.id});
 fillLayoutSlot(s,coverTitle,'Kho dữ liệu\nnhân sự liên bang');fillLayoutSlot(s,coverSub,'ETL, đối soát và bàn giao kỹ thuật');
 text(s,'Audience','NHÓM 13  /  PHẦN TRÌNH BÀY TV3',65,70,1145,45,18,'#B6D4E1',true);
 const date=text(s,'Date','06/12/2026',65,585,1000,32,17.5,'#D8E8EF');date.text.italic=true;
 notes(s,['Phần này giải thích cách nhóm biến 12 file OPM/EHRI thành kho dữ liệu và Mart phục vụ báo cáo. Tôi tập trung vào grain, vai trò thời gian và bằng chứng chạy lại. Kết quả kỹ thuật TV3 được tách rõ khỏi nghiệm thu Power BI và các xác nhận độc lập còn chờ.'],['docs/07_runbook.md','handoff/TV3_FINAL/README.md']);
}
// 2: Native editable architecture diagram.
{
 const s=body('12 nguồn đi qua cùng chuỗi kiểm soát','9.181.290 bản ghi nguồn thuộc bốn kỳ 03–06/2025','Nguồn: Inventory TV2 và lượt G3 TV3 ngày 05/12/2026');
 const a=node(s,'Parquet','Parquet','12 file\nSHA-256',60,250,190);
 const b=node(s,'ODS','Staging / ODS','Lineage nguồn\nChuẩn hóa kiểu',300,250,210);
 const c=node(s,'DW','DW','3 Fact\n3 Dimension',560,250,185);
 const d=node(s,'Mart','Mart','4 bảng tổng hợp\nGrain đã chốt',795,250,205);
 const e=node(s,'PowerBI','Power BI','Report TV4\nFilter và DAX',1050,250,170);
 arrow(s,a,b);arrow(s,b,c);arrow(s,c,d);arrow(s,d,e);
 text(s,'Job description','J00–J02 kiểm nguồn, nạp COPY và chuẩn hóa ODS',60,465,1160,55,21,INK,true);
 text(s,'Model description','J03–J06 dựng Dim/Fact/Mart, đối soát và ghi audit theo từng lượt',60,540,1160,75,20,GREY);
 notes(s,['Mỗi file giữ filename, version và SHA trong metadata. Cặp file_id và source_row_ordinal đi xuyên các tầng để truy lại bản ghi. J00 chặn nguồn sai trước khi nạp. Staging giữ raw, ODS bổ sung kiểu và cờ chất lượng, sau đó ETL mới xuất bản Fact và Mart.'],['docs/03_source_inventory.csv','etl/g2_pipeline.py','diagrams/06_etl_data_flow.drawio']);
}
// 3: Source row grain and time roles.
{
 const s=body('Ba Fact giữ grain của từng dòng nguồn','Khóa lineage chung: file_id + source_row_ordinal','Nguồn: DDL, mapping TV2 và đối soát G3 TV3');
 table(s,[['Fact','Grain','Vai trò tháng'],['Employment','1 dòng Employment','Snapshot + report'],['Accessions','1 dòng sự kiện','Report + effective'],['Separations','1 dòng sự kiện','Report + effective']],220,[330,370,460],315);
 text(s,'Time insight','593 sự kiện khác kỳ vẫn được giữ trong Fact',60,570,1160,47,22,BLUE,true);
 notes(s,['Report month lấy từ phạm vi file, còn effective month của sự kiện được giữ riêng. Employment tổng hợp theo snapshot month; K06 và K07 dùng report month. Vì không có khóa người xuyên bốn file snapshot, 9,18 triệu dòng qua các kỳ không phải số người duy nhất. Các sự kiện khác kỳ vẫn tham gia đúng tổng theo vai trò tháng.'],['sql/03_dw_ddl.sql','docs/04_source_to_target_mapping.csv',data.evidence_directory+'/reports/09_source_quality.csv']);
}
// 4: An explicit relationship matrix avoids merging different FK paths into one bus.
{
 const s=body('Dimension theo tháng và key 0','Month dùng cho các vai trò thời gian, Category dùng cho hai Fact sự kiện','Nguồn: DDL và chính sách Dimension đã chốt');
 table(s,[['Dimension','Áp dụng trong Fact','Khóa nghiệp vụ'],['Month','Cả ba Fact','YYYYMM'],['Agency','Cả ba Fact','month + agency_code'],['Category','Accessions, Separations','month + family + code']],220,[300,440,420],315);
 text(s,'Aggregate rule','ETL tổng hợp riêng từng Fact rồi ghép kết quả vào bốn Mart',60,565,1160,45,20,BLUE,true);
 text(s,'Unknown rule','Key 0 giữ dòng chưa tra được mã trong tổng',60,615,1160,35,18,GREY);
 notes(s,['Mô hình dùng Dimension theo tháng và cập nhật nhãn Type 1 trong cùng khóa tháng, chưa có SCD2. Agency và Category dùng surrogate key; bảng này ghi khóa nghiệp vụ để làm rõ phạm vi duy nhất. Employment chỉ dùng Month và Agency, còn hai Fact sự kiện dùng thêm Category. Lookup chưa map được giữ key 0 và tiếp tục nằm trong tổng.'],['docs/08_dimension_policy.md','sql/03_dw_ddl.sql','sql/04_create_marts.sql','diagrams/09_dw_physical_overall.drawio']);
}
// 5: Actual local technical checks.
{
 const s=body('Lượt G3 mới giữ nguyên dữ liệu sau rerun','TV3 chạy trên DB sạch với PostgreSQL 18.7','Nguồn: Log TV3 ngày 05/12/2026. QA TV5 còn chờ kiểm độc lập');
 table(s,[['Kiểm tra','Kết quả TV3','Phạm vi'],['Nguồn qua các tầng','9.181.290 dòng','12 file, bốn tháng'],['J06','84 PASS','12 DAX còn PENDING'],['Chất lượng và FK','152/152 PASS','Raw/ODS, ordinal, time role'],['Rerun May','17/17 không đổi','Count và digest'],['Agency Unknown','0 dòng','Cả ba họ dữ liệu']],205,[390,340,430],390);
 notes(s,['Rerun kiểm lại hash rồi bỏ qua J01/J02 cho ba file May đã nạp. ETL dựng lại mô hình May và so digest có thứ tự trên 17 phạm vi snapshot, gồm định danh nguồn và mọi cột nghiệp vụ Dim/Fact/Mart. Regression cũng cố tình gây lỗi file, COPY và count để kiểm rollback. Mười hai kiểm DAX vẫn chờ người kiểm trên Power BI.'],[data.evidence_directory+'/acceptance_manifest.json',data.evidence_directory+'/reports/TV3_week3_rerun_results.csv',data.evidence_directory+'/reports/09_quality_checks.csv']);
}
// 6: SQL examples and explicit missing DAX.
{
 const s=body('SQL và DAX cần cùng phiên bản và bộ lọc','283 ca SQL có ID ổn định, 30 giá trị khớp ảnh MVP cũ','Nguồn: SQL TV3 và ảnh MVP TV4. D1–D3 mới chờ actual');
 table(s,[['Ca tháng 04/2025','SQL','D1–D3 mới'],['K01, toàn bộ agency','2.271.969','Chờ actual'],['K06, kỳ báo cáo','7.153','Chờ actual'],['K07, kỳ báo cáo','24.088','Chờ actual'],['K10, agency_code','NULL / BLANK','Chờ actual']],210,[480,290,390],335);
 text(s,'Blank semantics','BLANK và số 0 có ý nghĩa khác nhau',60,575,1160,40,22,BLUE,true);
 notes(s,['Bảng SQL có case_id, phiên bản dữ liệu, filter và đơn vị. Ba mươi giá trị khớp ảnh MVP do TV4 cung cấp, được lưu riêng theo commit ảnh cũ. Bản D1–D3 mới còn 280 ca KPI chờ actual, ba dòng Unknown là SQL_ONLY. Import actual giữ riêng phiên bản DAX, nên actual cũ không trở thành PASS sau khi xuất lại. K04 bỏ lọc agency ở mẫu số. K02 và K03 thiếu tháng trước trả BLANK. K10 chỉ công bố đúng một family và trường VERIFIED/COMPLETE với mẫu số dương.'],['sql/08_dashboard_reference.sql','reports/week4/sql_dax_reference.csv','reports/week4/historical_tv4_mvp/manifest.json','reports/week4/sql_dax_manifest.json']);
}
// 7: Measured benchmark. No historical number is substituted for a new run.
{
 const m=key=>data.benchmark[key].median_ms;
 const fixed=v=>v.toFixed(3).replace('.',',');
 const ratio=(a,b)=>(a/b).toFixed(2).replace('.',',')+' lần';
 const s=body('Hiệu năng SQL trên máy TV3','Một lần làm nóng và ba lần đo mỗi biến thể, kết quả giữ nguyên','Nguồn: TV3, Apple M3 Pro, PostgreSQL 18.7. Chờ TV5 đo độc lập');
 table(s,[['Phép đo','Fact / trước (ms)','Mart / sau (ms)','Tỷ số'],['K01 theo agency',fixed(m('B1/FACT')),fixed(m('B1/MART')),ratio(m('B1/FACT'),m('B1/MART'))],['Index Separations',fixed(m('B2-SEP/BEFORE')),fixed(m('B2-SEP/AFTER')),ratio(m('B2-SEP/BEFORE'),m('B2-SEP/AFTER'))],['Index Employment',fixed(m('B2-EMP/BEFORE')),fixed(m('B2-EMP/AFTER')),ratio(m('B2-EMP/BEFORE'),m('B2-EMP/AFTER'))]],230,[410,260,260,230],300,['left','right','right','right']);
 text(s,'Benchmark scope','Thời gian refresh Power BI cần đo trên bản demo',60,570,1160,45,21,BLUE,true);
 notes(s,['Fact và Mart cho cùng kết quả agency bằng EXCEPT hai chiều. Hai phép đo index cũng giữ nguyên kết quả trước và sau. Trên máy TV3, index Employment nhanh hơn nhẹ; lượt TV1 trước đó chậm hơn, cho thấy kết quả phụ thuộc máy và plan. Mọi index thử nghiệm được xóa khỏi DB benchmark sau đo, không thêm vào schema bàn giao.'],[data.benchmark_directory+'/benchmark_manifest.json',data.benchmark_directory+'/benchmark_results.csv','reports/TV3_week4_benchmark.md']);
}
// 8: Delivery and remaining acceptance gates.
{
 const s=body('Gói bàn giao gắn từng kết luận với bằng chứng','Nguồn, mã, schema, dump và cách chạy lại có version/checksum','Nguồn: Danh mục bàn giao TV3 và checklist nghiệm thu hiện hành');
 table(s,[['Thành phần','Phạm vi'],['Aggregate dump','3 Dimension + 4 Mart'],['Schema SQL','22 bảng + 1 view, không có dữ liệu'],['Mã và log','ETL, SQL, tests, manifest, rerun'],['Hướng dẫn tiếp nhận','Dựng từ Parquet, restore, đối soát']],215,[430,730],320);
 text(s,'Acceptance roles','TV4: DAX    TV5: kiểm độc lập    TV1: chốt bản demo',60,580,1160,45,19,BLUE,true);
 notes(s,['Danh mục chỉ rõ dump tổng hợp phục vụ Power BI, schema-only và cách tạo backup đầy đủ. Người nhận có lệnh chạy từ DB sạch và các kết quả kỳ vọng. Phần hiện có đã được TV3 kiểm kỹ thuật; actual DAX, lượt TV5 tự kiểm, máy demo và bản freeze cần các thành viên tương ứng xác nhận. TV1 nhận bộ slide chỉnh sửa được để ghép vào bài chính.'],['handoff/TV3_FINAL/README.md','handoff/TV3_G3/README.md','handoff/TV3_schema/README.md']);
}
if(p.slides.items.length!==8)throw new Error('Expected 8 total slides');
for(const [i,s] of p.slides.items.entries()){
 const png=await p.export({slide:s,format:'png',scale:1});
 await fs.writeFile(path.join(build,`slide-${String(i+1).padStart(2,'0')}.png`),new Uint8Array(await png.arrayBuffer()));
 const layout=await s.export({format:'layout'});await fs.writeFile(path.join(build,`slide-${i+1}.layout.json`),await layout.text());
}
const candidate=path.join(build,'candidate.pptx');await (await PresentationFile.exportPptx(p)).save(candidate);
const result=await finalizePresentation({workspaceDir:root,candidatePath:candidate,finalPath,pythonExecutable:python,
 integrityValidatorPath:path.join(skill,'container_tools/inspect_presentation_package_integrity.py'),
 layoutValidatorPath:path.join(skill,'container_tools/inspect_presentation_layout_geometry.py'),
 layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry',...[3,4,5,6,7,8].flatMap(n=>['--require-native-table-slide',String(n)])],
 maxTotalSlideCount:8,requiredNativeTableOwnerSlides:[3,4,5,6,7,8],requiredNativeChartOwnerSlides:[],
 fontPolicy:{basis:'design',families:['Arial']},verifyArtifactToolImport:true,
 receiptPath:path.join(build,finalName+'.validation.json')});
await fs.writeFile(path.join(build,'build_receipt.json'),JSON.stringify({finalPath,slides:8,result},null,2));
console.log('PASS editable 8-slide deck exported and validated:',finalPath);
