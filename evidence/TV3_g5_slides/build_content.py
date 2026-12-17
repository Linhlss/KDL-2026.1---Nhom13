"""Prepare the exact 45–69 section from pinned repo and actual TV3 evidence."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
R=ROOT/'reports/TV3_G5_20261216'
E=json.loads((R/'technical_evidence.json').read_text())
D=json.loads((ROOT/'reports/week5/final_data.json').read_text())
assert E['status']=='PASS' and E['aggregate_equivalence'].startswith('ALL_EIGHT')
emp=E['employment_sample'];event=E['event_sample']
fmt=lambda n:f'{n:,}'.replace(',','.')
EV='evidence/TV3_week5/run_20261213/'
TECH='reports/TV3_G5_20261216/technical_evidence.json'
items=[]
def add(id,title,subtitle,kind,body,sources,cue,*,seconds=0,claim=None,issue=None):
    items.append(dict(id=id,title=title,subtitle=subtitle,kind=kind,body=body,sources=sources,cue=cue,
        seconds=seconds,primary=seconds>0,claim=claim,issue=issue,section='C06' if id<59 else 'C07 và P1'))

add(45,'Từ Parquet đến Power BI','Mỗi lớp giữ một vai trò trong luồng dữ liệu G5','flow',
 [['Parquet','12 file ban đầu\n3 file July'],['Staging / ODS','Raw text\nKiểu và lineage'],['DW','3 Fact\n3 Dimension'],['Mart','5 bảng tổng hợp\nTheo grain'],['Power BI','KPI và bộ lọc\nD1–D4']],
 ['etl/g3_pipeline.py','sql/03_dw_ddl.sql','sql/04_create_marts.sql',TECH],
 'Em phụ trách kiến trúc, kho dữ liệu và ETL. Khi người xem chọn tháng trên Power BI, kết quả đi từ tệp OPM qua các lớp có nhiệm vụ riêng. Staging giữ giá trị nguồn. ODS chuẩn hóa kiểu và giữ cờ chất lượng. Fact lưu bản ghi đúng grain, còn Mart tổng hợp trước khi Power BI đọc. Bộ ban đầu có 12 file của bốn kỳ. P1 bổ sung ba file July, đưa phạm vi G5 lên năm kỳ. Điểm cần theo dõi xuyên suốt là cùng dữ liệu, cùng vai trò tháng và có đường truy ngược về nguồn.',
 seconds=60,claim=['Dấu vết theo từng dòng','file_id và source_row_ordinal đi xuyên các tầng; mỗi KPI gắn phạm vi kỳ cụ thể'])
add(46,'Công nghệ theo vai trò triển khai','Bộ công cụ hiện dùng trong pipeline và báo cáo','table',
 [['Công nghệ','Vai trò','Lý do trong thiết kế'],['Parquet / PyArrow','Đọc dữ liệu cột','Giữ schema, kiểm số dòng nguồn'],['Python / psycopg','Điều phối và COPY','Kiểm nguồn, giao dịch, audit'],['PostgreSQL 18.7','ODS, DW và Mart','Khóa, kiểu dữ liệu, SQL đối soát'],['Power BI Desktop','Mô hình và dashboard','DAX, slicer, drill-through']],
 ['requirements.txt','docs/07_runbook.md',TECH],
 'Giải thích vai trò từng công cụ bằng bước đang chạy trong pipeline. Phiên bản PostgreSQL 18.7 là máy TV3 đã kiểm; nhóm cần ghi phiên bản riêng của máy demo. Power BI Desktop dùng Windows.')
add(47,'Cấu hình của lượt kiểm TV3','Tách cấu hình đã đo khỏi máy demo chưa được nhóm chốt','table',
 [['Thành phần','Lượt TV3 đã kiểm','Bản demo của nhóm'],['Máy / OS','Apple M3 Pro, macOS 27.0','Chờ xác nhận'],['CPU / RAM','11 logical CPU, 18 GiB','Chờ xác nhận'],['Database','PostgreSQL 18.7, local','Theo cấu hình máy được chọn'],['Dữ liệu','15 file, 03–07/2025','Chốt cùng dump/report'],['Power BI','Kiểm dump và nguồn mô hình','TV4 Refresh trên Windows']],
 ['reports/week5/final_data.json',TECH,'handoff/G5_REPORT/README.md'],
 'Số benchmark ngày 13/12 là từ máy Mac TV3. Đối chiếu dump ngày 16/12 chạy trên cùng hệ local; không suy ra đã diễn tập ở máy demo. Bản PostgreSQL N17 đang cấu hình server 127.0.0.1:55413 và database workforce_g5_extensions.')
add(48,'Một dòng đi từ file vào ODS','Ví dụ Employment tháng 04/2025, agency AF','lineage',
 [['File nguồn','Employment 202504 v4','Dòng '+str(emp['source_row_ordinal'])],['Staging','file_id = '+str(emp['file_id']),'source_row_ordinal = '+str(emp['source_row_ordinal'])],['ODS','count_value = 1','agency_code = AF'],['Fact','snapshot_month_key = 202504','agency_key = '+str(emp['agency_key'])]],
 [TECH,'etl/g2_pipeline.py','sql/00_raw_ref_ods_ddl.sql','sql/03_dw_ddl.sql'],
 'Ở đây em dùng một bản ghi thật của Employment tháng 04. File được đăng ký với file_id 4, và dòng được chọn có ordinal 26. Cặp khóa này giữ nguyên khi đi từ Staging qua ODS đến Fact. Trường count nguồn là chuỗi một, ODS chuyển thành số nguyên một. Fact gắn tháng snapshot và khóa Agency theo phạm vi tháng. Khi một phép tổng hợp có sai khác, em có thể quay lại đúng file và dòng để kiểm. Ordinal là khóa truy vết kỹ thuật trong file, không phải mã nhân viên dùng xuyên nhiều kỳ.',seconds=60,
 claim=['Khóa lineage của ví dụ','(file_id, source_row_ordinal) = ('+str(emp['file_id'])+', '+str(emp['source_row_ordinal'])+') trong kho TV3'])
add(49,'Manifest gắn nguồn với lượt nạp','Ví dụ một file của baseline, giữ version và SHA-256','table',
 [['Trường','Giá trị','Cách dùng'],['filename','employment_202504_v4.parquet','Chọn đúng họ và kỳ'],['file_id / version','4 / v4','Truy tới Staging, ODS và audit'],['report_month','202504','Phạm vi kỳ phát hành'],['row_count','2.271.969','So số dòng qua tầng'],['SHA-256','d0bfcf7158fb…','So toàn bộ hash trước khi nạp']],
 [TECH,'docs/03_source_inventory.csv','sql/00_raw_ref_ods_ddl.sql'],
 'SHA được rút gọn trên slide để đọc; bản đầy đủ nằm trong nguồn dẫn. Audit còn ghi job, thời gian, trạng thái và code version. Không đưa credential vào manifest công khai.')
add(50,'Ba Fact có grain riêng','Employment là snapshot; Accessions và Separations là sự kiện','table',
 [['Fact','Một dòng đại diện','Vai trò tháng'],['Employment','Một dòng snapshot nguồn','Report và snapshot'],['Accessions','Một dòng tiếp nhận nguồn','Report và effective'],['Separations','Một dòng rời đi nguồn','Report và effective']],
 ['sql/03_dw_ddl.sql','docs/04_source_to_target_mapping.csv'],
 'Ba Fact có cùng đường truy về file nhưng mô tả các đơn vị khác nhau. Employment phục vụ quy mô nhân sự tại một kỳ snapshot. Accessions và Separations lưu các hành động theo kỳ báo cáo và giữ tháng hiệu lực riêng. Vì dữ liệu không có khóa người xuyên file, nhóm không nối các Fact để suy ra lịch sử cá nhân. Cách này cũng giúp tránh nhân bản kết quả khi một cơ quan có nhiều dòng ở các họ. Em aggregate từng Fact theo grain của KPI trước, rồi mới kết hợp kết quả trong Mart.',seconds=60,
 claim=['Đơn vị đếm','Tổng qua nhiều snapshot không phải số nhân viên duy nhất'])
add(51,'Mô hình vật lý của kho','Ba Fact dùng Dimension phù hợp với vai trò nghiệp vụ','physical',{},
 ['diagrams/TV3_week5_dw_physical.drawio',EV+'physical_catalog.json','sql/03_dw_ddl.sql'],
 'Hình tập trung quan hệ DW để đọc được trên slide. Sơ đồ vật lý overall trong nguồn có toàn bộ 23 bảng, một view, 22 PK, 35 FK và 92 cột DW/Mart. Mỗi Fact còn có FK lineage về ODS. Hai Fact sự kiện dùng thêm Category; Employment không dùng Category.')
add(52,'Fact Employment theo snapshot','Khóa dòng là file_id và source_row_ordinal','table',
 [['Trường / nhóm','Kiểu','Vai trò'],['file_id + source_row_ordinal','bigint','PK, FK về ODS'],['report_month_key','integer','Kỳ của file nguồn'],['snapshot_month_key','integer','Tháng tính headcount'],['agency_key','bigint','FK Agency theo tháng'],['count_value','bigint','Giá trị cộng cho K01'],['agency_lookup_state, dq_flags','text, text[]','Theo dõi lookup và chất lượng']],
 ['sql/03_dw_ddl.sql',TECH],
 'Fact Employment có 9 cột. Tách report month và snapshot month ngay trong schema. count_value có ràng buộc không âm, PK lineage ngăn cùng một dòng xuất hiện hai lần trong Fact.')
add(53,'Fact sự kiện giữ cả hai mốc tháng','Ví dụ Separations báo cáo July nhưng hiệu lực July 2023','table',
 [['Trường','Giá trị thật','Nghĩa trong phép đếm'],['file_id / ordinal',f"{event['file_id']} / {event['source_row_ordinal']}",'Truy về đúng dòng nguồn'],['report_month_key',str(event['report_month_key']),'Kỳ tính K07 trên D2'],['effective_month_key',str(event['effective_month_key']),'Kỳ hiệu lực dùng D4'],['agency_code / category_code',event['agency_code']+' / '+event['category_code'],'Phạm vi phân loại hành động'],['count_value / dq_flags','1 / TIME_DIFFERS_FROM_REPORT','Giữ dòng và ghi cờ lệch kỳ']],
 [TECH,'sql/tests/12_g5_action_timing.sql','sql/03_dw_ddl.sql'],
 'Ví dụ là file separations_202507_v5.parquet, ordinal 837. Lưu cả hai vai trò thời gian giúp trả lời hai câu hỏi khác nhau. Nhóm chưa xác minh nguyên nhân 132 sự kiện mang kỳ hiệu lực July 2023 nên không suy diễn đây là lỗi cần sửa.')
add(54,'SQL đọc lớp tổng hợp đã xuất bản','Ví dụ K01 theo agency trong tháng 04/2025','sql',
 dict(query="SELECT agency_code, SUM(headcount) AS headcount\nFROM mart.workforce_monthly\nWHERE month_key = 202504\nGROUP BY agency_code\nORDER BY agency_code;",rows=[['Điểm kiểm','Kết quả'],['AF tháng 04','170.447'],['Toàn bộ agency tháng 04','2.271.969'],['Grain bảng','month_key + agency_key']]),
 ['sql/04_create_marts.sql','sql/08_dashboard_reference.sql',TECH],
 'Chỉ định tháng trước khi cộng headcount. Bảng Mart có một dòng mỗi tháng và agency; cùng cơ quan ở nhiều tháng không phải các người khác nhau để cộng thành headcount duy nhất.')
add(55,'Năm Mart phục vụ các câu hỏi BI','Mỗi bảng có grain và đơn vị riêng','table',
 [['Mart','Grain','KPI / nơi sử dụng'],['Workforce','Tháng × agency','Headcount, K01–K04, D1/D3'],['Personnel flows','Tháng × agency','K06–K08, D2'],['Category flows','Tháng × agency × family × category','Lượt theo loại hành động, D2'],['DQ coverage','Tháng × family × lookup_field','K10 trong phạm vi hợp lệ'],['Action timing','Report × effective × family','Lượt theo hai mốc tháng, D4']],
 ['sql/04_create_marts.sql','docs/09_bus_matrix.md','bi/powerbi/g5/postgresql/workforce_mvp_g3_d1.SemanticModel/definition/tables/workforce_monthly.tmdl'],
 'Mart nối thiết kế kho với câu hỏi trên dashboard. Workforce trả lời quy mô nhân sự theo tháng và cơ quan. Hai bảng flows phục vụ tổng tiếp nhận, rời đi và loại hành động. Coverage công bố đúng phạm vi reference đủ điều kiện. Action timing giữ hai tháng để D4 cho phép đổi góc đọc sự kiện. Nhóm aggregate các Fact riêng rồi kết hợp, tránh phép nối raw làm nhân dòng. Power BI đọc các bảng đã có grain ổn định, còn SQL tham chiếu giúp kiểm lại cùng kỳ và bộ lọc.',seconds=60,
 claim=['Ví dụ hiệu năng trên máy TV3','K01 theo agency: Fact 254,220 ms; Mart 0,050 ms, median của 3 lượt sau warm-up'])
add(56,'Kho đầy đủ và gói aggregate','Hai phạm vi phục vụ hai cách tiếp nhận','compare',
 [['Kho dựng từ Parquet','7 schema\nStaging và ODS đầy đủ\n3 Fact, 3 Dimension, 5 Mart\nPhục vụ truy vết và chạy lại'],['Dump phục vụ Power BI','3 Dimension và 5 Mart\n8 bảng aggregate\nGiữ khóa nhất quán trong gói\nPhục vụ model, không có raw/Fact']],
 [EV+'handoff_check.json','handoff/G5_REPORT/README.md',TECH],
 'TV3 đã restore cả schema-only và dump aggregate. Gói schema-only tái tạo cấu trúc nhưng chưa có dữ liệu. Muốn đầy đủ Staging/ODS/Fact phải dựng từ Parquet hoặc nhận full backup ngoài Git. Hai dump G5 và TV3 khác checksum nhưng tám bảng khớp mọi cột nghiệp vụ theo khóa tự nhiên.')
add(57,'Khóa và index theo đường truy vấn','Benchmark TV3 ngày 13/12/2026, PostgreSQL 18.7','table',
 [['Phép đo','Trước, ms','Sau, ms','Cách đọc'],['K01 Fact / Mart','254,220','0,050','Kết quả query bằng nhau'],['Index Separations','6,309','1,085','Cải thiện trong lượt đo'],['Index Employment','218,453','215,270','Chênh nhẹ, có thể nhiễu']],
 ['sql/03_dw_ddl.sql','sql/tests/09_benchmark.sql','reports/week5/benchmark/TV3_20261213/benchmark_manifest.json'],
 'Mỗi biến thể có một warm-up và ba lượt đo, báo median execution time. Cache không bị reset. Các index thử nghiệm được gỡ sau đo; không đưa chúng vào schema bàn giao. Kết quả phụ thuộc máy và plan, TV5 cần đo độc lập.',claim=['Đường lọc thường dùng','Month và Agency dẫn tới Fact; Mart có PK theo grain tổng hợp'])
add(58,'Từ kết quả AF về dòng nguồn','K01 của AF tháng 04/2025 là 170.447','lineage',
 [['KPI','Tháng 202504\nAgency AF','K01 = 170.447'],['Mart workforce','Tháng + agency','headcount = 170.447'],['Employment Fact','snapshot = 202504','agency_code = AF'],['ODS và file',f"file_id {emp['file_id']}, ordinal {emp['source_row_ordinal']}",'Một dòng trong tập nguồn']],
 [TECH,'sql/08_dashboard_reference.sql','docs/04_source_to_target_mapping.csv'],
 'Dùng cùng tháng và agency khi truy ngược. Dòng ordinal 26 là một ví dụ trong tập nguồn góp vào tổng AF, không đại diện cho toàn bộ 170.447. Nguồn, ODS và Fact cùng lineage giúp tìm điểm phát sinh sai khác.')
add(59,'Trình tự ETL và điểm kiểm','Các job giữ nguồn, dựng mô hình rồi đối soát','jobs',
 [['J00','Nguồn','Tên, schema, hash'],['J01','Staging','COPY và ordinal'],['J02','ODS','Kiểu, cờ DQ'],['J03','Dimension','Khóa theo tháng'],['J04','Fact','Grain và lookup'],['J05','Mart','Aggregate trước'],['J06','Đối soát','Count, KPI, audit']],
 ['etl/g3_pipeline.py','etl/g2_pipeline.py','etl/g2_model.py',EV+'technical_manifest.json'],
 'Luồng ETL có các điểm kiểm trước và sau nạp. J00 kiểm nguồn đúng version, hash và schema. J01 nạp Staging bằng COPY, J02 chuẩn hóa trong ODS nhưng vẫn giữ raw text. J03 dựng các khóa chiều, J04 đưa dữ liệu sang Fact đúng grain và giữ Unknown khi thiếu lookup. J05 tạo Mart riêng cho từng câu hỏi. J06 kiểm số dòng và tổng KPI rồi ghi audit. Khi nạp kỳ mới, P1 điều phối đầy đủ ba họ trong một giao dịch. Nhờ vậy lỗi giữa kỳ không để lại kết quả công bố dở. Log kỹ thuật ghi job, thời gian và phiên bản để người nhận chạy lại.',seconds=75)
add(60,'Kiểm đầu vào trước khi nạp','Nguồn thay đổi phải được review trước khi công bố kỳ','table',
 [['Điểm kiểm','Điều kiện','Khi không đạt'],['Họ / kỳ','Đủ Employment, Accessions, Separations','Giữ kỳ chưa công bố'],['Schema','Đúng cột và kiểu nguồn','Từ chối schema drift'],['SHA / version','Khớp release được chọn','Dừng để review phiên bản'],['Giá trị count','Giữ đúng đơn vị bản ghi','Từ chối count không hợp lệ'],['Transaction','Ba họ P1 cùng kỳ','Rollback nếu một bước lỗi']],
 ['etl/opm_update.py','tests/tv3_week5_checks.py',EV+'p1_regression.json'],
 'Lỗi count khác một được kiểm bằng fixture riêng. Không sửa hash hoặc đổi phiên bản để ép một lượt chạy thành PASS. Catalog OPM có thể thay đổi, cần giữ biên nhận đã dùng để đối chiếu.')
add(61,'Ví dụ chuẩn hóa trước và sau','Một dòng Employment AF tháng 04, lineage (4, 26)','table',
 [['Trường / lớp','Trước','Sau'],['count ở Staging / ODS','"1", text','count_value = 1, bigint'],['snapshot_yyyymm ở nguồn / Fact','"202504", text','snapshot_month_key = 202504'],['agency_code / Dimension','AF','agency_key = 147 trong kho TV3'],['file_id / source_row_ordinal','4 / 26','Giữ 4 / 26'],['Cờ chất lượng','Giá trị nguồn được giữ','PAY_REDACTED trong dq_flags']],
 [TECH,'etl/g2_pipeline.py','etl/g2_model.py'],
 'Đây là ví dụ hiện có trong DB, không phải dữ liệu giả lập. Chuyển kiểu count diễn ra trong ODS; khóa chiều và month_key được dựng khi xuất bản mô hình. Giá trị surrogate key là của kho TV3, không dùng nó để so số người giữa các dump.')
add(62,'Giữ dòng khi lookup hoặc giá trị bị thiếu','Phân biệt Unknown, NULL và REDACTED theo ý nghĩa nguồn','table',
 [['Tình huống','Xử lý','Bằng chứng / phạm vi'],['Lookup chưa map','Key 0, giữ trong tổng','Chính sách Dimension, kiểm FK'],['Lương REDACTED','pay_state = REDACTED','1.049.466 dòng Employment T04'],['Lương NULL','pay_state = NULL','4.547 dòng Employment T04'],['Lương hợp lệ','pay_state = VALUE','1.217.956 dòng Employment T04']],
 [TECH,'docs/08_dimension_policy.md','etl/g2_pipeline.py',EV+'g5/reports/09_quality_checks.csv'],
 'Ba nhóm trạng thái lương của Employment tháng 04 cộng lại đúng 2.271.969 dòng. NULL và REDACTED không trở thành lương 0. Trạng thái dẫn xuất PARTIAL của mã tham chiếu được giữ riêng với chất lượng phép nối. Không suy từ việc lookup trong DW khớp thành coverage chính thức đầy đủ.')
layer=[['Họ dữ liệu','Nguồn','Staging','ODS','Fact']]+[[x['family'].capitalize()]+[fmt(x[k]) for k in ('source_rows','staging_rows','ods_rows','fact_rows')] for x in E['april_layers']]
add(63,'Đối soát trước và sau ETL','Tháng 04/2025, cùng file và vai trò tháng','table',layer,
 [TECH,EV+'baseline/reports/07_file_counts.csv',EV+'g5/reports/07_reconciliation.csv'],
 'Bảng này so cùng phạm vi tháng 04 từ nguồn qua Staging, ODS và Fact. Employment có 2.271.969 dòng, Accessions có 7.153 và Separations có 24.088, mỗi tầng giữ đúng số lượng. Khi sang Mart, grain đổi sang nhóm tháng và cơ quan, nên số dòng giảm là có chủ đích. Ví dụ Workforce tháng 04 có 120 nhóm nhưng tổng headcount vẫn bằng 2.271.969. Ngoài count, nhóm kiểm khóa, vai trò tháng và số dòng trước sau JOIN. Các phép kiểm này giúp phân biệt việc aggregate hợp lệ với mất hoặc nhân dữ liệu.',seconds=60,
 claim=['Mart có grain khác Fact','Tháng 04: Workforce 120 nhóm, Flows 94, Category flows 410; tổng KPI vẫn đối soát theo kỳ'])
add(64,'Rerun May giữ nguyên kết quả','Count và digest có thứ tự trên 18 phạm vi','table',
 [['Phạm vi','Nội dung kiểm','Kết quả lượt TV3'],['Metadata nguồn','Định danh, version và SHA','Không đổi'],['Staging / ODS','file_id và ordinal','Không đổi'],['Dimension / Fact','Khóa và cột nghiệp vụ','Không đổi'],['Năm Mart','Toàn bộ dữ liệu theo grain','Không đổi'],['P1 lặp sau July','Cùng 18 phạm vi','0 dòng thêm, không đổi']],
 [EV+'g5/g5_before_may.json',EV+'g5/g5_after_may.json',EV+'g5/g5_after_repeat.json'],
 'Fingerprint Staging/ODS bao phủ lineage, không phải mọi cột raw. Raw file được kiểm SHA riêng. Loại timestamp audit khỏi so sánh bất biến vì timestamp thay đổi theo lượt là hành vi hợp lệ.')
add(65,'P1 phát hiện và nạp một kỳ mới','Lệnh CLI chủ động, có giới hạn kỳ và biên nhận','flow',
 [['Discover','Catalog OPM\n--through 202507'],['Preflight','Đủ 3 họ\nSchema, count, SHA'],['Apply','Một transaction\nCho cả kỳ'],['Publish','Fact và Mart\nGhi receipt'],['Repeat','Không có kỳ mới\n0 dòng thêm']],
 ['etl/opm_update.py','docs/12_g5_mo_rong.md',EV+'g5/g5_manifest.json'],
 'P1 tự thực hiện các bước sau khi người vận hành gọi lệnh. Chưa có scheduler tự chạy định kỳ. Giới hạn through tránh vô tình nhận kỳ chưa review trong buổi demo.',claim=['Điều kiện xuất bản','Thiếu họ hoặc cần review version thì giữ kỳ ở trạng thái chưa nạp'])
add(66,'July thêm 2.254.844 bản ghi','Lượt chạy thật và lần chạy lại có biên nhận riêng','table',
 [['Họ dữ liệu','Lượt nạp July','Lượt lặp'],['Employment','2.224.444','0'],['Accessions','7.760','0'],['Separations','22.640','0'],['Tổng','2.254.844','0']],
 [EV+'g5/g5_manifest.json',EV+'g5/opm_receipts/opm-20261212T174259-c96e1aea.json',EV+'g5/opm_receipts/opm-20261212T175110-93bbeb7f.json'],
 'P1 là phần mở rộng cập nhật kỳ từ OPM. Em mở hai biên nhận để phân biệt lần nạp đầu và lần chạy lại. Lần đầu đủ ba họ July: 2.224.444 dòng Employment, 7.760 Accessions và 22.640 Separations, tổng 2.254.844. Sau khi commit, dữ liệu lịch sử vẫn giữ nguyên. Khi gọi lại cùng giới hạn July, hệ thống trả NO_NEW_MONTH và không nạp thêm dòng. Tổng 2.254.844 là số bản ghi của ba họ, còn headcount July trên D1 là 2.224.444. D2 đọc hai tổng sự kiện, D4 đọc report month và effective month. Trong buổi diễn tập cần dùng cùng dump và model rồi Refresh, chọn T07 để quan sát kết quả này trên Power BI. Lượt Refresh của máy demo cần TV4 lưu bằng chứng riêng.',seconds=105)
add(67,'Lỗi ở file thứ hai phải rollback cả kỳ','Mười ca fixture P1 được tách khỏi dữ liệu demo','table',
 [['Nhóm ca','Điều kiện được thử','Kết quả TV3'],['Nguồn chưa đủ','Thiếu một họ, version cần review','Từ chối công bố'],['Dữ liệu sai','Count, tháng, schema hoặc SHA sai','Từ chối trước commit'],['Lỗi trong apply','File thứ hai phát sinh lỗi','Rollback toàn bộ kỳ'],['Kỳ hợp lệ','Đủ ba họ và timing Mart','Xuất bản đúng'],['Chạy lại','Cùng kỳ đã nạp','8 bảng aggregate không đổi']],
 [EV+'p1_regression.json','tests/tv3_week5_checks.py'],
 'Ca P1_SECOND_FAMILY_FAILURE_ROLLS_BACK_WHOLE_RELEASE gây lỗi thật ở lượt xử lý fixture, rồi so trạng thái trước và sau. Đây là kiểm transaction bằng dữ liệu nhỏ cô lập; July thật có receipt riêng. Không dùng fixture để thay số đo dữ liệu thật.')
add(68,'Restore kho và Refresh trên máy demo','Bản PostgreSQL N17 dùng workforce_g5_extensions','restore',
 dict(steps=[['1','Tạo DB mới','Đúng host, port và quyền local'],['2','Tạo schema','dw và mart cho dump G5 chọn bảng'],['3','pg_restore','Kiểm SHA, --exit-on-error'],['4','Power BI Refresh','Server 127.0.0.1:55413 theo model']],
      rows=[['Bước kiểm','Trạng thái'],['TV3 restore dump G5 ngày 16/12','PASS, 8 bảng nghiệp vụ khớp'],['Máy demo / Refresh Windows','Chờ TV1/TV4 xác nhận'],['Người nhận tự dựng đầy đủ','Chờ TV4/TV5']]),
 [TECH,'handoff/G5_REPORT/README.md','docs/TV3_g5_demo_runbook.md'],
 'Dump G5 hiện hành không chứa CREATE SCHEMA nên phải tạo dw và mart trước restore. Dump TV3 khác có schema sẵn, đọc đúng runbook của gói. Port 55413 là cấu hình model hiện hành, không phải port local 5432 của lượt TV3. Người nhận cần đổi server/database nếu máy được chọn dùng cấu hình khác.',issue='[Máy demo và lượt Refresh Power BI chưa được nhóm xác nhận.]')
add(69,'Từ biên nhận July đến T07 trên báo cáo','Dùng cùng dữ liệu khi chuyển D1, D2 và D4','flow',
 [['P1 receipt','APPLIED July\n2.254.844 dòng'],['PostgreSQL','5 Mart\nĐúng dump SHA'],['Refresh N17','Nạp lại model\nTV4 lưu log'],['Chọn T07','D1: 2.224.444\nD2: 7.760 / 22.640'],['Mở D4','132 lượt\nEffective 07/2023']],
 [TECH,'handoff/G5_REPORT/README.md','sql/tests/12_g5_action_timing.sql','bi/powerbi/g5/postgresql/Nhom13_G5_Ban_Chinh_N17.pbip'],
 'Chuyển phần demo cho TV4. Đường đi là nạp nguồn, xuất bản kho, Refresh model rồi mới thao tác bộ lọc. Chưa xác minh nguyên nhân 132 lượt khác kỳ. Khi tổng duyệt, lưu cùng commit/report/dump để TV5 so expected và actual.',issue='[Cần TV4 lưu kết quả Refresh và thao tác T07 trên máy demo.]')

# Resolve actual live receipt filenames rather than relying on a run's clock.
receipts=sorted((ROOT/EV/'g5/opm_receipts').glob('*.json'))
applied=next(p for p in receipts if json.loads(p.read_text()).get('status')=='APPLIED')
repeat=next(p for p in receipts if json.loads(p.read_text()).get('status')=='NO_NEW_MONTH')
items[21]['sources']=[EV+'g5/g5_manifest.json',str(applied.relative_to(ROOT)),str(repeat.relative_to(ROOT))]

# TV1 review of PR #76, 17/12/2026. Keep the measured inputs and acceptance gates intact.
by_id={s['id']:s for s in items}
def revise(id,**changes):by_id[id].update(changes)
revise(45,kind='architecture',subtitle='K01 của AF tháng 04/2025, từ Employment đến D1',
    claim=['Phạm vi khóa truy vết','Staging, ODS và Fact giữ (file_id, source_row_ordinal). Mart tổng hợp theo tháng và cơ quan.'],
    cue='Em dùng K01 của AF tháng 04 để theo một đường dữ liệu. Employment đi qua Staging giữ raw text và ODS chuyển kiểu. Fact Employment giữ snapshot và khóa dòng. Mart Workforce tổng hợp theo tháng và cơ quan, rồi D1 đọc headcount 170.447. Cặp file_id và source_row_ordinal chỉ giữ từ Staging qua ODS đến Fact. Khi tới Mart, khóa là grain tổng hợp. Bộ G5 có 12 file ban đầu và ba file bổ sung tháng 07/2025.')
by_id[46]['body'][1][2]='Đọc schema và metadata Parquet\nKiểm số dòng trước nạp'
by_id[46]['body'][2][1]='Python điều phối nạp'
by_id[46]['body'][3][1]='PostgreSQL lưu kho'
by_id[47]['body'][-1][2]='Chờ TV4 Refresh trên Windows'
revise(48,title='Một dòng Employment từ nguồn đến Fact',
    body=[['Tệp nguồn','Employment 04/2025','File 4, dòng 26'],['Staging',"count = '1'",'file 4, dòng 26'],['ODS','count_value = 1','agency_code = AF'],['Fact','snapshot = 202504','agency_key = 147']])
revise(49,title='Manifest định danh tệp nguồn',sources=by_id[49]['sources']+[EV+'baseline/reports/run_manifest.json'])
revise(50,subtitle='Đơn vị K01 là người tại một kỳ, K06/K07 là lượt theo tháng báo cáo',
    body=[['Fact','Grain dòng nguồn','Đơn vị và vai trò tháng'],['Employment','Một dòng snapshot','Người tại tháng snapshot'],['Accessions','Một dòng tiếp nhận','Lượt theo tháng báo cáo'],['Separations','Một dòng rời đi','Lượt theo tháng báo cáo']],
    claim=['Tháng hiệu lực phục vụ D4','Hai Fact sự kiện giữ effective_month_key riêng để phân tích cùng report_month_key'])
revise(51,subtitle='Ba Dimension nối 1:N tới các Fact bằng cột FK thực tế')
by_id[52]['body'][1][2]='PK ghép ở Fact, FK ghép về ODS Employment'
by_id[52]['cue']+=' FK ghép tham chiếu ods.ods_employment_record(file_id, source_row_ordinal). Mẫu dòng thật nằm ở slide 48.'
revise(53,subtitle='Báo cáo 07/2025, hiệu lực 07/2023, một dòng minh họa',
    claim=['Cờ của một dòng minh họa','TIME_DIFFERS_FROM_REPORT. Tổng 132 lượt với cùng hai mốc tháng nằm ở slide 69.'])
by_id[53]['body'][-1]=['count_value','1','Giữ nguyên dòng sự kiện']
by_id[54]['body']['rows'][2][0]='Tổng các agency của query'
by_id[55]['body'][1]=['Workforce','Tháng × agency','K01–K04, D1/D3 (K01: người)']
by_id[55]['body'][4][2]='K10, theo điều kiện bên dưới'
revise(55,claim=['Điều kiện công bố K10','lookup_status = VERIFIED, reference_coverage = COMPLETE và eligible_rows > 0'],
    cue=by_id[55]['cue']+' Hàng Workforce được tô màu để nối K01 tới D1. K10 chỉ công bố với reference VERIFIED/COMPLETE và mẫu số hợp lệ lớn hơn không. Số benchmark SQL của máy TV3 nằm riêng ở slide 57.')
revise(56,title='Kho đầy đủ và gói dữ liệu dành cho BI',
    body=[['Kho dựng từ Parquet','7 schema\nStaging và ODS đầy đủ\n3 Fact, 3 Dimension, 5 Mart\nDùng để truy vết và chạy lại'],['Gói N17 và TV3 cho BI','3 Dimension + 5 Mart\n8 bảng dành cho BI\nKhóa nhất quán trong từng gói\nN17 và TV3 khác SHA, khớp nghiệp vụ']])
revise(57,kind='benchmark',subtitle='SQL trên máy TV3 ngày 13/12/2026, median 3 lượt sau warm-up',
    body=dict(fact_mart=[['K01 theo Agency, 04/2025','Fact, ms','Mart, ms'],['Cùng kết quả truy vấn','254,220','0,050']],
              indexes=[['Thử index','Trước, ms','Sau, ms','Nhận xét'],['Separations','6,309','1,085','Cải thiện trong lượt đo'],['Employment','218,453','215,270','Chênh nhẹ, có thể nhiễu']]),
    claim=None)
revise(58,kind='trace',body=[['K01 trên D1','AF, tháng 04/2025','170.447 người'],['Mart Workforce','month_key = 202504',"agency_code = 'AF'"],['Fact Employment','snapshot_month_key = 202504',"agency_code = 'AF'"],['ODS và tệp','file 4, dòng 26','Một dòng trong tập đã lọc']])
by_id[59]['sources'].append('etl/opm_update.py')
revise(59,cue='Baseline đi từ J00 kiểm nguồn, qua J01 Staging và J02 ODS, rồi dựng Dimension, Fact và Mart. J03–J05 được audit thành một lượt dựng mô hình. Khi lượt dựng baseline hoàn tất, J06 đối soát số dòng và KPI. P1 có ranh giới giao dịch riêng: nạp đủ ba họ, dựng Fact/Mart và so tổng Fact–Mart trước commit. Lỗi ở bất kỳ bước nào của kỳ sẽ rollback cả giao dịch. Hai mạch này dùng chung mô hình nhưng khác thời điểm kiểm và commit, như đường đi trên hình.')
by_id[60]['body'][4][1]='count = 1 đối với đầu vào P1'
by_id[60]['body'][5]=['Khi apply','Ba họ và so Fact–Mart trước commit','Lỗi thì rollback cả kỳ']
by_id[61]['body'][-1]=['Trạng thái lương','REDACTED','PAY_REDACTED trong dq_flags']
by_id[62]['body'][1][2]='Quy tắc lookup, kiểm FK'
for row,state in zip(by_id[62]['body'][2:],('REDACTED','NULL','VALUE')):
    row[1]=f"pay_state='{state}'"
    row[2]=row[2].replace('Employment T04','Employment, số đo 04/2025')
revise(63,kind='reconcile',subtitle='Tháng 04/2025, các cột Nguồn–Fact đếm dòng',
    claim=['Số nhóm Mart trong cùng tháng','Workforce 120, Flows 94, Category flows 410. Tổng KPI đối soát riêng theo kỳ.'],
    cue='Trước hết, em theo dòng Employment AF tháng 04, file 4 dòng 26. Staging giữ count là chuỗi một, ODS chuyển sang số nguyên một, Fact gắn snapshot_month_key 202504. Bảng bên dưới đếm dòng: Employment 2.271.969, Accessions 7.153 và Separations 24.088, mỗi tầng khớp nguồn. Mart đổi grain nên số 120, 94 và 410 là số nhóm tổng hợp. Tổng headcount tháng 04 vẫn là 2.271.969. Như vậy em kiểm cả phép biến đổi trường và số lượng theo đúng phạm vi.')
revise(64,title='Hai ca chạy lại giữ đúng phạm vi kiểm',subtitle='Cùng count và hash của cột đã chọn trên 18 đối tượng',
    body=[['Phạm vi kiểm','Cột đưa vào hash','Hai ca đều khớp'],['Metadata nguồn','Định danh, version và SHA','Không đổi'],['Staging / ODS','file_id, source_row_ordinal','Không đổi'],['Dimension / Fact','Toàn bộ cột nghiệp vụ','Không đổi'],['Năm Mart','Toàn bộ cột theo grain','Không đổi']],
    claim=['Hai ca vận hành riêng','Rerun tháng 05/2025 và P1 lặp sau 07/2025. Hash raw kiểm riêng, bỏ timestamp audit.'])
revise(65,subtitle='Chạy kế hoạch trước, thêm --apply khi sẵn sàng nạp 07/2025',
    body=[['Kế hoạch','--through 202507\nChỉ xem kỳ đủ điều kiện'],['Kiểm nguồn','Đủ 3 họ\nSchema, count, SHA'],['Áp dụng','Thêm --apply\nNạp cả kỳ'],['Công bố','Fact và Mart\nGhi biên nhận'],['Chạy lại','Cùng giới hạn kỳ\nThêm 0 dòng']])
revise(66,title='Tháng 07 thêm 2.254.844 bản ghi',kind='receipts',subtitle='Biên nhận nạp đầu và chạy lại từ lượt TV3 đã lưu',
    body=[['Họ dữ liệu','Nạp 07/2025','Lượt lặp'],['Employment','2.224.444','0'],['Accessions','7.760','0'],['Separations','22.640','0'],['Tổng bản ghi','2.254.844','0']],
    cue='Em mở hai liên kết biên nhận ngay dưới bảng. APPLIED xác nhận nạp kỳ 07/2025 với đủ ba họ, tổng 2.254.844 bản ghi. NO_NEW_MONTH xác nhận lượt lặp cùng giới hạn kỳ và thêm không dòng. Hai thời điểm đều hiển thị theo giờ Việt Nam UTC+7. Riêng D1 có headcount 2.224.444 người ở kỳ 07, D2 có 7.760 lượt tiếp nhận và 22.640 lượt rời đi. Đây là kết quả TV3 đã lưu, chưa phải lượt nạp hoặc Refresh trên máy trình chiếu. Nếu máy demo đã có tháng 07, dùng biên nhận nạp đầu này và chỉ chạy lượt lặp sau khi xác nhận đúng môi trường. Sau đó chuyển TV4 Refresh và kiểm T07, D4 theo cùng dump/model.')
by_id[66]['receipts']=[dict(path=str(p.relative_to(ROOT)),status=json.loads(p.read_text())['status'],
    started_at=json.loads(p.read_text())['started_at'],finished_at=json.loads(p.read_text())['finished_at']) for p in (applied,repeat)]
revise(67,claim=['Bằng chứng rollback bằng fixture','P1_SECOND_FAMILY_FAILURE_ROLLS_BACK_WHOLE_RELEASE: PASS, dữ liệu trước/sau khớp.'])
by_id[67]['cue']+=' Fixture chạy lại so 8 bảng dành cho BI. Ca vận hành ở slide 64 kiểm 18 đối tượng, có thêm metadata và lineage.'
revise(68,subtitle='TV3 đã restore N17 ngày 16/12, Refresh Windows đang chờ',
    body=dict(steps=[['1','DB mới','Đúng host, port và quyền'],['2','Tạo schema','dw và mart'],['3','pg_restore','Kiểm SHA\n--exit-on-error'],['4','Refresh','Chờ TV4 trên Windows']],
        rows=[['Phạm vi đã kiểm / cần kiểm','Kết quả'],['TV3, DB tạm ngày 16/12','8 bảng khớp nghiệp vụ theo khóa tự nhiên'],['Model N17 hiện có','127.0.0.1:55413, workforce_g5_extensions'],['Máy demo, Refresh và người nhận','Chờ TV1/TV4/TV5 xác nhận']]))
revise(69,title='Từ biên nhận tháng 07 đến báo cáo',kind='bi_route',subtitle='KPI kỳ vọng từ SQL, chờ TV4 xác nhận sau Refresh Windows',
    body=[['P1 đã lưu','APPLIED 07/2025\n2.254.844 bản ghi'],['PostgreSQL','TV3 restore N17\n8 bảng khớp nghiệp vụ'],['Refresh N17','Chờ TV4 trên Windows\nChưa có ảnh actual'],['D1 và D2','D1: 2.224.444 người\nD2: 7.760 lượt vào\n22.640 lượt ra']],
    claim=['D4, phạm vi SQL đã đối soát','Báo cáo 07/2025, hiệu lực 07/2023: 132 lượt. Nguồn: SQL timing và hồ sơ G5.'])
for s in items:
    s['cue']=s['cue'].replace('July 2023','07/2023').replace('July','07/2025').replace('May','05/2025')
    s['review_addressed']='Linhlss, PR76 comment 7800348527, 17/12/2026'
assert [x['id'] for x in items]==list(range(45,70))
assert sum(x['seconds'] for x in items)==480
assert [x['id'] for x in items if x['primary']]==[45,48,50,55,59,63,66]
out=ROOT/'handoff/TV3_G5_SLIDES';out.mkdir(parents=True,exist_ok=True)
(out/'slide_content.json').write_text(json.dumps(dict(title='TV3 C06–C07 và P1',version='20261217',
    main_commit=E['code_commit'],technical_evidence=TECH,total=25,range=[45,69],speech_seconds=480,slides=items),ensure_ascii=False,indent=2)+'\n')
print('PASS 25 authored slide records, 45–69; seven primary slides, 480 seconds')
