WITH workforce AS (
    SELECT month_key, agency_code, sum(headcount) AS headcount
    FROM mart.workforce_monthly
    GROUP BY month_key, agency_code
), flows AS (
    SELECT month_key, agency_code, sum(accessions) AS accessions, sum(separations) AS separations
    FROM mart.personnel_flows_monthly
    GROUP BY month_key, agency_code
), cases AS (
    SELECT 'D1_month_count', count(DISTINCT month_key) FROM workforce
    UNION ALL SELECT 'D1_history_july_with_april_selected', sum(headcount) FROM workforce WHERE month_key=202507
    UNION ALL SELECT 'D1_AF_april', headcount FROM workforce WHERE month_key=202504 AND agency_code='AF'
    UNION ALL SELECT 'D1_BO_may_previous', (SELECT headcount FROM workforce WHERE month_key=202504 AND agency_code='BO')
    UNION ALL SELECT 'D2_AA_april_zero', COALESCE((SELECT accessions FROM flows WHERE month_key=202504 AND agency_code='AA'),0)
        WHERE EXISTS (SELECT 1 FROM workforce WHERE month_key=202504 AND agency_code='AA')
    UNION ALL SELECT 'D2_category_july_accessions', sum(events) FROM mart.personnel_flows_category_monthly WHERE month_key=202507 AND family='accessions'
    UNION ALL SELECT 'D2_category_july_separations', sum(events) FROM mart.personnel_flows_category_monthly WHERE month_key=202507 AND family='separations'
    UNION ALL SELECT 'D2_july_flow_net', sum(accessions)-sum(separations) FROM flows WHERE month_key=202507
    UNION ALL SELECT 'D3_AG_april_growth', sum(headcount) FILTER (WHERE month_key=202504) - sum(headcount) FILTER (WHERE month_key=202503)
        FROM workforce WHERE agency_code='AG'
    UNION ALL SELECT 'D3_july_history_change', sum(headcount) FILTER (WHERE month_key=202507) - sum(headcount) FILTER (WHERE month_key=202506)
        FROM workforce
    UNION ALL SELECT 'D3_july_history_accessions', sum(accessions) FROM flows WHERE month_key=202507
    UNION ALL SELECT 'D3_july_history_separations', sum(separations) FROM flows WHERE month_key=202507
)
SELECT * FROM cases ORDER BY 1;
