"""Review the pinned TV4 model and generate an applicable patch for KPI boundaries.

Uses source already fetched into Git. The patch is checked against those exact
files, not applied to TV4's branch. No DAX runtime result is claimed.
"""
import argparse
import difflib
import hashlib
import json
import re
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT=Path(__file__).resolve().parents[2]
SOURCE='74f05a31c1a8853cd57356c4a56ac255b75bba6a'
MODEL='bi/powerbi/workforce_mvp_g3_d1/workforce_mvp_g3_d1.SemanticModel/definition/'
FIXES={
    ('dim_action_category','Prev Month Key'): '''
	measure 'Prev Month Key' =
			IF (
			    NOT HASONEVALUE ( dim_month[month_key] ),
			    BLANK (),
			    VAR m = SELECTEDVALUE ( dim_month[month_key] )
			    VAR d = EDATE ( DATE ( INT ( m / 100 ), MOD ( m, 100 ), 1 ), -1 )
			    RETURN YEAR ( d ) * 100 + MONTH ( d )
			)
'''.lstrip('\n'),
    ('personnel_flows_monthly','K08 Event Difference'): '''
	measure 'K08 Event Difference' = IF ( ISBLANK ( [K06 Accessions] ) || ISBLANK ( [K07 Separations] ), BLANK (), [K06 Accessions] - [K07 Separations] )
'''.lstrip('\n'),
    ('dq_coverage_monthly','K10 Official Coverage'): '''
	measure 'K10 Official Coverage' =
			VAR scoped = HASONEVALUE ( dim_month[month_key] )
			    && HASONEVALUE ( dq_coverage_monthly[family] )
			    && HASONEVALUE ( dq_coverage_monthly[lookup_field] )
			VAR verified = SELECTEDVALUE ( dq_coverage_monthly[lookup_status] ) = "VERIFIED"
			    && SELECTEDVALUE ( dq_coverage_monthly[reference_coverage] ) = "COMPLETE"
			VAR eligible = SELECTEDVALUE ( dq_coverage_monthly[eligible_rows] )
			VAR matched = SELECTEDVALUE ( dq_coverage_monthly[official_matched_rows] )
			RETURN IF ( scoped && verified && eligible > 0, DIVIDE ( matched, eligible ), BLANK () )
'''.lstrip('\n'),
}


def source(path):
    return subprocess.check_output(['git','show',SOURCE+':'+path],cwd=ROOT)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir',type=Path,required=True)
    args=parser.parse_args();args.output_dir.mkdir(parents=True,exist_ok=True)
    relationships=source(MODEL+'relationships.tmdl').decode()
    pairs=list(zip(re.findall(r'fromColumn:\s*(\S+)',relationships),re.findall(r'toColumn:\s*(\S+)',relationships)))
    expected={(table+'.month_key','dim_month.month_key') for table in ('workforce_monthly','personnel_flows_monthly','personnel_flows_category_monthly','dq_coverage_monthly')}
    expected|={(table+'.agency_key','dim_agency.agency_key') for table in ('workforce_monthly','personnel_flows_monthly','personnel_flows_category_monthly')}
    expected.add(('personnel_flows_category_monthly.category_key','dim_action_category.category_key'))
    if len(pairs)!=8 or set(pairs)!=expected:raise ValueError('Unexpected model relationships')
    patches=[];hashes={}
    with TemporaryDirectory(prefix='tv3-tv4-patch-') as directory:
        root=Path(directory)
        for (table,measure),replacement in FIXES.items():
            path=MODEL+'tables/'+table+'.tmdl';raw=source(path);old=raw.decode();newline='\r\n' if '\r\n' in old else '\n'
            expression=r"(?ms)^\tmeasure '"+re.escape(measure)+r"' =.*?(?=^\t\tformatString:)"
            updated,n=re.subn(expression,lambda _:replacement.replace('\n',newline),old)
            if n!=1:raise ValueError('Expected exactly one measure: '+measure)
            dest=root/path;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(raw)
            patches.append(''.join(difflib.unified_diff(old.splitlines(keepends=True),updated.splitlines(keepends=True),fromfile='a/'+path,tofile='b/'+path)))
            hashes[path]=hashlib.sha256(raw).hexdigest()
        patch=(args.output_dir/'tv4_dax_boundary_fixes.patch').resolve()
        patch.write_bytes(''.join(patches).encode())
        subprocess.run(['git','apply','--check',str(patch)],cwd=root,check=True)
    result=dict(status='PASS_STATIC_REVIEW_AND_PATCH_APPLIES',source_commit=SOURCE,source_sha256=hashes,
                relationships=pairs,relationship_count=8,measures_patched=[name for _,name in FIXES],
                patch_sha256=hashlib.sha256(patch.read_bytes()).hexdigest(),
                validation_scope='Eight model relationships and git apply --check on exact source files. DAX has not been executed.',
                dax_runtime='PENDING_TV4',independent_qa='PENDING_TV5')
    (args.output_dir/'tv4_model_review.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('PASS eight model relationships and applicable three-measure patch; runtime validation remains with TV4')


if __name__=='__main__':main()
