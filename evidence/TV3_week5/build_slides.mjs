// Update the original eight-slide TV3 deck while retaining its editable objects.
import fs from 'node:fs/promises';
import path from 'node:path';
import crypto from 'node:crypto';
import {createRequire} from 'node:module';
import {fileURLToPath,pathToFileURL} from 'node:url';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'../..');
const {RUNTIME_NODE_MODULES:modules,PRESENTATIONS_SKILL_DIR:skill,RUNTIME_PYTHON:python}=process.env;
if(!modules||!skill||!python)throw Error('Set runtime paths from load_workspace_dependencies');
const require=createRequire(path.join(modules,'package.json'));
const {FileBlob,PresentationFile}=await import(pathToFileURL(require.resolve('@oai/artifact-tool')).href);
const {makeSpeakerNotesParagraphs,finalizePresentation}=await import(pathToFileURL(path.join(skill,'container_tools/artifact_tool_utils.mjs')).href);
const data=JSON.parse(await fs.readFile(path.join(root,'reports/week5/final_data.json'),'utf8'));
if(data.quality_pass!==190||data.source_rows!==11436134||data.v18_values_matched!==34)throw Error('Unverified source data');
const source=path.join(root,data.reference_deck),build=path.join(root,'.qa/TV3_week5_slides');
await fs.mkdir(build,{recursive:true});
const p=await PresentationFile.importPptx(await FileBlob.load(source));
const before=(await p.inspect({select:'$.slides[*]',include:['id','index','layout','elements.id','elements.name','elements.kind','elements.text','elements.position']})).records;
await fs.writeFile(path.join(build,'before.json'),JSON.stringify(before,null,2));
function shape(index,name,value){
 const item=before[index].elements.find(e=>e.name===name);
 if(!item||typeof item.text!=='string')throw Error(`Missing ${index+1}/${name}`);
 p.resolve(item.id).text.replace(item.text,value);
}
function table(index,values,aligns=[]){
 const item=before[index].elements.find(e=>e.kind==='table');if(!item)throw Error('Missing table');
 const t=p.resolve(item.id);
 for(let r=0;r<values.length;r++)for(let c=0;c<values[r].length;c++){
  t.cells.set(r,c,values[r][c]);
  t.getCell(r,c).text.style={fontFamily:'Arial',fontSize:'18pt',bold:r===0,color:r===0?'#FFFFFF':'#0E2841',alignment:aligns[c]??'left',verticalAlignment:'middle'};
 }
}
const repo='https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week5-delivery/';
function notes(i,cues,files){p.slides.items[i].speakerNotes.text=makeSpeakerNotesParagraphs({cues,sources:files.map(f=>f.startsWith('https:')?f:repo+f)});}
function body(i,title,subtitle,foot){shape(i,'Title',title);shape(i,'Subtitle',subtitle);shape(i,'Source footnote',foot);}
shape(0,'Subtitle','ETL, cập nhật OPM và bàn giao kỹ thuật');shape(0,'Date',data.report_date);
notes(0,['Phần kỹ thuật TV3 được cập nhật từ 12 lên 15 file, gồm năm kỳ báo cáo 03–07/2025. Các kết quả chạy trên Mac TV3; máy demo chưa chốt. Nghiệm thu TV5, refresh PostgreSQL–Power BI và bản freeze vẫn cần người phụ trách xác nhận.'],['handoff/TV3_WEEK5/README.md','reports/week5/final_data.json']);
body(1,'15 nguồn đi qua cùng chuỗi kiểm soát','11.436.134 bản ghi nguồn thuộc năm kỳ 03–07/2025','Nguồn: Lượt dựng sạch TV3 ngày '+data.report_date+'; chưa nghiệm thu máy demo');
shape(1,'Parquet detail','15 file\nSHA-256');shape(1,'Mart detail','5 bảng tổng hợp\nGrain đã chốt');
shape(1,'Job description','J00–J02 kiểm nguồn, nạp COPY và chuẩn hóa ODS');
shape(1,'Model description','P1 kiểm catalog OPM, đủ ba họ rồi nạp kỳ mới trong một giao dịch');
notes(1,['Giữ nguyên 12 file baseline và thêm đúng ba file July đã kiểm schema, count và SHA. Lineage file_id và source_row_ordinal đi xuyên các tầng. P1 là lệnh CLI chủ động, chưa phải lịch tự động. Nguồn lỗi hoặc version cần review sẽ chặn công bố kỳ mới.'],['evidence/TV3_week5/reproduce_week5.py','diagrams/TV3_week5_architecture_components.drawio','etl/opm_update.py']);
shape(2,'Time insight','725 sự kiện khác kỳ vẫn được giữ trong Fact');shape(2,'Source footnote','Nguồn: Mapping TV2 a511774, DDL và kiểm dữ liệu G5 TV3');
notes(2,['Một dòng Fact tương ứng một dòng nguồn, không có khóa nhân viên xuyên file. Employment dùng snapshot/report month; Accessions và Separations giữ report month và effective month riêng. 725 trên 153.693 sự kiện khác kỳ báo cáo, khoảng 0,47%. Riêng July có 132 sự kiện effective July 2023; chưa xác định nguyên nhân. Tổng dòng nhiều kỳ không phải số nhân viên duy nhất.'],['reports/week5/mapping_receipt.json','sql/tests/12_g5_action_timing.sql','reports/week5/sql_dax_final.csv']);
shape(3,'Aggregate rule','ETL tổng hợp riêng từng Fact rồi ghép kết quả vào năm Mart');
notes(3,['Agency duy nhất theo month và agency_code; Category theo month, family và code. Nhãn Type 1 trong khóa tháng, chưa có SCD2. Không nối trực tiếp các Fact theo cá nhân. Key 0 giữ Unknown trong tổng. Lookup dẫn xuất có provenance PARTIAL, không đồng nghĩa đã xác minh chính thức. K10 July trả BLANK khi chưa có mẫu số đủ điều kiện.'],['docs/08_dimension_policy.md','diagrams/TV3_week5_dw_physical.drawio','sql/04_create_marts.sql']);
body(4,'Dựng sạch và chạy lại giữ nguyên dữ liệu','TV3 kiểm trên PostgreSQL 18.7; các ca lỗi dùng DB fixture riêng','Nguồn: Manifest lượt dựng sạch và 10 ca kiểm P1 TV3; QA TV5 đang chờ');
table(4,[['Kiểm tra','Kết quả TV3','Phạm vi'],['Nguồn qua các tầng','11.436.134 dòng','15 file, năm tháng'],['J06','105 PASS','15 DAX còn PENDING'],['Chất lượng và FK','190/190 PASS','55 kiểm nối bổ sung'],['Rerun May','18/18 không đổi','Count và digest'],['P1 lặp kỳ July','0 dòng nạp thêm','18 phạm vi không đổi']]);
notes(4,['P1 nạp thêm 2.254.844 dòng July, chạy lặp trả NO_NEW_MONTH. Fingerprint có thứ tự kiểm 18 phạm vi: định danh nguồn, lineage Staging/ODS và toàn bộ cột nghiệp vụ Dim/Fact/Mart. Mười ca kiểm P1 gồm thiếu họ, lệch schema, checksum đổi, sai tháng, count sai, lỗi ở file thứ hai phải rollback cả kỳ, và các ca thành công/lặp. J06 không tự nhận các ca DAX là PASS.'],[data.evidence_directory+'/replay_manifest.json',data.evidence_directory+'/p1_regression.json',data.evidence_directory+'/g5_verification/g5_verification.json']);
body(5,'SQL khớp 34 giá trị trong hồ sơ v18','Tám bảng aggregate dựng mới khớp dữ liệu nghiệp vụ của snapshot v18','Nguồn: TV3 so với hồ sơ v18; chưa chạy lại DAX trực tiếp hoặc QA TV5');
table(5,[['Ca đối chiếu','SQL dựng mới','Hồ sơ DAX v18'],['K01 July, toàn agency','2.224.444','2.224.444'],['K06 July, report month','7.760','7.760'],['K07 July, report month','22.640','22.640'],['D4, sự kiện khác kỳ','725','725']]);
shape(5,'Blank semantics','BLANK và số 0 có ý nghĩa khác nhau');
notes(5,['Hồ sơ tích hợp v18 gắn TV4 f3dfe814 và source_sha d1598d02. So sánh mọi cột nghiệp vụ của tám bảng, bỏ surrogate agency/category để so khóa tự nhiên. Có 34 giá trị khớp, gồm hai ca nhãn tháng; JSON gốc không ghi người thao tác. Đây là tái sử dụng bằng chứng ghi sẵn, không phải lượt chạy DAX mới hay QA TV5. Bộ SQL 332 ca mới có 329 PENDING_TV4 và ba SQL_ONLY, kèm template actual theo đúng dump SHA.'],['reports/week5/v18_comparison.json','reports/week5/sql_dax_final.csv','reports/week5/sql_dax_manifest.json','https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/c569c4cbb9354f39b80d58043ff0ee97334bb583/handoff/G5_REPORT/evidence-v18/DAX-SQL-v18.json']);
const m=k=>data.benchmark[k].median_ms,fmt=v=>v.toFixed(3).replace('.',','),ratio=(a,b)=>(a/b).toFixed(2).replace('.',',')+' lần';
body(6,'Hiệu năng SQL trên máy TV3','Một lần làm nóng và ba lần đo mỗi biến thể, kết quả giữ nguyên','Nguồn: TV3, Apple M3 Pro, 18 GiB RAM, PostgreSQL 18.7; chờ TV5 tự đo');
table(6,[['Phép đo','Fact / trước (ms)','Mart / sau (ms)','Tỷ số'],['K01 theo agency',fmt(m('B1/FACT')),fmt(m('B1/MART')),ratio(m('B1/FACT'),m('B1/MART'))],['Index Separations',fmt(m('B2-SEP/BEFORE')),fmt(m('B2-SEP/AFTER')),ratio(m('B2-SEP/BEFORE'),m('B2-SEP/AFTER'))],['Index Employment',fmt(m('B2-EMP/BEFORE')),fmt(m('B2-EMP/AFTER')),ratio(m('B2-EMP/BEFORE'),m('B2-EMP/AFTER'))]],['left','right','right','right']);
notes(6,['Đo trên DB clone riêng có 15 file và 11.436.134 dòng nguồn. Mỗi biến thể có một warm-up và ba EXPLAIN ANALYZE BUFFERS; báo median. Kiểm EXCEPT hai chiều để bảo đảm kết quả như nhau. Chỉ số trước/sau lớn hơn một là nhanh hơn trong lượt đo này; không suy rộng sang máy demo. Index thử nghiệm đã xóa. Refresh Power BI chưa đo được trên Mac.'],[data.benchmark_directory+'/benchmark_manifest.json',data.benchmark_directory+'/benchmark_results.csv','reports/TV3_week5_benchmark.md']);
body(7,'Gói bàn giao có lệnh dựng sạch và kiểm restore','Dump aggregate và schema gắn SHA-256, nguồn và log có phiên bản','Nguồn: TV3 đã restore kiểm khớp; các mục nghiệm thu nhóm vẫn ở REVIEW');
table(7,[['Thành phần','Phạm vi'],['Aggregate dump','3 Dimension + 5 Mart'],['Schema SQL','23 bảng + 1 view, không có dữ liệu'],['Mã và log','ETL, SQL, 10 ca P1, manifest, rerun'],['Hướng dẫn tiếp nhận','Dựng sạch, restore, đối soát, phục hồi']]);
shape(7,'Acceptance roles','TV4: refresh/DAX    TV5: tự kiểm    TV1: demo, slide chung, freeze');
notes(7,['Aggregate dump chỉ có tám bảng Dim/Mart phục vụ model, không chứa Fact/ODS/raw. Schema-only có đầy đủ 23 bảng, một view, một function và bốn sequence nhưng không có dữ liệu. Muốn kho đầy đủ phải dựng từ Parquet theo runbook. Người dùng xác nhận máy demo và slide chung chưa chốt, kết quả TV5 chưa có. Bộ tám slide này có thể ghép vào bài chung khi có link.'],['handoff/TV3_WEEK5/README.md','docs/TV3_week5_runbook.md','reports/week5/final_data.json']);
if(p.slides.items.length!==8)throw Error('Slide count changed');
for(const[i,s]of p.slides.items.entries()){
 const png=await p.export({slide:s,format:'png',scale:1});await fs.writeFile(path.join(build,`slide-${i+1}.png`),new Uint8Array(await png.arrayBuffer()));
 const layout=await s.export({format:'layout',detail:'full'});await fs.writeFile(path.join(build,`slide-${i+1}.layout.json`),await layout.text());
}
const candidate=path.join(build,'candidate.pptx');await(await PresentationFile.exportPptx(p)).save(candidate);
const finalPath=path.join(root,'handoff/TV3_WEEK5/TV3_ETL_DW_week5.pptx');
const result=await finalizePresentation({workspaceDir:root,candidatePath:candidate,finalPath,pythonExecutable:python,
 integrityValidatorPath:path.join(skill,'container_tools/inspect_presentation_package_integrity.py'),layoutValidatorPath:path.join(skill,'container_tools/inspect_presentation_layout_geometry.py'),
 layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry',...[3,4,5,6,7,8].flatMap(n=>['--require-native-table-slide',String(n)])],maxTotalSlideCount:8,requiredNativeTableOwnerSlides:[3,4,5,6,7,8],requiredNativeChartOwnerSlides:[],
 fontPolicy:{basis:'reference',families:['Arial'],referencePath:source,referenceSha256:crypto.createHash('sha256').update(await fs.readFile(source)).digest('hex')},sourcePresentationPath:source,verifyArtifactToolImport:true,receiptPath:path.join(build,'validation.json')});
await fs.writeFile(path.join(root,'handoff/TV3_WEEK5/slide_sources.json'),JSON.stringify({source_sha256:crypto.createHash('sha256').update(await fs.readFile(source)).digest('hex'),data_file:'reports/week5/final_data.json',slides:8,editable_tables:6,font:'Arial',validation:{package:'PASS',layout:'PASS',artifact_tool_reimport:'PASS'},private_receipt_sha256:crypto.createHash('sha256').update(await fs.readFile(path.join(build,'validation.json'))).digest('hex')},null,2)+'\n');
console.log('PASS edited original 8-slide deck:',finalPath);
