(() => {
  'use strict';
  const data = window.PROGRESS_DATA;
  if (!data) return;
  const $ = (s) => document.querySelector(s);
  const $$ = (s) => [...document.querySelectorAll(s)];
  const esc = (s) => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const normalize = (s) => String(s).normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D').toLowerCase();
  const percent = (n) => `${new Intl.NumberFormat('vi-VN', {maximumFractionDigits: 1}).format(n)}%`;
  const docIcon = '<svg viewBox="0 0 24 24"><path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9ZM14 3v6h6M8 13h8M8 17h5"/></svg>';
  let selectedWeek = 0, metric = 'accepted', currentTask = null;
  const dialog = $('#detail-dialog');

  function renderWeeks() {
    const themes = ['Nền tảng kiểm thử', 'Kiểm MVP & mô hình', 'Kiểm full & chạy lại'];
    $('#week-cards').innerHTML = data.weeks.map((w, i) => {
      const value = metric === 'verified' ? w.verifiedPercent : metric === 'accepted' ? w.acceptedPercent : w.selfPercent;
      const count = metric === 'verified' ? `${w.verified}/${w.active} việc hiện làm đã kiểm chứng` : metric === 'accepted' ? `${w.done}/${w.total} đã nghiệm thu` : 'Trung bình tự báo';
      const completed = metric === 'verified' ? w.verified : metric === 'accepted' ? w.done : w.submitted;
      const extra = metric === 'verified' && w.deferred ? `<div class="week-original">Kế hoạch gốc: ${w.verified}/${w.total} = ${percent(w.verifiedOriginalPercent)}</div>` : '';
      return `<button class="week-card ${selectedWeek === w.week ? 'filtered' : ''}" data-card-week="${w.week}" aria-pressed="${selectedWeek === w.week}" aria-label="Tuần ${w.week}, ${percent(value)}, ${count}, ${w.deferred} hoãn"><div class="week-card-top"><h3>Tuần ${w.week}</h3><span class="week-day">Ngày ${i * 7 + 1}–${(i + 1) * 7}</span></div><span class="week-title">${themes[i]}</span><div class="week-value"><strong>${new Intl.NumberFormat('vi-VN', {maximumFractionDigits: 1}).format(value)}</strong><span>%</span><small>${count}</small></div><div class="segments" role="img" aria-label="${completed} đã ${metric === 'accepted' ? 'nghiệm thu' : metric === 'verified' ? 'kiểm chứng' : 'bàn giao'}, ${w.deferred} hoãn, ${w.total - completed - w.deferred} còn lại">${Array.from({length:w.total},(_,j) => `<i class="${j < completed ? 'done' : j >= w.total-w.deferred ? 'deferred' : ''}"></i>`).join('')}</div>${extra}<div class="week-card-bottom"><span>${w.week === 1 ? `${metric === 'verified' ? w.verified+' đã kiểm chứng' : metric === 'accepted' ? w.done+' đã nghiệm thu' : w.submitted+' đã bàn giao'} · ${w.deferred} hoãn` : `L5-0${i * 3 + 1} — L5-0${i * 3 + 3}`}</span><b>Xem chi tiết</b></div></button>`;
    }).join('');
    $('#metric-caption').textContent = metric === 'verified' ? 'Codex đã tái kiểm: tuần 1 đạt 2/2 việc hiện làm; 1 việc công bố hoãn. Trên kế hoạch gốc là 2/3 = 66,7%. Nghiệm thu chính thức: TV1 đã xác nhận L5-01/L5-02.' : metric === 'accepted' ? 'TV1 đã xác nhận L5-01/L5-02 ngày 29/11/2026: tuần 1 có 2/3 task gốc được nghiệm thu, 1 task công bố hoãn. Hai việc hiện làm đã được nghiệm thu đủ.' : 'Tự báo giữ mẫu số 3 task gốc: tuần 1 = (100 + 100 + 0) / 3 = 66,7%. Review kỹ thuật đã xác nhận hai task hiện làm; public hoãn, chưa PASS.';
  }
  function renderTasks() {
    const query = normalize($('#search').value.trim());
    const tasks = data.tasks.filter(t => (!selectedWeek || t.week === selectedWeek) && (!query || normalize(`${t.id} ${t.title} ${t.description} ${t.finding}`).includes(query)));
    $('#task-count').textContent = `${tasks.length} / 9 nhiệm vụ`;
    $('#task-rows').innerHTML = tasks.map(t => `<tr><td><button class="task-title" data-task="${t.id}">${esc(t.title)}<small>${t.id} · ${esc(t.criterion)}</small></button></td><td>Tuần ${t.week}</td><td><span class="pill ${t.effectiveStatus === "DEFERRED" ? "deferred-pill" : t.status === "DONE" ? "done-pill" : t.status === "REVIEW" ? "review-pill" : "todo-pill"}">${esc(t.effectiveStatus === "DEFERRED" ? "HOÃN" : t.status)}</span></td><td><div class="task-progress"><span class="tiny-track"><i style="width:${Math.max(0,Math.min(100,t.selfProgress))}%"></i></span>${percent(t.selfProgress)}</div></td><td class="accepted-value">${t.acceptedComputed ? 'PASS · '+esc(t.confirmer) : t.effectiveStatus === 'DEFERRED' ? 'Hoãn' : 'Chưa nghiệm thu'}</td><td class="finding-cell"><span>${esc(t.readiness)}</span><br>${t.acceptedComputed ? 'TV1 xác nhận 29/11/2026' : t.status === "DOING" ? "Đã kiểm một phần; chưa nghiệm thu" : t.handoffComplete ? "Đã có hồ sơ QA tuần 1" : t.effectiveStatus === "DEFERRED" ? "Không chặn tuần 1" : "Chưa có kết quả QA TV5"}</td><td><button class="chevron-button" data-task="${t.id}" aria-label="Xem chi tiết ${t.id}">⋯</button></td></tr>`).join('');
    $('#empty-state').hidden = tasks.length !== 0;
    $$('[data-week]').forEach(b => {const selected = Number(b.dataset.week) === selectedWeek;b.classList.toggle('selected', selected);b.setAttribute('aria-pressed', String(selected));});
  }
  function setWeek(week, scroll = false) { selectedWeek = week; renderWeeks(); renderTasks(); if(scroll) $('#tasks').scrollIntoView({behavior:'smooth',block:'start'}); }
  function openDialog(kicker, html) {
    $('#dialog-kicker').textContent = kicker;
    $('#dialog-content').innerHTML = html;
    if (!dialog.open) {dialog.showModal();document.body.style.overflow = 'hidden';}
    dialog.scrollTop = 0;
  }
  function sourceButton(path) {
    const s = data.sources.find(s => s.path === path);
    return s ? `<button data-source="${s.id}">${esc(path)}</button>` : `<code>${esc(path)}</code>`;
  }
  function taskDialog(id) {
    const t = data.tasks.find(t => t.id === id);
    if (!t) return;
    currentTask = id;
    const conditions = ['Trạng thái DONE', 'Kết quả review PASS', 'Có người xác nhận (R)', 'Có link sản phẩm (O)', 'Có link minh chứng (P)'];
    openDialog(`${t.id} · TUẦN ${t.week} · DÒNG ${t.row}`, `<h2 id="dialog-title">${esc(t.title)}</h2><div class="dialog-meta"><span class="pill ${t.effectiveStatus === "DEFERRED" ? "deferred-pill" : t.status === "DONE" ? "done-pill" : t.status === "REVIEW" ? "review-pill" : "todo-pill"}">${esc(t.effectiveStatus === "DEFERRED" ? "HOÃN THEO NGƯỜI DÙNG" : t.status)}</span><span class="pill">Tự báo ${percent(t.selfProgress)}</span><span class="pill">${esc(t.reviewResult)}</span><span class="pill">Hạn kế hoạch: ${esc(t.due)}</span></div><div class="dialog-finding">${esc(t.finding)}</div><h3>Yêu cầu trong bảng tiến độ</h3><p>${esc(t.description)}</p><h3>Điều kiện nghiệm thu · ${t.acceptanceChecks.filter(Boolean).length}/5</h3><ul class="acceptance-checks">${conditions.map((c, i) => `<li><span aria-hidden="true" class="check-box ${t.acceptanceChecks[i] ? 'yes' : ''}"></span>${esc(c)} — ${t.acceptanceChecks[i] ? 'có' : 'chưa có'}</li>`).join('')}</ul><h3>${t.handoffComplete ? "Sản phẩm đã bàn giao" : t.effectiveStatus === "DEFERRED" ? "Hồ sơ hoãn và checklist cuối dự án" : "Đầu ra cần bổ sung"}</h3><p>Yêu cầu gốc: ${esc(t.deliverable)}</p><ul class="file-list">${t.expectedFileAudit.map(f => `<li><code>${esc(f.path)}</code><span>${f.exists ? t.acceptedComputed ? 'Đã nghiệm thu · TV1' : t.handoffComplete ? 'Đã bàn giao · chờ review' : t.effectiveStatus === 'DEFERRED' ? 'Đã ghi nhận hoãn' : 'Có file · chưa có xác nhận QA TV5' : 'Chưa tìm thấy trong thư mục'}</span></li>`).join('')}</ul>${t.id === 'L5-07' ? '<p class="modal-note">reports/07_reconciliation.csv hiện có là đối soát G2 do TV3 xuất. Có file cùng tên chưa xác nhận TV5 đã kiểm full baseline G3.</p>' : ''}<h3>Đầu vào hiện có</h3><ul class="file-list">${t.inputFiles.map(p => `<li>${sourceButton(p)}<span>Đã có trong hồ sơ</span></li>`).join('')}</ul><h3>Bước tiếp theo</h3><p>${esc(t.nextAction)}</p><p class="modal-note">Reviewer theo tracker: ${esc(t.reviewerExpected)}. ${t.note ? `Ghi chú nguồn: ${esc(t.note)}` : 'Tuần 3 giữ mốc ngày tương đối do chưa có ngày khởi động.'}</p><h3>Các ô nguồn đã kiểm</h3>${rawTaskTable(t)}<p class="modal-note">${esc(data.source)} · 92_nhiem_vu!${esc(t.range)}. L5-01/L5-02 đã được TV1 xác nhận. Các kiểm thử pipeline tuần sau giữ phạm vi riêng.</p>`);
  }
  function rawTaskTable(t) {
    const fields = [['M','Trạng thái'],['N','Tiến độ tự báo (%)'],['O','Link sản phẩm/commit'],['P','Link minh chứng/test'],['Q','Kết quả review'],['R','Người xác nhận'],['S','Đạt nghiệm thu']];
    return `<table class="raw-table"><thead><tr><th>Ô</th><th>Nội dung</th><th>Giá trị nguồn</th></tr></thead><tbody>${fields.map(([c,label]) => `<tr><td><code>${c}${t.row}</code></td><td>${label}</td><td>${t.rawCells[`${c}${t.row}`]?.value === null || t.rawCells[`${c}${t.row}`]?.value === undefined ? '<em>Trống</em>' : esc(t.rawCells[`${c}${t.row}`].value)}</td></tr>`).join('')}</tbody></table>`;
  }
  function sourceDialog(id) {
    const s = data.sources.find(s => s.id === id);
    if (!s) return;
    const back = currentTask ? `<button class="back-button" data-task="${currentTask}">Quay lại ${currentTask}</button>` : '';
    openDialog('MINH CHỨNG ĐỐI CHIẾU', `${back}<h2 id="dialog-title">${esc(s.title)}</h2><div class="source-location">${esc(s.path)}</div><p>${esc(s.meaning)}</p><h3>Nội dung hồ sơ</h3><pre class="source-pre">${esc(s.text)}</pre><p class="modal-note">SHA-256: ${esc(s.sha256)}</p>`);
  }
  function trackerDialog() {
    currentTask = null;
    openDialog('BẢNG TIẾN ĐỘ · DỮ LIỆU GỐC', `<h2 id="dialog-title">9 nhiệm vụ TV5 trong tracker</h2><p>${esc(data.source)}<br>Sheet 92_nhiem_vu · ${data.sourceRange}</p><div class="table-wrap"><table class="raw-table"><thead><tr><th>ID / dòng</th><th>M · Trạng thái</th><th>N · Tự báo</th><th>Q · Review</th><th>S · Nghiệm thu</th></tr></thead><tbody>${data.tasks.map(t => `<tr><td><button class="text-button" data-task="${t.id}">${t.id} / ${t.row}</button></td><td>${esc(t.status)}</td><td>${t.selfProgress}</td><td>${esc(t.reviewResult)}</td><td>${t.accepted}</td></tr>`).join('')}</tbody></table></div><h3>Quy tắc của workbook</h3><p>DONE + PASS + người xác nhận + link sản phẩm + link minh chứng. L5-01/L5-02 đủ link sản phẩm, bằng chứng, DONE/PASS và người xác nhận TV1. L5-03 giữ TODO trong template, có ghi chú hoãn theo người dùng.</p><h3>Kết quả tính lại</h3><p>Tuần 1: 2/3 = 66,7% và 1 task hoãn<br>Tuần 2: 0/3 = 0%<br>Tuần 3: 0/3 = 0%<br>Tổng 3 tuần: 2/9 = 22,2%</p><p class="modal-note">Đã đối chiếu điều kiện nghiệm thu với cột S. Chỉ cập nhật hồ sơ tuần 1 và ghi chú hoãn; ghi DONE/PASS cho đúng hai task đã được TV1 xác nhận qua tin nhắn trực tiếp.</p><p class="modal-note">SHA-256 workbook: ${esc(data.sourceSha256)}</p>`);
  }
  function downloadCsv() {
    const rows = [[`TV5 · Tiến độ tuần 1–3 · Bản chụp ${data.asOf}`],['Tuần 1: 2/2 việc hiện làm đã kiểm chứng kỹ thuật; kế hoạch gốc 2/3 = 66,7%; L5-03 hoãn. TV1 đã xác nhận nghiệm thu hai task.'],['ID','Tuần','Nhiệm vụ','Trạng thái tracker','Tự báo (%)','Đã kiểm chứng kỹ thuật','Nghiệm thu tracker (%)','Kết quả review tracker','Người xác nhận tracker','Căn cứ','Còn thiếu / bước tiếp','Ô nguồn'],...data.tasks.map(t => [t.id,t.week,t.title,t.effectiveStatus,t.selfProgress,t.technicalVerified ? 'PASS_TECHNICAL_REVIEW' : t.effectiveStatus === 'DEFERRED' ? 'DEFERRED_NOT_TESTED' : 'NOT_REVIEWED',t.acceptedComputed*100,t.reviewResult,t.confirmer ?? '',t.finding,t.nextAction,`92_nhiem_vu!${t.range}`]),[],['Review kỹ thuật',data.technicalReview.reviewer,data.technicalReview.report],['Đóng góp hỗ trợ riêng','L1-03 của TV1','TV5 Minh Châu review PASS; không cộng vào 9 task chính'],['Nguồn',data.source],['SHA-256',data.sourceSha256],['Quyết định công bố',data.publicationDecision],['Quy tắc nghiệm thu tracker','DONE + PASS + người xác nhận + link sản phẩm + link minh chứng']];
    const csv = '\uFEFF' + rows.map(row => row.map(v => `"${String(v).replace(/"/g,'""')}"`).join(',')).join('\r\n');
    const url = URL.createObjectURL(new Blob([csv], {type:'text/csv;charset=utf-8;'}));
    const link = document.createElement('a');link.href=url;link.download=`TV5_tien_do_tuan_1_2_3_${data.asOf}.csv`;document.body.append(link);link.click();link.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);
    $('#toast').textContent = 'Đã tạo báo cáo CSV gồm 9 nhiệm vụ và căn cứ đối chiếu.';$('#toast').hidden=false;setTimeout(()=>$('#toast').hidden=true,4000);
  }

  let upstreamOwner = 'all';
  function renderUpstream() {
    const review = data.upstreamReview;
    if (!review) return;
    const tasks = review.tasks.filter(t => upstreamOwner === 'all' || t.owner === upstreamOwner);
    $('#upstream-pass').textContent = `${review.passed} / ${review.total}`;
    $('#upstream-fail').textContent = review.failed;
    $('#upstream-count').textContent = `${tasks.length} đầu việc · ${tasks.filter(t=>t.result==='PASS').length} đạt QA`;
    $('#upstream-rows').innerHTML = tasks.map(t => `<tr><td><button class="task-title" data-upstream-task="${t.id}">${esc(t.title)}<small>${t.id} · ${t.owner} thực hiện</small></button></td><td><span class="pill ${t.result==='PASS'?'done-pill':'qa-fail-pill'}">${t.result==='PASS'?'ĐẠT QA':'CHƯA ĐẠT'}</span><small class="upstream-formal">${esc(t.formalStatus)}</small></td><td>${esc(t.finding)}</td><td>${esc(t.nextAction)}</td><td><button class="chevron-button" data-upstream-task="${t.id}" aria-label="Xem bằng chứng ${t.id}">⋯</button></td></tr>`).join('');
    $$('[data-upstream-owner]').forEach(b=>{const on=b.dataset.upstreamOwner===upstreamOwner;b.classList.toggle('selected',on);b.setAttribute('aria-pressed',String(on));});
  }
  function upstreamDialog(id) {
    const t = data.upstreamReview?.tasks.find(t=>t.id===id);
    if (!t) return;
    currentTask = null;
    openDialog(`${t.id} · ${t.owner} · KIỂM TUẦN 1`, `<h2 id="dialog-title">${esc(t.title)}</h2><div class="dialog-meta"><span class="pill ${t.result==='PASS'?'done-pill':'qa-fail-pill'}">${t.result==='PASS'?'ĐẠT QA':'CHƯA ĐẠT'}</span><span class="pill">${esc(t.formalStatus)}</span></div><div class="dialog-finding">${esc(t.finding)}</div><h3>Tiêu chuẩn kiểm</h3><p>${esc(t.expected)}</p><h3>Việc tiếp theo và người phụ trách</h3><p>${esc(t.nextAction)}</p><h3>Phạm vi kết luận</h3><p>${esc(t.limits)}</p><h3>Sản phẩm đã kiểm</h3><ul class="file-list">${t.products.map(p=>`<li>${sourceButton(p)}</li>`).join('')}</ul><h3>Bằng chứng</h3><ul class="file-list">${t.evidence.map(p=>`<li>${sourceButton(p)}</li>`).join('')}</ul><p><button class="text-button" data-source="upstream-review">Đọc báo cáo kiểm đầy đủ</button></p><h3>Các ô tracker đã cập nhật</h3>${rawTaskTable(t)}<p class="modal-note">Người thực hiện review: ${esc(data.upstreamReview.reviewer)}. Phân công gốc (J): ${esc(t.reviewerExpected)}. Cột N giữ tự báo của người làm. ${esc(data.upstreamReview.taskAcceptance)} Công bố công khai vẫn hoãn theo người dùng.</p>`);
  }
  function downloadUpstreamCsv() {
    const r=data.upstreamReview;
    if(!r)return;
    const rows=[['Kiểm TV2/TV3 tuần 1','29/11/2026',`${r.passed} đạt / ${r.total} task; ${r.taskAcceptance}`],['Task','Owner','Nội dung','Kết quả review','Kết luận','Việc tiếp theo','Giới hạn','Trạng thái tracker','Tiến độ tự báo giữ nguyên (%)','Ô nguồn'],...r.tasks.map(t=>[t.id,t.owner,t.title,t.result,t.finding,t.nextAction,t.limits,t.status,t.selfProgress,`92_nhiem_vu!M${t.row}:V${t.row}`])];
    const csv='\uFEFF'+rows.map(row=>row.map(v=>`"${String(v??'').replace(/"/g,'""')}"`).join(',')).join('\r\n');
    const url=URL.createObjectURL(new Blob([csv],{type:'text/csv;charset=utf-8;'}));
    const link=document.createElement('a');link.href=url;link.download='TV5_kiem_TV2_TV3_tuan_1_20261129.csv';document.body.append(link);link.click();link.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);
  }

  document.addEventListener('click', e => {
    const b = e.target.closest('button'); if(!b) return;
    if (b.dataset.upstreamTask) {upstreamDialog(b.dataset.upstreamTask);return;}
    if (b.dataset.upstreamOwner) {upstreamOwner=b.dataset.upstreamOwner;renderUpstream();return;}
    if (b.dataset.task) {taskDialog(b.dataset.task);return;}
    if (b.dataset.source) {if(!dialog.open) currentTask=null;sourceDialog(b.dataset.source);return;}
    if (b.dataset.week !== undefined) {setWeek(Number(b.dataset.week));return;}
    if (b.dataset.cardWeek) {const week=Number(b.dataset.cardWeek);setWeek(selectedWeek===week ? 0 : week,true);return;}
    if (b.dataset.metric) {metric=b.dataset.metric;$$('[data-metric]').forEach(el=>{const on=el.dataset.metric===metric;el.classList.toggle('selected',on);el.setAttribute('aria-pressed',String(on));});renderWeeks();}
  });
  $('#close-dialog').addEventListener('click',()=>dialog.close());
  dialog.addEventListener('click',e=>{if(e.target === dialog){const r=dialog.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)dialog.close();}});
  dialog.addEventListener('close',()=>{document.body.style.overflow='';currentTask=null;});
  $('#search').addEventListener('input',renderTasks);
  $('#clear-filters').addEventListener('click',()=>{$('#search').value='';setWeek(0);});
  $('#view-tracker').addEventListener('click',trackerDialog);
  $('#export-button').addEventListener('click',downloadCsv);
  $('#upstream-export').addEventListener('click',downloadUpstreamCsv);
  $$('.nav-item').forEach(a=>a.addEventListener('click',()=>{$$('.nav-item').forEach(el=>el.classList.toggle('active',el===a));}));
  $('#source-name').textContent=data.source;$('#source-hash').textContent=data.sourceSha256;
  $('#sql-pass').textContent=data.upstreamStats.sqlPass;$('#rerun-pass').textContent=data.upstreamStats.rerunPass;$('#dax-pending').textContent=data.upstreamStats.daxPending;
  const done = data.tasks.reduce((a,t)=>a+t.acceptedComputed,0);
  $('#overall-percent').textContent=percent(done/data.tasks.length*100).replace('%','');$('#overall-count').textContent=`${done} / ${data.tasks.length}`;
  $('#overall-self').textContent=percent(data.tasks.reduce((a,t)=>a+t.selfProgress,0)/data.tasks.length);
  $('#pending-count').textContent=`${done} / ${data.tasks.length}`;
  const acceptedPercent = done/data.tasks.length*100;
  const track = $('.summary-track');
  track.setAttribute('aria-valuenow',String(acceptedPercent));
  track.querySelector('span').style.width=`${acceptedPercent}%`;
  $('#source-cards').innerHTML=data.sources.map(s=>`<button class="source-card" data-source="${s.id}"><span class="source-icon">${docIcon}</span><span><strong>${esc(s.title)}</strong><small>${esc(s.path)}</small></span><span class="source-more" aria-hidden="true">⋯</span></button>`).join('');
  renderWeeks();renderTasks();renderUpstream();
})();

function renderTeamProgress() {
  const p = window.PROGRESS_DATA.teamProgress;
  const caption = document.getElementById('team-progress-caption');
  const body = document.getElementById('team-progress-rows');
  if (!p || !caption || !body) return;
  caption.textContent = `${p.accepted}/${p.total} task DONE/PASS · Tuần 1: ${p.week1.accepted}/${p.week1.total} · Tuần 2: ${p.week2.accepted}/${p.week2.total} · ${p.date}`;
  body.replaceChildren(...p.members.map(m => {
    const tr = document.createElement('tr');
    for (const text of [m.member, `${m.accepted}/${m.total}`, `${m.percent.toFixed(1)}%`]) { const td = document.createElement('td'); td.textContent = text; tr.append(td); }
    const td = document.createElement('td'); const progress = document.createElement('progress'); progress.max = m.total; progress.value = m.accepted; progress.setAttribute('aria-label', `${m.member}: ${m.accepted} trên ${m.total} task đã nghiệm thu`); td.append(progress); tr.append(td); return tr;
  }));
}
renderTeamProgress();
