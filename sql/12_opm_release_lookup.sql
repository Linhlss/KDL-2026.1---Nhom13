-- Use labels observed in the same release when a curated reference is unavailable.
-- Disputed codes stay Unknown. This does not confer official reference coverage.
WITH labels AS (
    SELECT 'agency' AS relation, agency_code AS code, agency AS label
    FROM ods.ods_employment_record WHERE report_month = %(month)s
    UNION ALL
    SELECT 'agency', agency_code, agency
    FROM ods.ods_accessions_record WHERE report_month = %(month)s
    UNION ALL
    SELECT 'agency', agency_code, agency
    FROM ods.ods_separations_record WHERE report_month = %(month)s
    UNION ALL
    SELECT 'accession_category', accession_category_code, accession_category
    FROM ods.ods_accessions_record WHERE report_month = %(month)s
    UNION ALL
    SELECT 'separation_category', separation_category_code, separation_category
    FROM ods.ods_separations_record WHERE report_month = %(month)s
)
INSERT INTO g2_ready_lookup (relation, report_month, code, label, provenance, verification_status)
SELECT relation, %(month)s, code, min(btrim(label)), 'OPM_RELEASE_OBSERVED', 'PARTIAL'
FROM labels
WHERE btrim(code) <> '' AND upper(btrim(code)) <> 'REDACTED'
  AND btrim(label) <> '' AND upper(btrim(label)) <> 'REDACTED'
GROUP BY relation, code
HAVING count(DISTINCT btrim(label)) = 1
ON CONFLICT (relation, report_month, code) DO NOTHING;
