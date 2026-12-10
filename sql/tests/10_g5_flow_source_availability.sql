\set ON_ERROR_STOP on

CREATE TEMP TABLE expected_flows AS
WITH test_files(scenario, family, source_hash, active, status) AS (
    VALUES
        ('loaded_empty', 'accessions', 'sha-a', true, 'LOADED'),
        ('loaded_empty', 'separations', 'sha-s', true, 'LOADED'),
        ('missing_family', 'accessions', 'sha-a', true, 'FAILED'),
        ('missing_family', 'separations', 'sha-s', true, 'LOADED'),
        ('wrong_hash', 'accessions', 'sha-wrong', true, 'LOADED'),
        ('wrong_hash', 'separations', 'sha-s', true, 'LOADED'),
        ('unseen_agency', 'accessions', 'sha-a', true, 'LOADED'),
        ('unseen_agency', 'separations', 'sha-s', true, 'LOADED')
), test_audit(scenario, family, audit_hash, lookup_field) AS (
    SELECT scenario, family, CASE family WHEN 'accessions' THEN 'sha-a' ELSE 'sha-s' END,
           'agency_code'
    FROM test_files
), confirmed AS (
    -- The warehouse view audit.fk_lookup_coverage joins the source hash and keeps
    -- active LOADED sources. The DQ Mart retains that row when observed facts are empty.
    SELECT audit.scenario, audit.family
    FROM test_audit audit JOIN test_files file
      ON audit.scenario = file.scenario AND audit.family = file.family
     AND audit.audit_hash = file.source_hash
    WHERE file.active AND file.status = 'LOADED' AND audit.lookup_field = 'agency_code'
), test_activity(scenario, accessions, separations, headcount) AS (
    VALUES
        ('loaded_empty', 0::bigint, 8::bigint, 50::bigint),
        ('missing_family', 0::bigint, 8::bigint, 50::bigint),
        ('wrong_hash', 0::bigint, 8::bigint, 50::bigint),
        ('unseen_agency', NULL::bigint, NULL::bigint, NULL::bigint)
), cases AS (
    SELECT activity.scenario,
           EXISTS (SELECT FROM confirmed WHERE scenario = activity.scenario AND family = 'accessions') AS has_audit_accessions,
           EXISTS (SELECT FROM confirmed WHERE scenario = activity.scenario AND family = 'separations') AS has_audit_separations,
           activity.accessions, activity.separations, activity.headcount
    FROM test_activity activity
    UNION ALL
    SELECT codes.agency_code,
           EXISTS (SELECT FROM mart.dq_coverage_monthly WHERE month_key = 202504 AND family = 'accessions' AND lookup_field = 'agency_code'),
           EXISTS (SELECT FROM mart.dq_coverage_monthly WHERE month_key = 202504 AND family = 'separations' AND lookup_field = 'agency_code'),
           flow.accessions, flow.separations, snap.headcount
    FROM (VALUES ('AA'), ('AF')) AS codes(agency_code)
    LEFT JOIN mart.personnel_flows_monthly flow ON flow.month_key = 202504 AND codes.agency_code = flow.agency_code
    LEFT JOIN mart.workforce_monthly snap ON snap.month_key = 202504 AND codes.agency_code = snap.agency_code
), resolved AS (
    SELECT scenario,
           CASE WHEN has_audit_accessions AND (accessions IS NOT NULL OR headcount IS NOT NULL)
                THEN coalesce(accessions, 0) END AS k06,
           CASE WHEN has_audit_separations AND (separations IS NOT NULL OR headcount IS NOT NULL)
                THEN coalesce(separations, 0) END AS k07
    FROM cases
)
SELECT scenario, k06, k07, k06 - k07 AS k08 FROM resolved;

DO $test$
BEGIN
    IF EXISTS (
        SELECT * FROM expected_flows
        EXCEPT
        SELECT * FROM (VALUES
            ('AA', 0::bigint, 0::bigint, 0::bigint),
            ('AF', 270::bigint, 1269::bigint, -999::bigint),
            ('loaded_empty', 0::bigint, 8::bigint, -8::bigint),
            ('missing_family', NULL::bigint, 8::bigint, NULL::bigint),
            ('wrong_hash', NULL::bigint, 8::bigint, NULL::bigint),
            ('unseen_agency', NULL::bigint, NULL::bigint, NULL::bigint)
        ) AS expected(scenario, k06, k07, k08)
    ) OR (SELECT count(*) FROM expected_flows) <> 6 THEN
        RAISE EXCEPTION 'Flow source availability and BLANK differ from expectations';
    END IF;
END
$test$;
SELECT * FROM expected_flows ORDER BY scenario;
