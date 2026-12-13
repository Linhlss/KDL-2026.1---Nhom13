
import {defaultMonth,mainRows,monthLabel,readMonth,tooltipRows} from "./main-data.js";
import {detailRows} from "./detail-data.js";
import {mountLookupVisual,lookupPanelRows} from "./lookup.js";

const stage = document.querySelector(".report-stage");
const canvas = document.querySelector(".report-canvas");
const scrollFrame = document.querySelector(".report-frame");
const live = document.querySelector(".live-status");
const errorBox = document.querySelector(".loading");
const popup = document.querySelector(".report-tooltip");
const menu = document.querySelector(".chart-menu");
const chartPages = ["d1","d2","d3","d4"];
const pageNames = {"d1":"D1 · Tổng quan","d2":"D2 · Luồng nhân sự","d3":"D3 · Thay đổi","d4":"D4 · Lệch kỳ","agency":"Chi tiết cơ quan"};
const familyLabels = {accessions:"Tiếp nhận",separations:"Rời cơ quan"};
const filterLabels = {Agency:"Cơ quan",Month:"Kỳ",Fips:"Mã bang",Status:"Trạng thái",Band:"Quy mô",Action:"Loại hành động",Component:"Luồng",Family:"Nhóm hành động",Report:"Tháng báo cáo",Effective:"Tháng hiệu lực"};
const rangeLabels = ["≤−5%","−5 đến −1%","−1 đến 0%","0%",">0%"];
const byPage = new Map();
const plotViews = [];
const tableViews = [];
let data, report, state, tooltipView, tooltipKey = "";
let size = null;
let renderVersion = 0;

function pageState(page) {
  if (!byPage.has(page)) byPage.set(page,{page,month:null,agency:null,selection:null,family:null,effective:null,timingStatus:null});
  return byPage.get(page);
}

function fitStage() {
  if (!size) return;
  const scale = Math.min(1, Math.max(980,scrollFrame.clientWidth) / size.width);
  canvas.style.setProperty("--scale",String(scale));
  stage.style.width = (size.width * scale) + "px";
  stage.style.height = (size.height * scale) + "px";
}
new ResizeObserver(fitStage).observe(scrollFrame);

function loadJSON(url) {
  return fetch(url).then(response => {
    if (!response.ok) throw new Error("Không tải được " + url);
    return response.json();
  });
}

function html(tag, className, text) {
  const element = document.createElement(tag);
  if (className) element.className = className;
  if (text != null) element.textContent = text;
  return element;
}

function position(element, visual) {
  Object.assign(element.style,{
    left:visual.x + "px", top:visual.y + "px", width:visual.width + "px",
    height:visual.height + "px", zIndex:String(visual.z ?? 0)
  });
}

function go(page, agency, month) {
  const hash = page === "agency" ? "#agency/" + encodeURIComponent(agency) + "/" + month : "#" + page;
  if (location.hash !== hash) location.hash = hash;
}

function openAgency(agency, month) {
  if (!Object.hasOwn(data.agencies,agency)) return;
  go("agency",agency,month ?? readMonth(state.selection?.fields.Month) ?? state.month ?? defaultMonth);
}

function clearVega() {
  for (const entry of plotViews) entry.view.finalize();
  plotViews.length = 0;
  tableViews.length = 0;
}

function resetFilters() {
  const route = state.page;
  byPage.delete(route);
  state = pageState(route);
  updateViews();
}

function applyNativeFilter(field, value) {
  state[field] = value;
  state.selection = null;
  state.effective = null;
  state.timingSource = null;
  state.timingStatus = null;
  updateViews();
}

function displayMonth() {
  if (state.page === "d4" || state.page === "lookup-d4") return state.month ?? "";
  if (state.page.startsWith("lookup-")) return state.month ?? (state.page === "lookup-d1" ? data.months.at(-1) : defaultMonth);
  return readMonth(state.selection?.fields.Month) ?? state.month ?? defaultMonth;
}

function displayAgency() {
  const agency = state.selection?.fields.Agency ?? state.agency;
  return agency && Object.hasOwn(data.agencies,agency) ? agency : state.agency ?? "";
}

function makeSlicer(visual) {
  const field = visual.fields[0]?.column;
  const label = html("label","visual slicer");
  position(label,visual);
  const title = html("span", "slicer-label", visual.text);
  const shell = html("span","select-shell");
  const input = html("select","report-select");
  input.dataset.filter = field;
  let options, onChange;
  if (field === "month_label") {
    const timing = state.page === "d4" || state.page === "lookup-d4";
    const core = ["d2","d3"].includes(state.page);
    options = data.months.filter(month=>!core || month<=202506).map(month=>[month,monthLabel(month)]);
    if (timing) options.unshift(["","Tất cả"]);
    onChange = value => applyNativeFilter("month",value ? Number(value) : null);
  } else if (field === "agency_code") {
    options = [["","Tất cả"],...Object.entries(data.agencies).filter(([code])=>code!=="UNKNOWN").sort(([a],[b])=>a.localeCompare(b)).map(([code,name])=>[code,code,name])];
    onChange = value => applyNativeFilter("agency",value || null);
  } else {
    options = [["","Tất cả"],...Object.entries(familyLabels)];
    onChange = value => applyNativeFilter("family",value || null);
  }
  for (const [value,text,titleText] of options) {
    const option = html("option","",text);
    option.value = value;
    if (titleText) option.title = titleText;
    input.append(option);
  }
  input.addEventListener("change",() => onChange(input.value));
  shell.append(input);
  label.append(title,shell);
  return label;
}

function hasDrawingBehind(visual) {
  return visual.y <= 68 || visual.key.includes("Back");
}

function makeAction(visual) {
  const {type,target} = visual.action ?? {};
  const label = visual.text?.replace(/[←→‹]/g,"").trim() || (type === "Back" ? "Quay lại D3" : pageNames[target]);
  if (!label) return null;
  if (hasDrawingBehind(visual)) {
    const button = html("button","visual report-action clear-action",label);
    button.type = "button";
    button.setAttribute("aria-label",label);
    if (state.page === target) button.setAttribute("aria-current","page");
    button.addEventListener("click",() => go(type === "Back" ? "d3" : target));
    position(button,visual);
    return button;
  }
  const button = html("button","visual report-action filled-action",label);
  button.type = "button";
  if (type === "Bookmark") button.addEventListener("click",resetFilters);
  else if (target) button.addEventListener("click",() => {
    if (target.startsWith("lookup-")) {
      const next = pageState(target);
      next.month = visual.key === "d1-nav-lookup-d1-4" ? data.months.at(-1) : (state.page === "d4" ? state.month : readMonth(state.selection?.fields.Month) ?? state.month);
      next.agency = displayAgency() || null;
      next.family = state.family;
      next.effective = state.effective;
    }
    go(target);
  });
  position(button,visual);
  return button;
}

function chartRows(visual) {
  if (["d1","d2","d3"].includes(state.page)) return mainRows(visual,data,state);
  if (["d4","agency"].includes(state.page)) return detailRows(visual,data,state);
  return lookupPanelRows(visual,data,state);
}

function fieldPick(visual,item) {
  const mark = item?.mark?.name;
  const values = item?.datum;
  if (!values) return null;
  if (visual.key === "agency-month") {
    if (mark === "month_clear") return {_clear:1};
    return mark === "month_button" && values.Month ? {Month:values.Month} : null;
  }
  if (state.page === "agency" && values.Month && !visual.key.endsWith("summary")) return {Month:values.Month};
  if (visual.key === "d4-classification" && (values.State ?? values.Status ?? values.Label)) {
    const label = values.State ?? values.Status ?? values.Label;
    const status = {"Cùng tháng":"Cùng tháng","Cùng kỳ":"Cùng tháng","Hiệu lực sớm":"Hiệu lực sớm","Hiệu lực muộn":"Hiệu lực muộn","Thiếu kỳ":"Thiếu kỳ hiệu lực","Thiếu kỳ hiệu lực":"Thiếu kỳ hiệu lực"}[label];
    return status ? {TimingStatus:status} : null;
  }
  const rule = visual.selection?.find(entry=>entry.mark && entry.mark===mark);
  if (!rule) return null;
  const fields = Object.fromEntries(rule.fields.map(field=>[field,values[field]]).filter(([,value])=>value!=null));
  if (mark === "show_both_flows") return {_clear:1};
  return Object.keys(fields).length ? fields : null;
}

function pick(visual,fields) {
  hideTooltip();
  hideMenu();
  if (visual.key === "d3-lookup" && fields.Agency) {
    openAgency(fields.Agency);
    return;
  }
  if (state.page === "agency") {
    if (fields._clear) {
      state.detailFilter = false;
      state.detailSource = null;
    } else {
      state.month = readMonth(fields.Month) ?? state.month;
      state.detailFilter = true;
      state.detailSource = visual.key;
    }
  } else if (state.page === "d4") {
    const repeated = state.selection?.origin===visual.key && JSON.stringify(state.selection.fields)===JSON.stringify(fields);
    if (repeated) return resetFilters();
    if (fields.Month || fields.Report) {
      state.month = readMonth(fields.Month ?? fields.Report);
      state.effective = readMonth(fields.Effective);
    }
    if (fields.Family) state.family = Object.keys(familyLabels).find(key=>familyLabels[key]===fields.Family) ?? null;
    if (fields.TimingStatus) state.timingStatus = fields.TimingStatus;
    state.timingSource = visual.key;
    state.selection = {origin:visual.key,fields};
  } else {
    const repeated = state.selection?.origin===visual.key && JSON.stringify(state.selection.fields)===JSON.stringify(fields);
    state.selection = repeated || fields._clear || fields.Component==="Chênh lệch" ? null : {origin:visual.key,fields};
  }
  updateViews();
}

function hideMenu() {
  menu.hidden = true;
  menu.replaceChildren();
}
function showAgencyMenu(event,agency) {
  if (!Object.hasOwn(data.agencies,agency)) return;
  event.preventDefault();
  hideTooltip();
  hideMenu();
  const button = html("button","", "Mở Chi tiết cơ quan " + agency);
  button.type = "button";
  button.addEventListener("click",()=>{hideMenu();openAgency(agency);});
  menu.append(button);
  menu.hidden = false;
  placeFloating(menu,event.clientX,event.clientY);
  button.focus();
}

function placeFloating(element,x,y) {
  const width = element.offsetWidth;
  const height = element.offsetHeight;
  const viewport = document.documentElement;
  const left = x + 14 + width <= viewport.clientWidth ? x + 14 : x - width - 14;
  const top = y + 14 + height <= viewport.clientHeight ? y + 14 : y - height - 14;
  element.style.left = Math.max(5,left) + "px";
  element.style.top = Math.max(5,top) + "px";
}

function hideTooltip() {
  popup.hidden = true;
}
function showTooltip(visual,datum,point) {
  const agency = datum?.Agency;
  if (!visual.tooltip || !agency || (!Object.hasOwn(data.agencies,agency) && agency!=="Cơ quan khác")) {
    hideTooltip();
    return;
  }
  const period = readMonth(datum.Month) ?? readMonth(state.selection?.fields.Month) ?? state.month ?? defaultMonth;
  const key = [visual.tooltip,agency,period].join("/");
  if (key !== tooltipKey || !tooltipView) {
    tooltipView?.finalize();
    tooltipKey = key;
    const specPage = report.pages[visual.tooltip];
    const plot = specPage.visuals.find(item=>item.type==="vega");
    const note = specPage.visuals.find(item=>item.type==="textbox");
    const type = visual.tooltip;
    const values = tooltipRows(type,data,state,agency,period);
    const context = agency + ", " + monthLabel(period);
    const row = type==="tooltip-flows" ? {Context:context,...values}
      : {Context:context,Previous:values.Prev,Current:values.HC,Change:values.Delta,Rate:values.Rate,Share:values.Share,Status:values.Delta==null?"⚠ Thiếu một kỳ":"✓ Đủ hai kỳ"};
    popup.className = "report-tooltip " + type;
    popup.style.width = specPage.width + "px";
    popup.style.height = specPage.height + "px";
    popup.setAttribute("aria-label",context);
    popup.dataset.agency = agency;
    popup.dataset.kind = type;
    const content = html("div","visual");
    const textbox = html("div","visual tooltip-note",note.text);
    position(content,plot);
    position(textbox,note);
    popup.replaceChildren(content,textbox);
    tooltipView = new vega.View(vega.parse(plot.spec),{renderer:"svg",container:content})
      .change("dataset",vega.changeset().insert([row])).run();
  }
  popup.hidden = false;
  placeFloating(popup,point.clientX,point.clientY);
}

function matchElement(visual,element) {
  const item = element.__data__;
  if (!item?.datum) return;
  const fields = fieldPick(visual,item);
  const tooltip = visual.tooltip && item.datum.Agency;
  if (!fields && !tooltip) return;
  if (fields) {
    element.dataset.mark = item.mark?.name ?? "";
    element.dataset.pick = JSON.stringify(fields);
    element.setAttribute("tabindex","0");
    element.setAttribute("role","button");
    const spoken = visual.key==="d3-lookup" ? "Mở chi tiết " + (fields.Agency??"")
      : Object.entries(fields).map(([key,value])=>(filterLabels[key]??key)+" "+value).join(", ");
    if (spoken) element.setAttribute("aria-label",spoken);
  } else if (tooltip) {
    element.setAttribute("tabindex","0");
  }
}

function annotateMarks(visual,root) {
  for (const node of root.querySelectorAll("svg > g :is(path,rect,circle,line,text)")) matchElement(visual,node);
}

function makePlot(visual) {
  const summary = visual.key.endsWith("-summary") || visual.key.endsWith("-panel");
  const node = html("section","visual " + (summary ? "background-plot" : "report-plot"));
  position(node,visual);
  node.dataset.visual = visual.key;
  canvas.append(node);
  const view = new vega.View(vega.parse(visual.spec),{renderer:"svg",container:node});
  view.addEventListener("click",(event,item)=>{
    const fields = fieldPick(visual,item);
    if (fields) pick(visual,fields);
    else if (state.selection?.origin===visual.key && !item?.datum?.Agency && !item?.mark?.name) {
      if (state.page === "d4") resetFilters();
      else {state.selection = null;updateViews();}
    }
  });
  if (visual.tooltip) view.addEventListener("mousemove",(event,item)=>showTooltip(visual,item?.datum,event));
  node.addEventListener("mouseleave",hideTooltip);
  node.addEventListener("focusin",event=>{
    const item = event.target.__data__;
    if (visual.tooltip && item?.datum?.Agency) {
      const rect = event.target.getBoundingClientRect();
      showTooltip(visual,item.datum,{clientX:rect.right,clientY:rect.top});
    }
  });
  node.addEventListener("focusout",hideTooltip);
  node.addEventListener("keydown",event=>{
    if ((event.key==="Enter" || event.key===" ") && event.target.dataset.pick) {
      event.preventDefault();
      pick(visual,JSON.parse(event.target.dataset.pick));
    }
  });
  if (visual.key.startsWith("d3-")) view.addEventListener("contextmenu",(event,item)=>{
    if (item?.datum?.Agency) showAgencyMenu(event,item.datum.Agency);
  });
  const mapEmpty = visual.key==="d1-map"
    ? html("p","map-empty","Chưa có dữ liệu theo bang cho kỳ đang xem.")
    : null;
  if (mapEmpty) {
    mapEmpty.hidden = true;
    node.append(mapEmpty);
  }
  plotViews.push({visual,view,node,mapEmpty});
}

async function updateViews() {
  const version = ++renderVersion;
  canvas.removeAttribute("data-ready");
  hideTooltip();
  tooltipKey = "";
  const pending = plotViews.map(entry => {
    const {visual,view,node,mapEmpty} = entry;
    const rows = chartRows(visual);
    if (mapEmpty) {
      mapEmpty.hidden = rows.length>0;
      node.classList.toggle("map-has-no-data",rows.length===0);
    }
    entry.pending = (entry.pending ?? Promise.resolve()).then(async () => {
      if (version !== renderVersion || !node.isConnected) return;
      await view.change("dataset",vega.changeset().remove(()=>true).insert(rows)).runAsync();
      if (version === renderVersion && node.isConnected) annotateMarks(visual,node);
    });
    return entry.pending;
  });
  for (const {visual,node} of tableViews) mountLookupVisual(node,visual,data,state,{openAgency,selectAgency:code=>applyNativeFilter("agency",code)});
  for (const select of canvas.querySelectorAll("select[data-filter]")) {
    if (select.dataset.filter==="agency_code") select.value = displayAgency();
    else if (select.dataset.filter==="month_label") select.value = displayMonth();
    else select.value = state.family ?? "";
  }
  if (state.selection) {
    const names = Object.entries(state.selection.fields).map(([field,value])=>
      (filterLabels[field]??field) + " " + (field==="Index" ? rangeLabels[value] : field==="Codes" ? value.split("|").filter(Boolean).length + " cơ quan" : value));
    live.textContent = "Đã lọc " + names.join(", ") + ". Chọn lại điểm dữ liệu hoặc đặt lại bộ lọc để bỏ chọn.";
    live.dataset.filtered = "true";
  } else {
    live.textContent = "";
    delete live.dataset.filtered;
  }
  await Promise.all(pending);
  if (version === renderVersion) canvas.dataset.ready = "true";
}

async function renderRoute() {
  if (!data || !report) return;
  hideTooltip();
  hideMenu();
  clearVega();
  const [requested,agency,period] = location.hash.slice(1).split("/");
  const supported = [...chartPages,"agency","lookup-d1","lookup-d2","lookup-d3","lookup-d4"];
  const page = supported.includes(requested) ? requested : "d1";
  state = pageState(page);
  if (page === "agency") {
    state = {...state,agency:Object.hasOwn(data.agencies,agency??"")?agency:null,month:data.months.includes(Number(period))?Number(period):defaultMonth,detailFilter:false};
    byPage.set(page,state);
  }
  const config = report.pages[page];
  size = {width:config.width,height:config.height};
  canvas.style.width = size.width + "px";
  canvas.style.height = size.height + "px";
  canvas.dataset.page = page;
  for (const link of document.querySelectorAll(".compact-nav a")) {
    if (link.hash.slice(1) === page) link.setAttribute("aria-current","page");
    else link.removeAttribute("aria-current");
  }
  canvas.removeAttribute("data-ready");
  canvas.replaceChildren();
  for (const visual of config.visuals) {
    if (visual.type==="vega") {
      makePlot(visual);
    } else if (visual.type==="slicer") {
      canvas.append(makeSlicer(visual));
    } else if (visual.type==="actionButton") {
      const button=makeAction(visual);
      if (button) canvas.append(button);
    } else if (visual.type==="pivotTable" || visual.type==="tableEx") {
      const node = html("section","visual lookup-data");
      position(node,visual);
      canvas.append(node);
      tableViews.push({visual,node});
    }
  }
  document.title = "G5 · " + (pageNames[page] ?? config.title);
  fitStage();
  scrollFrame.scrollLeft = 0;
  window.scrollTo(0,0);
  await updateViews();
}

addEventListener("hashchange",()=>renderRoute().catch(reportFailure));
addEventListener("resize",()=>{hideTooltip();hideMenu();});
document.addEventListener("pointerdown",event=>{if(!menu.contains(event.target))hideMenu();});
document.addEventListener("keydown",event=>{if(event.key==="Escape"){hideTooltip();hideMenu();}});
document.querySelector(".clear-selection").addEventListener("click",resetFilters);
for (const link of document.querySelectorAll(".compact-nav a")) {
  link.addEventListener("click",event=>{
    event.preventDefault();
    go(link.hash.slice(1));
  });
}

try {
  [report,data] = await Promise.all([loadJSON("g5/report.json"),loadJSON("g5/g5-data.json")]);
  await renderRoute();
  errorBox.hidden = true;
} catch (error) {
  reportFailure(error);
}

function reportFailure(error) {
  errorBox.hidden = false;
  errorBox.textContent = "Không tải được báo cáo tương tác. Có thể mở bản ảnh trong lúc thử lại.";
  console.error(error);
}
