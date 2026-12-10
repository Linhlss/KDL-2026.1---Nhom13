\set ON_ERROR_STOP on

-- Expected values for the retained D3 context and its separate four-month axis.
CREATE TEMP TABLE detail_cases AS
WITH selection(agency, source_month) AS (
    VALUES ('AF', 202504), ('BO', 202505)
), history AS (
    SELECT month_key FROM dw.dim_month WHERE month_key BETWEEN 202503 AND 202506
)
SELECT selection.agency, selection.source_month, history.month_key AS history_month,
       h.headcount AS headcount, h.headcount - previous.headcount AS change,
       flows.accessions, flows.separations,
       (h.headcount IS NULL OR previous.headcount IS NULL) AS missing_comparison
FROM selection CROSS JOIN history
LEFT JOIN mart.workforce_monthly h
  ON h.month_key = history.month_key AND h.agency_code = selection.agency
LEFT JOIN mart.workforce_monthly previous
  ON previous.month_key = to_char(to_date(history.month_key::text, 'YYYYMM') - interval '1 month', 'YYYYMM')::int
 AND previous.agency_code = selection.agency
LEFT JOIN mart.personnel_flows_monthly flows
  ON flows.month_key = history.month_key AND flows.agency_code = selection.agency;

DO $check$
BEGIN
    IF (SELECT count(*) FROM detail_cases) <> 8 THEN
        RAISE EXCEPTION 'Need four history rows for both AF and BO';
    END IF;
    IF NOT EXISTS (SELECT FROM detail_cases WHERE agency = 'AF' AND source_month = 202504
        AND history_month = 202504 AND headcount = 170447 AND change = -1303
        AND accessions = 270 AND separations = 1269 AND NOT missing_comparison) THEN
        RAISE EXCEPTION 'AF April baseline changed';
    END IF;
    IF NOT EXISTS (SELECT FROM detail_cases WHERE agency = 'BO' AND source_month = 202505
        AND history_month = 202505 AND headcount = 529 AND change IS NULL AND missing_comparison) THEN
        RAISE EXCEPTION 'BO May must preserve the missing previous period';
    END IF;
    IF NOT EXISTS (SELECT FROM detail_cases WHERE agency = 'BO' AND source_month = 202505
        AND history_month = 202504 AND headcount IS NULL) THEN
        RAISE EXCEPTION 'BO April must be empty inside the four-month axis';
    END IF;
END
$check$;

SELECT * FROM detail_cases ORDER BY agency, history_month;
