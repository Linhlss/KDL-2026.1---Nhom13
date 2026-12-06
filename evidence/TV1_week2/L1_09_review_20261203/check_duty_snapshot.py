from pathlib import Path
from collections import Counter
import openpyxl,hashlib,json,argparse

parser=argparse.ArgumentParser(description='Check the retained Duty Stations publication snapshot')
parser.add_argument('--repo',type=Path,required=True)
R=parser.parse_args().repo.resolve()
p=R/'data/reference/source/DutyStations_20261129.xlsx';data=p.read_bytes()
digest=hashlib.sha256(data).hexdigest()
assert digest=='eb44e38e597b0f8e6798ad69462ebe22aef0649065f690c59d297d49737dc523'
book=openpyxl.load_workbook(p,read_only=True,data_only=True)
codes=[];sheets={};nontext=[]
for sheet in book.worksheets:
    rows=sheet.iter_rows();header=next(rows);assert header[0].value=='Code'
    n=0
    for row in rows:
        code=row[0].value
        if code is None:continue
        n+=1;codes.append(code)
        if row[0].data_type!='s' or not isinstance(code,str):nontext.append(str(code))
    sheets[sheet.title]=n
assert sheets=={'US':43161,'Other':4642}
assert len(codes)==len(set(codes))==47803
assert not nontext and all(len(c)==9 for c in codes)
leading=sum(c.startswith('0') for c in codes);assert leading==5371
result={'result':'PASS','path':'data/reference/source/DutyStations_20261129.xlsx','sha256':digest,'git_blob':'334c261092677c03dc0ee436eb834690c69d5d48','sheet_rows':sheets,'unique_codes':len(set(codes)),'duplicate_codes':len(codes)-len(set(codes)),'code_length':9,'all_codes_stored_as_text':True,'leading_zero_codes':leading,'publication_snapshot':'2026-11-29','historical_validity_202503_202506':'UNVERIFIED','approved_as_historical_FK':False}
target=R/'evidence/TV1_week2/L1_09_review_20261203/duty_snapshot_checks.json';target.parent.mkdir(parents=True,exist_ok=True)
target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False))
