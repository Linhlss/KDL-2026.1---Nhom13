
const count = new Intl.NumberFormat("vi-VN", { useGrouping: "always" });
const percent = new Intl.NumberFormat("vi-VN", {
  style: "percent",
  minimumFractionDigits: 2,
  maximumFractionDigits: 2,
});
const familyLabels = { accessions: "Tiếp nhận", separations: "Rời cơ quan" };
const snapshots = new WeakMap();

function previousMonth(month) {
  return month % 100 === 1 ? month - 89 : month - 1;
}

function monthLabel(month) {
  return month > 0
    ? String(month % 100).padStart(2, "0") + "/" + Math.floor(month / 100)
    : "Không rõ";
}

function signed(value, format) {
  if (value === null) return "—";
  const sign = value > 0 ? "+" : value < 0 ? "−" : "";
  return sign + format.format(Math.abs(value));
}

function periodStatus(current, prior) {
  return current === null || prior === null ? "⚠ Thiếu một kỳ" : "✓ Đủ hai kỳ";
}

function indexSnapshots(data) {
  if (snapshots.has(data)) return snapshots.get(data);
  const byMonth = new Map();
  const totals = new Map();
  for (const [month, agency, value] of data.workforce) {
    if (!byMonth.has(month)) byMonth.set(month, new Map());
    byMonth.get(month).set(agency, value);
    totals.set(month, (totals.get(month) ?? 0) + value);
  }
  const indexed = { byMonth, totals };
  snapshots.set(data, indexed);
  return indexed;
}

function snapshotStats(data, month, agency) {
  const { byMonth, totals } = indexSnapshots(data);
  const priorMonth = previousMonth(month);
  const current = (agency ? byMonth.get(month)?.get(agency) : totals.get(month)) ?? null;
  const prior = (agency ? byMonth.get(priorMonth)?.get(agency) : totals.get(priorMonth)) ?? null;
  const delta = current !== null && prior !== null ? current - prior : null;
  const rate = delta !== null && prior ? delta / prior : null;
  const national = totals.get(month);
  return { current, prior, delta, rate, share: national && current !== null ? current / national : null };
}

function tableRows(visual, data, state) {
  const month = state.month ?? (state.page === "lookup-d1" ? 202507 : 202504);
  const agency = state.agency;
  const family = state.family;
  const displayCount = value => value === null ? "—" : count.format(value);
  const displayShare = value => value === null ? "—" : percent.format(value);

  if (visual.key === "lookup-d1-pivotTable-2") {
    return data.months.map(period => {
      const { current, prior, delta, rate } = snapshotStats(data, period, agency);
      return { cells: [monthLabel(period), displayCount(current), signed(delta, count),
        signed(rate, percent), periodStatus(current, prior)] };
    });
  }
  if (visual.key === "lookup-d1-pivotTable-1" || visual.key === "lookup-d3-pivotTable-1") {
    const { byMonth } = indexSnapshots(data);
    const currentAgencies = byMonth.get(month) ?? new Map();
    const previousAgencies = byMonth.get(previousMonth(month)) ?? new Map();
    const codes = visual.key === "lookup-d1-pivotTable-1"
      ? [...currentAgencies.keys()]
      : [...new Set([...currentAgencies.keys(), ...previousAgencies.keys()])];
    return codes.filter(code => !agency || code === agency).sort().map(code => {
      const { current, prior, delta, rate, share } = snapshotStats(data, month, code);
      return { agency: code, cells: visual.key === "lookup-d1-pivotTable-1"
        ? [code, displayCount(current), displayShare(share), displayCount(prior), signed(delta, count), signed(rate, percent)]
        : [code, displayCount(prior), displayCount(current), signed(delta, count), signed(rate, percent), periodStatus(current, prior)] };
    });
  }
  if (visual.key === "lookup-d2-pivotTable-1") {
    return data.flows
      .filter(([period, code]) => period === month && (!agency || code === agency))
      .sort((left, right) => left[1].localeCompare(right[1]))
      .map(([, code, intake, exits]) => ({
        agency: code,
        cells: [code, displayCount(intake), displayCount(exits), signed(intake - exits, count)],
      }));
  }
  if (visual.key === "lookup-d2-pivotTable-2") {
    const actions = new Map();
    for (const [period, code, group, category, label, value] of data.categories) {
      if (period !== month || (agency && code !== agency) || (family && group !== family)) continue;
      const key = group + ":" + category;
      const previous = actions.get(key)?.[2] ?? 0;
      actions.set(key, [familyLabels[group], label, previous + value]);
    }
    return [...actions.values()]
      .sort((left, right) => left[0].localeCompare(right[0], "vi") || right[2] - left[2])
      .map(([group, label, value]) => ({ cells: [group, label, count.format(value)] }));
  }
  if (visual.key === "lookup-d4-tableEx-1") {
    return data.timing
      .filter(([reported, effective, group, value]) => reported !== effective && value > 0 &&
        (state.month == null || state.month === reported) &&
        (state.effective == null || state.effective === effective) && (!family || family === group))
      .map(([reported, effective, group, value]) => ({
        cells: [monthLabel(reported), monthLabel(effective), familyLabels[group], count.format(value)],
      }));
  }
  return [];
}

export function lookupPanelRows(visual, data, state) {
  if (visual.key === "lookup-d1-panel") {
    const { current, delta, rate, share } = snapshotStats(data, state.month ?? 202507, state.agency);
    return [{ HC: current, Delta: delta, Rate: rate, Share: share }];
  }
  return [{ Scope: state.agency ?? "Tất cả" }];
}

export function mountLookupVisual(node, visual, data, state, callbacks = {}) {
  const table = document.createElement("table");
  table.className = "lookup-table";
  table.setAttribute("aria-label", visual.text || "Bảng " + visual.fields.map(field => field.alias).join(", "));
  const header = table.createTHead().insertRow();
  for (const column of visual.fields) {
    const heading = document.createElement("th");
    heading.scope = "col";
    heading.textContent = column.alias;
    header.append(heading);
  }
  const rows = tableRows(visual, data, state);
  const body = table.createTBody();
  const agencyAction = visual.key === "lookup-d3-pivotTable-1" ? callbacks.openAgency : callbacks.selectAgency;

  if (!rows.length) {
    const cell = body.insertRow().insertCell();
    cell.colSpan = visual.fields.length;
    cell.textContent = "Không có dữ liệu trong phạm vi đã chọn.";
  }
  for (const row of rows) {
    const tr = body.insertRow();
    for (const [index, text] of row.cells.entries()) {
      const cell = tr.insertCell();
      if (index === 0 && row.agency && agencyAction) {
        const button = document.createElement("button");
        button.textContent = text;
        button.className = "lookup-agency";
        button.setAttribute("aria-label", "Chọn cơ quan " + row.agency);
        button.addEventListener("click", () => agencyAction(row.agency));
        cell.append(button);
      } else {
        cell.textContent = text;
      }
      if (/^[+−-]?(?:[0-9.,]+)(?:%)?$|^—$/.test(text) &&
          !/tháng|kỳ hiệu lực/i.test(visual.fields[index]?.alias ?? "")) {
        cell.classList.add("lookup-number");
      }
    }
  }
  node.classList.add("lookup-table-visual");
  node.replaceChildren(table);
}

