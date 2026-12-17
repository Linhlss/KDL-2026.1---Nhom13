"""Build the speaking script and honest, unfilled acceptance forms from the deck source."""
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'handoff/TV3_G5_SLIDES'
data = json.loads((OUT / 'slide_content.json').read_text())
slides = data['slides']
outline = {}
for line in (ROOT / 'handoff/G5_SLIDES/Ke_hoach_110_slide.md').read_text().splitlines():
    m = re.match(r'\| (\d+)(?: ★)? \| (.*?) \| (.*?) \|', line)
    if m and 45 <= int(m[1]) <= 69:
        outline[int(m[1])] = (m[2], m[3])
assert sorted(outline) == list(range(45, 70))

def csv_write(name, fields, rows):
    with (OUT / name).open('w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

csv_write('slide_coverage.csv', ['slide_id', 'outline_requirement', 'outline_evidence', 'delivered_title',
    'section', 'primary', 'target_seconds', 'sources', 'status'], [dict(
    slide_id=s['id'], outline_requirement=outline[s['id']][0], outline_evidence=outline[s['id']][1],
    delivered_title=s['title'], section=s['section'], primary=s['primary'], target_seconds=s['seconds'],
    sources=';'.join(s['sources']), status='DRAFT_PENDING_EXTERNAL' if s['issue'] else 'TV3_CONTENT_READY') for s in slides])

mmss = lambda x: f'{x//60:02}:{x%60:02}'
script = ['# TV3 — kịch bản mục tiêu 8 phút', '',
    'Bản sửa theo review TV1 ngày 17/12/2026. Đây là thời lượng phân bổ, chưa phải thời gian diễn tập thực đo. '
    'Trình chiếu bảy trang đánh dấu ★ theo thứ tự dưới đây; 18 trang còn lại dùng tra cứu và trả lời câu hỏi. '
    'Trong PowerPoint có thể tạo Custom Slide Show gồm các trang nội bộ 1, 4, 6, 11, 15, 19, 22. '
    'Giữ nguyên toàn bộ 25 trang khi ghép vào bài chung, vị trí 45–69.', '',
    '| Mốc | Slide | Thời lượng mục tiêu |', '|---|---|---|']
elapsed = 0
for s in slides:
    if s['primary']:
        script.append(f"| {mmss(elapsed)}–{mmss(elapsed+s['seconds'])} | {s['id']} — {s['title']} | {s['seconds']} giây |")
        elapsed += s['seconds']
assert elapsed == 480
elapsed = 0
for s in slides:
    if s['primary']:
        script += ['', f"## {mmss(elapsed)}–{mmss(elapsed+s['seconds'])} · Slide {s['id']}", '', s['cue'], '',
            'Bằng chứng: ' + ' · '.join(f'[{Path(x).name}](../../{x})' for x in s['sources'])]
        elapsed += s['seconds']
script += ['', '## Tập và bàn giao phần demo', '',
    'Tập hai lượt thật, ghi thời gian từng đoạn vào rehearsal_actuals.csv. Lượt đầu kiểm luồng giải thích; '
    'lượt hai dùng đúng máy, file slide và model dự kiến báo cáo. Nếu vượt 8 phút, rút lời dẫn ở các đoạn, '
    'giữ số liệu, grain và giới hạn bằng chứng. Phần thao tác Power BI phối hợp TV4, nằm ngoài 480 giây '
    'của lời trình bày TV3 này. Nếu TV1 gộp thao tác vào cùng 8 phút, dùng phương án '
    '7 phút 15 giây nói và 45 giây mở biên nhận/chuyển phần, rồi đo lại khi tập. '
    'Chưa có máy được chọn nên chưa ghi nhận tổng duyệt.', '',
    'Sau slide 66: chuyển TV4 theo route trang 69; chỉ gọi là demo đã kiểm khi có Refresh và actual T07 '
    'cùng phiên bản dump/model. Ghi nhận vào recipient_acceptance.csv, không tự điền PASS thay người nhận.']
(OUT / 'speaker_script_8min.md').write_text('\n'.join(script)+'\n')

gates = [
    ('DEMO_MACHINE', 'TV1/nhóm', 'Chốt máy, OS, CPU/RAM, PostgreSQL, Desktop và cổng kết nối'),
    ('RECIPIENT_FULL_REPLAY', 'TV4/TV5/người nhận', 'Tự dựng 12 baseline + July, giữ log, rerun không đổi và người chạy thật'),
    ('RECIPIENT_RESTORE', 'Người nhận', 'Đúng dump SHA; DB mới; 8 bảng và KPI 5 kỳ; ghi cấu hình'),
    ('POWERBI_REFRESH', 'TV4', 'Refresh PostgreSQL N17 thật trên Windows, lưu log và ảnh đủ bộ lọc'),
    ('FRESH_SQL_DAX', 'TV4/TV5', 'Thu raw DAX và so cùng version; kiểm 0/BLANK, AF T04, T07 và D4'),
    ('INDEPENDENT_QA', 'TV5', 'Tự chạy ít nhất 10 ca, ghi expected/actual và bằng chứng độc lập'),
    ('INDEPENDENT_BENCHMARK', 'TV5', 'Warm-up + >=3 lượt; query bằng nhau; máy, cache, EXPLAIN và median'),
    ('COMMON_SLIDES', 'TV3/TV1', 'Ghép 25 trang vào 45–69, kiểm font và liên kết; lưu link file chung'),
    ('REHEARSAL_1', 'TV3', 'Tập thật lần 1 và ghi thời gian, vấn đề, cách sửa'),
    ('REHEARSAL_2', 'TV3/nhóm', 'Tập thật lần 2 trên cấu hình cuối, ghi thời gian và chuyển phần TV4'),
    ('FINAL_FREEZE', 'TV1', 'Xác nhận version cuối sau nghiệm thu; ghi commit, slide URL, report và dump SHA'),
]
csv_write('recipient_acceptance.csv', ['gate', 'owner', 'expected', 'status', 'actual', 'operator',
    'executed_at', 'machine', 'code_commit', 'report_version', 'dump_sha256', 'evidence_url'],
    [dict(gate=k, owner=o, expected=e, status='PENDING', actual='', operator='', executed_at='', machine='',
        code_commit='', report_version='', dump_sha256='', evidence_url='') for k, o, e in gates])
csv_write('rehearsal_actuals.csv', ['run', 'slide_id', 'target_seconds', 'actual_seconds', 'operator',
    'executed_at', 'machine', 'deck_version', 'issue_and_fix', 'status'], [dict(run=run, slide_id=s['id'],
    target_seconds=s['seconds'], actual_seconds='', operator='', executed_at='', machine='', deck_version='',
    issue_and_fix='', status='NOT_RUN') for run in (1, 2) for s in slides if s['primary']])
print('PASS 25 coverage rows, seven-slide script at 480 seconds, pending acceptance and two rehearsal forms')
