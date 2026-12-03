from pathlib import Path
import json,hashlib,subprocess,tarfile,datetime
R=Path(__file__).resolve().parent
def run(a):return subprocess.check_output(a,timeout=120).decode().strip()
initial=json.loads((R/'acquisition/LOCAL_CHECKOUTS.json').read_bytes());rows=[]
for x in initial:
 head=run(['git','--no-optional-locks','-C',x['path'],'rev-parse','HEAD']);status=run(['git','--no-optional-locks','-C',x['path'],'status','--porcelain'])
 rows.append({'path':x['path'],'head':head,'head_matches':head==x['head'],'status_matches':status==x['status'].strip()})
 if head!=x['head'] or status!=x['status'].strip():raise RuntimeError('Existing checkout drift '+x['path'])
with tarfile.open(R/'sources/review.tar') as t:
 originals={}
 for p in (R/'chuggie-original').iterdir():
  if p.is_file():
   b=t.extractfile('reviews/pinned-four-pr-review/'+p.name).read();same=b==p.read_bytes();originals[p.name]={'sha256':hashlib.sha256(b).hexdigest(),'unchanged':same}
   if not same:raise RuntimeError('Chuggie original changed')
live={}
pins=json.loads((R/'acquisition/PINS.json').read_bytes())
for pr in [17,70,81,89]:
 x=json.loads(run(['gh','pr','view',str(pr),'--repo','trustless-ai/recompute-kit','--json','state,headRefOid,url']))
 if x['headRefOid']!=pins['pins'][f'pr{pr}']['sha'] or x['state']!='OPEN':raise RuntimeError('Upstream moved')
 live[str(pr)]=x
main=run(['git','ls-remote','https://github.com/trustless-ai/recompute-kit.git','refs/heads/main']).split()[0]
if main!=pins['pins']['main']['sha']:raise RuntimeError('Main moved')
data={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'existing_checkouts':rows,'chuggie_originals':originals,'upstream':live,'main':main,'production':'HOLD','scope':'HEAD and status preserved for25 discovered pre-existing checkouts; exact bytes checked for Chuggie source snapshot. No universal filesystem preservation claim.'}
(R/'PRESERVATION.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8',newline='\n');print('Preserved',len(rows),'checkouts and',len(originals),'original review files')
