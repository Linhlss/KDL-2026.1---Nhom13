
export const defaultMonth = 202504;
export const monthLabel = month => month == null ? "Tất cả" : String(month).slice(4) + "/" + String(month).slice(0,4);
export function readMonth(value) {
  if (typeof value === "number") return value;
  const match = /^(\d{1,2})\/(\d{4})$/.exec(value ?? "");
  if (!match) return null;
  return Number(match[2]) * 100 + Number(match[1]);
}
const priorMonth = month => month % 100 === 1 ? month - 89 : month - 1;
const valueSum = (rows, index) => rows.length ? rows.reduce((sum, row) => sum + row[index], 0) : null;
const quotient = (a, b) => a != null && b ? a / b : null;
const difference = (a, b) => a != null && b != null ? a - b : null;
const mainMonths = [202503, 202504, 202505, 202506];
const other = "Cơ quan khác";
const accessions = "accessions";
const separations = "separations";

function groups(rows, key) {
  const grouped = new Map();
  for (const row of rows) {
    const label = key(row);
    if (!grouped.has(label)) grouped.set(label, []);
    grouped.get(label).push(row);
  }
  return grouped;
}

function span(data, selected) {
  return selected ? data.filter(row => row[1] === selected) : data;
}
function workforceMetrics(rows, month) {
  const HC = valueSum(rows.filter(row => row[0] === month), 2);
  const Prev = valueSum(rows.filter(row => row[0] === priorMonth(month)), 2);
  const Delta = difference(HC, Prev);
  return {HC, Prev, Delta, Rate:quotient(Delta, Prev)};
}
function rateBand(rate, prev) {
  if (rate == null || prev < 1000) return null;
  if (rate <= -.05) return 0;
  if (rate <= -.01) return 1;
  if (rate < 0) return 2;
  return rate === 0 ? 3 : 4;
}
function categoryName(data, row) {
  return data.flowGroups?.[row[2]]?.[row[3]] ?? row[4];
}
function flowMetrics(rows) {
  const In = valueSum(rows.filter(row => row[2] === accessions), 5);
  const Out = valueSum(rows.filter(row => row[2] === separations), 5);
  const Net = In == null && Out == null ? null : (In ?? 0) - (Out ?? 0);
  return {In, Out, Net, Ratio:quotient(Out, In)};
}


function snapshotGroups(data, month) {
  const known = (data.agencyGroups ?? []).filter(row => row[0]===month);
  if (known.some(row=>row[3]!=null)) return known;

  const current = data.workforce.filter(row=>row[0]===month);
  const previous = new Map(data.workforce.filter(row=>row[0]===priorMonth(month)).map(row=>[row[1],row[2]]));
  const top = new Set([...current].sort((a,b)=>b[2]-a[2]||a[1].localeCompare(b[1])).slice(0,5).map(row=>row[1]));
  return current.map(([,code,count]) => {
    const before = previous.get(code);
    const status = before==null ? "Thiếu kỳ" : count>before ? "Tăng" : count<before ? "Giảm" : "Không đổi";
    const size = count>=100000 ? "≥100k" : count>=10000 ? "10k–<100k" : count>=1000 ? "1k–<10k" : count>=100 ? "100–999" : "<100";
    return [month,code,top.has(code)?code:other,size,status];
  });
}

function context(data, state, visual) {
  const active = state.selection;
  const focus = state.month ?? defaultMonth;
  const month = active?.origin === visual.key ? focus : (readMonth(active?.fields.Month) ?? focus);
  const isOrigin = active?.origin === visual.key;
  const filter = isOrigin ? null : active?.fields;
  const workforce = span(data.workforce, state.agency);
  const byAgency = groups(workforce, row => row[1]);
  const geography = span(data.states ?? [], state.agency);
  const groupFields = state.page === "d1" ? snapshotGroups(data,month) : (data.agencyGroups ?? []).filter(row => row[0] === month);
  const groupByCode = new Map(groupFields.map(row => [row[1], row]));
  const agencyCodes = new Set(byAgency.keys());

  if (filter?.Agency) {
    const treemap = active.origin === "d1-treemap";
    for (const code of agencyCodes) {
      const match = treemap ? (groupByCode.get(code)?.[2] ?? other) === filter.Agency : code === filter.Agency;
      if (!match) agencyCodes.delete(code);
    }
  }
  if (filter?.Status || filter?.Band || filter?.Codes || filter?.Index != null) {
    const codes = filter.Codes?.split("|") ?? [];
    for (const code of agencyCodes) {
      const row = groupByCode.get(code);
      const metrics = workforceMetrics(byAgency.get(code), month);
      const matches = (!filter.Status || row?.[4] === filter.Status) &&
        (!filter.Band || row?.[3] === filter.Band) &&
        (!filter.Codes || codes.includes(code)) &&
        (filter.Index == null || rateBand(metrics.Rate, metrics.Prev) === filter.Index);
      if (!matches) agencyCodes.delete(code);
    }
  }
  const subset = rows => rows.filter(row => agencyCodes.has(row[1]));
  const dates = mainMonths.includes(month) ? mainMonths : data.months;
  return {
    month, focus, dates, active, filter, isOrigin, groupByCode, agencyCodes,
    workforce: subset(workforce),
    geography: subset(geography).filter(row => !filter?.Fips || String(row[2]) === String(filter.Fips)),
    categories:subset(data.categories).filter(row => {
      if (filter?.Action && categoryName(data, row) !== filter.Action) return false;
      if (filter?.Component === "Tiếp nhận" && row[2] !== accessions) return false;
      if (filter?.Component === "Rời cơ quan" && row[2] !== separations) return false;
      return true;
    })
  };
}

function selectedRows(rows, ctx) {
  const filter = ctx.isOrigin && ctx.active?.fields;
  if (!filter) return rows;
  return rows.map(row => {
    const relevant = Object.keys(filter).filter(key => Object.hasOwn(row, key));
    if (!relevant.length) return row;
    const match = relevant.every(key => String(row[key]) === String(filter[key]));
    return {...row,__selected__:match ? "on" : "off"};
  });
}

function scopeRow(ctx, state) {
  const Org = ctx.agencyCodes.size === 1 ? [...ctx.agencyCodes][0] : (state.agency ?? "Tất cả");
  return {
    Focus:monthLabel(ctx.month), Previous:monthLabel(priorMonth(ctx.month)), Org,
    DefaultScope:state.month == null && state.agency == null && !state.selection ? 1 : 0
  };
}

function d1Rows(visual, data, ctx, state) {
  const {month, geography, workforce, groupByCode} = ctx;
  const current = geography.filter(row => row[0] === month);
  const currentWorkforce = workforce.filter(row=>row[0]===month);
  const currentByAgency = current.length
    ? Array.from(groups(current,row=>row[1]),([code,rows])=>[code,valueSum(rows,3)])
    : (ctx.filter?.Fips ? [] : currentWorkforce.map(row=>[row[1],row[2]]));
  const snapshot = period => valueSum(geography.filter(row=>row[0]===period),3)
    ?? (ctx.filter?.Fips ? null : valueSum(workforce.filter(row=>row[0]===period),2));
  const currentHC = snapshot(month);
  switch (visual.key) {
    case "d1-summary": {
      const previous = snapshot(priorMonth(month));
      const top = currentByAgency.map(row=>row[1]).sort((a,b)=>b-a).slice(0,5).reduce((a,b)=>a+b,0);
      const delta = difference(currentHC,previous);
      return [{...scopeRow(ctx,state),HC:currentHC,Delta:delta,Rate:quotient(delta,previous),Top:quotient(top,currentHC),N:currentByAgency.length}];
    }
    case "d1-headcount": {
      const focused = readMonth(state.selection?.fields.Month) ?? state.month ?? defaultMonth;
      return data.months.map(period=>{
        const HC = snapshot(period);
        const previous = snapshot(priorMonth(period));
        const Delta = difference(HC,previous);
        return {Month:monthLabel(period),Period:period,HC,Delta,Rate:quotient(Delta,previous),Focused:period===focused};
      });
    }
    case "d1-map":
      return Array.from(groups(current,row => row[2]),([Fips, rows])=>({Fips:String(Fips),HC:valueSum(rows,3)}));
    case "d1-latest": {
      const latest = data.months.at(-1);
      return [{Period:monthLabel(latest),HC:workforceMetrics(data.workforce,latest).HC}];
    }
    case "d1-status":
      return Array.from(groups(currentByAgency,row=>groupByCode.get(row[0])?.[4]),([Status,rows])=>({Status,N:rows.length})).filter(row=>row.Status);
    case "d1-treemap":
      return Array.from(groups(currentByAgency,row=>groupByCode.get(row[0])?.[2]??other),([Agency,rows])=>({Agency,HC:valueSum(rows,1)}));
    case "d1-bands":
      return Array.from(groups(currentByAgency,row=>groupByCode.get(row[0])?.[3]),([Band,rows])=>({Band,N:rows.length,HC:valueSum(rows,1)})).filter(row=>row.Band);
    default: return [];
  }
}

function d2Rows(visual, data, ctx, state) {
  const at = period => ctx.categories.filter(row => row[0] === period);
  const current = at(ctx.month);
  const previous = at(priorMonth(ctx.month));
  const metrics = flowMetrics(current);
  const actionGroups = rows => groups(rows,row => categoryName(data,row));
  switch (visual.key) {
    case "d2-summary": return [{...scopeRow(ctx,state),...metrics}];
    case "d2-waterfall":
      return ["Tiếp nhận","Rời cơ quan","Chênh lệch"].map(Component=>({Component,...metrics}));
    case "d2-agency":
      return Array.from(groups(current,row => row[1]),([Agency,rows])=>({Agency,...flowMetrics(rows)}));
    case "d2-trend":
      return ctx.dates.map(period=>({Month:monthLabel(period),...flowMetrics(at(period))}));
    case "d2-intake-mix":
    case "d2-exit-mix": {
      const family = visual.key === "d2-intake-mix" ? accessions : separations;
      return Array.from(actionGroups(current.filter(row=>row[2]===family)),([Action,rows])=>({Action,...flowMetrics(rows)}));
    }
    case "d2-exit-change": {
      if (!data.months.includes(priorMonth(ctx.month))) return [];
      const now = actionGroups(current.filter(row=>row[2]===separations));
      const before = actionGroups(previous.filter(row=>row[2]===separations));
      return Array.from(new Set([...now.keys(), ...before.keys()]), Action => ({
        Action,Out:valueSum(now.get(Action)??[],5),Prior:valueSum(before.get(Action)??[],5)
      }));
    }
    default: return [];
  }
}

function d3Rows(visual, data, ctx, state) {
  const byAgency = groups(ctx.workforce, row => row[1]);
  switch (visual.key) {
    case "d3-summary":
      return [{...scopeRow(ctx,state),...workforceMetrics(ctx.workforce,ctx.month)}];
    case "d3-profiles":
      return Array.from(byAgency,([Agency,rows])=>ctx.dates.map(month=>({Agency,Month:monthLabel(month),Rate:workforceMetrics(rows,month).Rate}))).flat();
    case "d3-transitions":
      return Array.from(byAgency,([Agency,rows])=>({Agency,April:workforceMetrics(rows,202504).Delta,June:workforceMetrics(rows,202506).Delta}));
    default:
      return Array.from(byAgency,([Agency,rows])=>({Agency,...workforceMetrics(rows,ctx.month)}));
  }
}

export function mainRows(visual, data, state) {
  const ctx = context(data, state, visual);
  const rows = state.page === "d1" ? d1Rows(visual,data,ctx,state)
    : state.page === "d2" ? d2Rows(visual,data,ctx,state) : d3Rows(visual,data,ctx,state);
  return selectedRows(rows,ctx);
}

export function tooltipRows(type,data,state,agency,period) {
  const month = period ?? readMonth(state.selection?.fields.Month) ?? state.month ?? defaultMonth;
  const ctx = context(data,state,{key:"tooltip"});
  if (type === "tooltip-flows") {
    return flowMetrics(span(ctx.categories,agency).filter(row=>row[0]===month));
  }
  const selectedGroup = agency === other;
  const group = new Set(snapshotGroups(data,month).filter(row=>row[2]===other).map(row=>row[1]));
  const matches = code => selectedGroup ? group.has(code) : code === agency;
  let result;
  if (state.page === "d1" && ctx.filter?.Fips) {
    const geo = ctx.geography.filter(row=>matches(row[1]));
    const HC = valueSum(geo.filter(row=>row[0]===month),3);
    const Prev = valueSum(geo.filter(row=>row[0]===priorMonth(month)),3);
    const Delta = difference(HC,Prev);
    result = {HC,Prev,Delta,Rate:quotient(Delta,Prev)};
  } else {
    result = workforceMetrics(data.workforce.filter(row=>matches(row[1])),month);
  }
  return {...result,Share:quotient(result.HC,workforceMetrics(data.workforce,month).HC)};
}
