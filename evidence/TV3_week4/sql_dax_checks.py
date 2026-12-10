"""SQL/DAX evidence contract: explicit BLANK, units, precision and provenance."""
from decimal import Decimal, InvalidOperation
import hashlib
import json

ACTUAL_COLUMNS = ('case_id','dax_value','dax_is_blank','value_unit','display_decimals',
                  'operator','report_version','data_version','evidence')


def case_id(kpi, filters):
    canonical=json.dumps([kpi,filters],ensure_ascii=False,sort_keys=True,separators=(',',':'))
    return 'TV3-'+hashlib.sha256(canonical.encode()).hexdigest()[:16]


def assess(reference, actual, expected_report_version):
    if not actual:
        return 'PENDING_TV4', 'DAX actual not supplied'
    required=('operator','report_version','data_version','evidence')
    if any(not str(actual.get(key,'')).strip() for key in required):
        return 'PENDING_EVIDENCE', 'Missing operator/report/data version or evidence'
    if actual['data_version']!=reference['data_version']:
        return 'STALE_VERSION', 'Actual belongs to a different data version'
    if not expected_report_version:
        return 'PENDING_REPORT_VERSION', 'Select the report version to certify'
    if actual['report_version'] != expected_report_version:
        return 'STALE_REPORT_VERSION', 'Actual belongs to a different report version'
    blank=str(actual.get('dax_is_blank','')).lower()
    if blank not in ('true','false'):
        return 'PENDING_TV4', 'Set dax_is_blank explicitly to true or false'
    value=str(actual.get('dax_value','')).strip()
    if blank=='true' and value:
        raise ValueError('BLANK actual cannot also contain a numeric value')
    sql_blank=reference['sql_is_blank']=='true'
    if sql_blank or blank=='true':
        return ('PASS','Both SQL NULL and DAX BLANK') if sql_blank and blank=='true' else ('FAIL','NULL/BLANK semantics differ')
    if not value:
        return 'PENDING_TV4','Numeric actual missing; empty is not zero'
    unit=actual.get('value_unit','')
    if reference['value_unit']=='count' and unit!='count':
        raise ValueError('Count KPI requires count actuals')
    if reference['value_unit']=='ratio' and unit not in ('ratio','percent'):
        raise ValueError('Ratio KPI requires ratio or percent actuals')
    try:
        observed=Decimal(value); expected=Decimal(str(reference['sql_value']))
        decimals=int(actual.get('display_decimals',''))
    except (InvalidOperation,ValueError) as error:
        raise ValueError('Actual/precision is invalid') from error
    if not observed.is_finite() or not expected.is_finite() or not 0<=decimals<=12:
        raise ValueError('Actual must be finite; display_decimals must be between 0 and 12')
    if unit=='percent': observed/=100
    if reference['value_unit']=='count':
        if observed!=observed.to_integral_value(): raise ValueError('Count actual must be integral')
        tolerance=Decimal(0)
    else:
        tolerance=Decimal('0.5')*(Decimal(10)**(-decimals))
        if unit=='percent': tolerance/=100
        # SQL reference ratios are rounded to six decimal places.
        tolerance+=Decimal('0.0000005')
    delta=abs(observed-expected)
    return ('PASS' if delta<=tolerance else 'FAIL',f'absolute delta={delta}; tolerance={tolerance}')


def reconcile(references, actuals, expected_report_version):
    known={row['case_id'] for row in references}
    indexed={}
    for row in actuals:
        if row['case_id'] not in known: raise ValueError('Unknown case_id: '+row['case_id'])
        if row['case_id'] in indexed: raise ValueError('Duplicate actual case_id: '+row['case_id'])
        # An unchanged template row remains pending.
        if any(str(row.get(key,'')).strip() for key in ('dax_value','dax_is_blank','operator','evidence')):
            indexed[row['case_id']]=row
    output=[]
    for row in references:
        record=dict(row)
        if row['kpi']=='UNKNOWN':
            record.update(status='SQL_ONLY',comparison_note='Technical SQL check; not a dashboard KPI')
        else:
            actual=indexed.get(row['case_id'])
            status,note=assess(row,actual,expected_report_version)
            record.update(status=status,comparison_note=note)
            for key in ACTUAL_COLUMNS:
                if key != 'case_id':
                    target=key if key.startswith('dax_') else 'dax_'+key
                    record[target]=actual.get(key,'') if actual else ''
        output.append(record)
    return output
