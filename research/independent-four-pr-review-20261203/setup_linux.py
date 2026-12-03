import os
from pathlib import Path
import subprocess,json,hashlib,datetime,shutil
L=Path(os.environ.get('CHUGGIE_REVIEW_ROOT','/tmp/chuggie-four-pr-review-20261203'));G=L/'repo';R=Path(__file__).resolve().parent
(R/'logs').mkdir(exist_ok=True);(R/'sources').mkdir(exist_ok=True)
def git(*args):return subprocess.check_output(['git','-C',str(G),*args])
pins={'review':'e95137a614d6529a4afbc62054e747aeb3b0412e','pr17':'fa68f66e45dc8be0888ca02f79bfb5ad17fd1a27','pr70':'33c00027aefe91975bac247e25e2ee754808d2b7','pr81':'83afb9882458c073fd23b1aa0a674c8bd88b5063','pr89':'20abb0457aaaefe98a0e70a6af3c0fac32d1ca98','main':git('rev-parse','origin/main').decode().strip()}
rows={}
for n,s in pins.items():
 if git('rev-parse',s+'^{commit}').decode().strip()!=s:raise RuntimeError(n)
 tar=git('archive','--format=tar',s);(R/'sources'/f'{n}.tar').write_bytes(tar)
 dest=L/('chuggie' if n=='review' else n)
 if not dest.exists():subprocess.run(['git','-C',str(G),'worktree','add','-q','--detach',str(dest),s],check=True)
 rows[n]={'sha':s,'tree':git('rev-parse',s+'^{tree}').decode().strip(),'archive_sha256':hashlib.sha256(tar).hexdigest()}
review=L/'chuggie/reviews/pinned-four-pr-review';shutil.copytree(review,R/'chuggie-original',dirs_exist_ok=True)
rows['review']['branch_now']=git('rev-parse','refs/review/chuggie').decode().strip()
(R/'acquisition/PINS_LINUX.json').write_text(json.dumps({'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'pins':rows},indent=2)+'\n')
for p in [17,70,81]:
 run=subprocess.run(['python3','-B',str(review/'reproduce.py'),'--repo',str(L/f'pr{p}'),'--pr',str(p)],capture_output=True,timeout=120)
 (R/'logs'/f'chuggie-pr{p}-normal.log').write_bytes(run.stdout+run.stderr);print(p,run.returncode,flush=True)
 if run.returncode:raise RuntimeError('Chuggie reproduction failed '+str(p))
for mode,flags in [('normal',[]),('repeat',[]),('optimized',['-O'])]:
 run=subprocess.run(['python3','-B',*flags,'test_candidate.py'],cwd=review,capture_output=True,timeout=60)
 (R/'logs'/f'chuggie-candidate-{mode}.log').write_bytes(run.stdout+run.stderr);print('candidate',mode,run.returncode,flush=True)
 if run.returncode:raise RuntimeError('Chuggie candidate failed '+mode)
# Rebase only a disposable, separately named worktree; retain original PR89 untouched.
reb=L/'rebase89'
if not reb.exists():subprocess.run(['git','-C',str(G),'worktree','add','-q','--detach',str(reb),pins['pr89']],check=True)
r=subprocess.run(['git','-C',str(reb),'-c','user.name=Local review','-c','user.email=local-review@example.invalid','rebase','--onto',pins['main'],'8af958a874fbdb66d1e513eba12ee02f19507b49'],capture_output=True,timeout=120)
(R/'logs/rebase89-initial.log').write_bytes(r.stdout+r.stderr)
print('rebase',r.returncode,r.stdout.decode(),r.stderr.decode())
