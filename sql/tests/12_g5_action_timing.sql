\set ON_ERROR_STOP on
BEGIN READ ONLY;

DO $$
BEGIN
    IF EXISTS (
        WITH expected AS (
            SELECT report_month_key, effective_month_key, 'accessions' AS family, sum(count_value) AS actions
            FROM dw.fact_accessions GROUP BY report_month_key, effective_month_key
            UNION ALL
            SELECT report_month_key, effective_month_key, 'separations', sum(count_value)
            FROM dw.fact_separations GROUP BY report_month_key, effective_month_key
        ), actual AS (
            SELECT report_month_key, effective_month_key, family, actions
            FROM mart.personnel_action_timing_monthly
        )
        (SELECT * FROM expected EXCEPT SELECT * FROM actual)
        UNION ALL
        (SELECT * FROM actual EXCEPT SELECT * FROM expected)
    ) THEN
        RAISE EXCEPTION 'Timing Mart differs from the source Fact groups';
    END IF;
END;
$$;

WITH reported AS (
    SELECT report_month_key AS month_key, family, sum(actions) AS reported,
           coalesce(sum(actions) FILTER (WHERE effective_month_key > 0 AND effective_month_key <> report_month_key), 0) AS mismatched,
           coalesce(sum(actions) FILTER (WHERE effective_month_key = 0), 0) AS missing
    FROM mart.personnel_action_timing_monthly GROUP BY report_month_key, family
), effective AS (
    SELECT effective_month_key AS month_key, family, sum(actions) AS effective
    FROM mart.personnel_action_timing_monthly GROUP BY effective_month_key, family
)
SELECT r.month_key, r.family, r.reported, coalesce(e.effective, 0) AS effective,
       r.mismatched, r.missing, round(r.mismatched / nullif(r.reported - r.missing, 0), 8) AS mismatch_rate
FROM reported r LEFT JOIN effective e USING (month_key, family)
ORDER BY r.month_key, r.family;

ROLLBACK;
