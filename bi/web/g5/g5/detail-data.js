// Data providers for the original G5 timing and agency-detail Vega specs.
const AGENCY_MONTHS = [202503, 202504, 202505, 202506];
const FAMILY_LABELS = {
  accessions: "Tiếp nhận",
  separations: "Rời cơ quan"
};

function monthLabel(month) {
  if (!month) return "Không rõ";
  return String(month % 100).padStart(2, "0") + "/" + Math.floor(month / 100);
}

function previousMonth(month) {
  return month % 100 === 1 ? month - 89 : month - 1;
}

function change(current, previous) {
  return current == null || previous == null ? null : current - previous;
}

function divide(numerator, denominator) {
  return numerator == null || !denominator ? null : numerator / denominator;
}

function totalOrBlank(values) {
  const numbers = values.filter(Number.isFinite);
  return numbers.length ? numbers.reduce((sum, value) => sum + value, 0) : null;
}

function timingStatus(report, effective) {
  if (!effective) return "Thiếu kỳ hiệu lực";
  if (effective === report) return "Cùng tháng";
  return effective < report ? "Hiệu lực sớm" : "Hiệu lực muộn";
}

function timingMeasures(rows) {
  const Reported = totalOrBlank(rows.map(row => row[3]));
  const Mismatch = totalOrBlank(rows.filter(([report, effective]) =>
    effective > 0 && effective !== report).map(row => row[3]));
  const Missing = totalOrBlank(rows.filter(([, effective]) => !effective).map(row => row[3]));
  return {
    Reported, Mismatch, Missing,
    Rate: divide(Mismatch ?? 0, Reported == null ? null : Reported - (Missing ?? 0))
  };
}

function timingDataset(data, state) {
  const family = Object.keys(FAMILY_LABELS).find(key =>
    key === state.family || FAMILY_LABELS[key] === state.family);
  const period = state.timingMonth ?? (state.effective == null ? state.month : null);
  const pairReport = state.effective == null ? null : state.month;
  const all = data.timing.filter(([report, effective, rowFamily]) =>
    (!family || rowFamily === family) &&
    (pairReport == null || report === pairReport) &&
    (state.effective == null || effective === state.effective) &&
    (!state.timingStatus || timingStatus(report, effective) === state.timingStatus));
  const reported = all.filter(([report]) => period == null || report === period);
  return { all, reported, period };
}

function timingClusters(rows, includeFamily) {
  const byPair = new Map();
  for (const row of rows) {
    const [report, effective, family] = row;
    const key = includeFamily ? [report, effective, family].join("|") : [report, effective].join("|");
    if (!byPair.has(key)) byPair.set(key, []);
    byPair.get(key).push(row);
  }
  return [...byPair.values()].map(group => {
    const [report, effective, family] = group[0];
    const { Reported, Mismatch, Missing } = timingMeasures(group);
    const Audit = (Mismatch ?? 0) + (Missing ?? 0);
    return {
      Report: monthLabel(report),
      Effective: monthLabel(effective),
      ...(includeFamily ? { Family: FAMILY_LABELS[family] ?? family } : {}),
      Reported,
      Audit: Audit || null
    };
  });
}

export function timingAuditRows(data, state) {
  return timingClusters(timingDataset(data, state).reported, true)
    .filter(row => row.Audit > 0);
}

function timingRows(key, data, state) {
  if (state.timingSource === key) {
    return timingSelectionRows(key, data, state);
  }
  const { all, reported, period } = timingDataset(data, state);
  switch (key) {
    case "d4-summary": {
      const knownPeriods = new Set(data.months);
      const EffectiveCount = totalOrBlank(all.filter(([, effective]) =>
        period == null ? knownPeriods.has(effective) : effective === period).map(row => row[3]));
      const { Reported, Mismatch, Rate } = timingMeasures(reported);
      return [{ Reported, EffectiveCount, Mismatch, Rate }];
    }
    case "d4-trend":
      return [...new Set(reported.map(([month]) => month))]
        .sort((a, b) => a - b)
        .map(month => ({
          Month: monthLabel(month),
          ...timingMeasures(reported.filter(([report]) => report === month))
        }));
    case "d4-pairs":
      return timingClusters(reported, false);
    case "d4-family":
    case "d4-benchmark":
      return Object.entries(FAMILY_LABELS).map(([family, Family]) => ({
        Family,
        ...timingMeasures(reported.filter(([, , rowFamily]) => rowFamily === family))
      })).filter(row => row.Reported != null);
    case "d4-classification":
    case "d4-audit":
      return timingClusters(reported, true);
    default:
      return [];
  }
}

function timingSelectionRows(key, data, state) {
  const previous = { ...state, timingSource: null };
  let matches;
  switch (key) {
    case "d4-trend":
      previous.month = state.effective == null ? null : previous.month;
      matches = row => row.Month === monthLabel(state.month);
      break;
    case "d4-pairs":
      previous.month = null;
      previous.effective = null;
      matches = row => row.Report === monthLabel(state.month) && row.Effective === monthLabel(state.effective);
      break;
    case "d4-family":
    case "d4-benchmark":
      previous.family = null;
      matches = row => row.Family === (FAMILY_LABELS[state.family] ?? state.family);
      break;
    default:
      return timingRows(key, data, previous);
  }
  return timingRows(key, data, previous).map(row => ({
    ...row, __selected__: matches(row) ? "on" : "off"
  }));
}

function headcount(data, month, agency) {
  return totalOrBlank(data.workforce.filter(([when, who]) =>
    when === month && (agency == null || who === agency)).map(row => row[2]));
}

function agencyMonth(data, month, agency) {
  const HC = headcount(data, month, agency);
  const prior = headcount(data, previousMonth(month), agency);
  const flows = data.flows.filter(([when, who]) => when === month && (agency == null || who === agency));
  const In = totalOrBlank(flows.map(row => row[2])) ?? (HC == null ? null : 0);
  const Out = totalOrBlank(flows.map(row => row[3])) ?? (HC == null ? null : 0);
  const Delta = change(HC, prior);
  return { HC, Delta, Rate: divide(Delta, prior), In, Out, Net: change(In, Out) };
}

function agencyRows(key, data, state) {
  const agency = state.agency || null;
  const Org = agency ?? "Tất cả";
  const focus = state.month ?? 202504;
  const Focus = monthLabel(focus);
  if (key === "agency-summary") {
    return [{ Org, Focus, ...agencyMonth(data, focus, agency) }];
  }
  const months = AGENCY_MONTHS.filter(month => data.months.includes(month));
  if (key === "agency-month") {
    return months.map(month => ({ Month: monthLabel(month), __selected__: month === focus ? "on" : "neutral" }));
  }
  const shown = state.detailFilter && state.detailSource !== key
    ? months.filter(month => month === focus) : months;
  const agencyStart = headcount(data, AGENCY_MONTHS[0], agency);
  const nationalStart = headcount(data, AGENCY_MONTHS[0], null);
  return shown.map(month => {
    const Month = monthLabel(month);
    const values = agencyMonth(data, month, agency);
    const national = headcount(data, month, null);
    const nationalPrevious = headcount(data, previousMonth(month), null);
    const selected = month === focus ? "on" : state.detailFilter ? "off" : "neutral";
    switch (key) {
      case "agency-benchmark": {
        const localIndex = divide(values.HC, agencyStart);
        const nationalIndex = divide(national, nationalStart);
        return { Month, Org, Local: localIndex == null ? null : 100 * localIndex,
          Benchmark: nationalIndex == null ? null : 100 * nationalIndex, __selected__: selected };
      }
      case "agency-flow":
      case "agency-balance":
        return { Month, In: values.In, Out: values.Out, __selected__: selected };
      case "agency-headcount":
        return { Month, HC: values.HC, Focus, __selected__: selected };
      case "agency-rate":
        return { Month, Rate: values.Rate, Nation: divide(change(national, nationalPrevious), nationalPrevious),
          __selected__: selected };
      case "agency-table":
        return { Month, ...values, __selected__: selected };
      default:
        return { Month };
    }
  });
}

export function detailRows(visual, data, state) {
  if (visual.key.startsWith("d4-")) return timingRows(visual.key, data, state);
  if (visual.key.startsWith("agency-")) return agencyRows(visual.key, data, state);
  return [];
}
