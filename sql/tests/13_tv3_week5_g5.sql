\set ON_ERROR_STOP on
BEGIN READ ONLY;

DO $g5$
BEGIN
 IF (SELECT count(*) FROM raw_meta.source_file WHERE is_active AND status='LOADED')<>15
    OR (SELECT sum(row_count) FROM raw_meta.source_file WHERE is_active AND status='LOADED')<>11436134 THEN
   RAISE EXCEPTION 'G5 needs exactly 15 active source files and 11,436,134 source rows';
 END IF;
 IF EXISTS (SELECT family,report_month FROM raw_meta.source_file WHERE is_active AND status='LOADED'
            GROUP BY family,report_month HAVING count(*)<>1) THEN
   RAISE EXCEPTION 'Duplicate active family/report-month identity';
 END IF;
 IF EXISTS (
   WITH expected(month_key,headcount,accessions,separations) AS (VALUES
     (202503,2289192,4862,22061),(202504,2271969,7153,24088),
     (202505,2255056,8813,26415),(202506,2241780,9954,19947),(202507,2224444,7760,22640)
   ), observed AS (
     SELECT w.month_key,sum(w.headcount)::bigint AS headcount,
       (SELECT sum(f.accessions)::bigint FROM mart.personnel_flows_monthly f WHERE f.month_key=w.month_key) AS accessions,
       (SELECT sum(f.separations)::bigint FROM mart.personnel_flows_monthly f WHERE f.month_key=w.month_key) AS separations
     FROM mart.workforce_monthly w GROUP BY w.month_key
   )
   (SELECT * FROM observed EXCEPT SELECT * FROM expected)
   UNION ALL (SELECT * FROM expected EXCEPT SELECT * FROM observed)
 ) THEN RAISE EXCEPTION 'Five-period K01/K06/K07 do not match the pinned source'; END IF;
 IF (SELECT count(*) FROM dw.fact_employment_snapshot)<>11282441
    OR (SELECT count(*) FROM dw.fact_accessions)<>38542
    OR (SELECT count(*) FROM dw.fact_separations)<>115151 THEN
   RAISE EXCEPTION 'One-source-row Fact grain or G5 family counts changed';
 END IF;
 IF (SELECT sum(actions) FROM mart.personnel_action_timing_monthly)<>153693
    OR (SELECT sum(actions) FROM mart.personnel_action_timing_monthly
        WHERE effective_month_key>0 AND effective_month_key<>report_month_key)<>725
    OR (SELECT sum(actions) FROM mart.personnel_action_timing_monthly
        WHERE report_month_key=202507 AND effective_month_key=202307)<>132 THEN
   RAISE EXCEPTION 'D4 does not retain the actual report/effective month differences';
 END IF;
 IF (SELECT count(DISTINCT month_key) FROM mart.workforce_monthly)<>5 THEN
   RAISE EXCEPTION 'The G5 history axis must cover all five loaded report periods';
 END IF;
 IF EXISTS (SELECT FROM mart.dq_coverage_monthly WHERE month_key=202507 AND official_coverage_pct IS NOT NULL) THEN
   RAISE EXCEPTION 'July observed labels were promoted to official reference coverage';
 END IF;
END
$g5$;

SELECT * FROM (VALUES
 (202503,2289192,4862,22061),(202504,2271969,7153,24088),
 (202505,2255056,8813,26415),(202506,2241780,9954,19947),(202507,2224444,7760,22640)
) AS expected(month_key,headcount,accessions,separations) ORDER BY month_key;
SELECT report_month_key,effective_month_key,family,actions
FROM mart.personnel_action_timing_monthly ORDER BY 1,2,3;
ROLLBACK;
