import subprocess,json,hashlib,datetime,os
from pathlib import Path
R=Path(__file__).resolve().parent;G=R/'repository';(R/'acquisition').mkdir(exist_ok=True);(R/'sources').mkdir(exist_ok=True)
def run(a):
 p=subprocess.run(a,capture_output=True,timeout=180)
 if p.returncode:raise RuntimeError(p.stderr.decode(errors='replace'))
 return p.stdout
def git(*a):return run(['git','-C',str(G),*a])
pins={'review':'e95137a','pr17':'fa68f66','pr70':'33c0002','pr81':'83afb98','pr89':'20abb04'}
live={}
for pr in [17,70,81,89]:
 d=json.loads(run(['gh','pr','view',str(pr),'--repo','trustless-ai/recompute-kit','--json','number,title,state,headRefOid,baseRefOid,headRepositoryOwner,url']))
 live[str(pr)]=d
 git('fetch','--quiet','https://github.com/trustless-ai/recompute-kit.git',f'pull/{pr}/head:refs/review/pr{pr}')
git('fetch','--quiet','https://github.com/trustless-ai/recompute-kit.git','main:refs/review/main')
pins['main']=git('rev-parse','refs/review/main').decode().strip()
records={}
for label,short in pins.items():
 sha=git('rev-parse',short+'^{commit}').decode().strip()
 if not sha.startswith(short):raise RuntimeError(label)
 tar=git('archive','--format=tar',sha);(R/'sources'/f'{label}.tar').write_bytes(tar)
 records[label]={'sha':sha,'archive_sha256':hashlib.sha256(tar).hexdigest(),'tree':git('rev-parse',sha+'^{tree}').decode().strip()}
records['review']['branch_observed']=git('rev-parse','origin/pinned-four-pr-review').decode().strip()
out={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'pins':records,'live_prs':live}
(R/'acquisition/PINS.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8',newline='\n')
# Bounded inventory of existing workspaces. Never fetch/reset/edit their repositories.
found=[]
for top in R.parent.iterdir():
 if not top.is_dir() or top==R or 'recompute' not in top.name:continue
 for cur,dirs,files in os.walk(top):
  p=Path(cur);depth=len(p.relative_to(top).parts)
  if '.git' in dirs or '.git' in files:
   head=run(['git','-C',str(p),'rev-parse','HEAD']).decode().strip();status=run(['git','-C',str(p),'status','--porcelain']).decode()
   found.append({'path':str(p),'head':head,'status':status});dirs[:]=[];continue
  dirs[:]=[x for x in dirs if x not in ['node_modules','.venv','target','__pycache__','.git'] and depth<3]
(R/'acquisition/LOCAL_CHECKOUTS.json').write_text(json.dumps(found,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(out,indent=2));print('Local checkouts',len(found))
