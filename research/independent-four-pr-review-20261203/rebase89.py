import os
from pathlib import Path
import subprocess,os,json,hashlib
R=Path(__file__).resolve().parent;L=Path(os.environ.get('CHUGGIE_REVIEW_ROOT','/tmp/chuggie-four-pr-review-20261203'));W=L/'rebase89';rows=[]
def run(label,args,**kw):
 p=subprocess.run(args,cwd=W,capture_output=True,timeout=900,**kw);(R/'logs'/f'{label}.log').write_bytes(p.stdout+p.stderr);rows.append({'label':label,'exit':p.returncode});print(label,p.returncode,flush=True);return p
f=W/'Dockerfile';s=f.read_text();(R/'Dockerfile-conflict-original.txt').write_text(s)
start=s.index('<<<<<<< HEAD');mid=s.index('=======',start);end=s.index('\n',s.index('>>>>>>>',mid))
f.write_text(s[:start]+s[mid+8:s.index('>>>>>>>',mid)]+s[end+1:])
run('rebase89-stage',['git','add','Dockerfile'])
env=os.environ.copy();env['GIT_EDITOR']='true'
p=run('rebase89-continue',['git','-c','user.name=Local review','-c','user.email=local-review@example.invalid','rebase','--continue'],env=env)
if p.returncode:raise RuntimeError('rebase continue')
sha=subprocess.check_output(['git','rev-parse','HEAD'],cwd=W).decode().strip()
(R/'sources/rebased89.tar').write_bytes(subprocess.check_output(['git','archive','HEAD'],cwd=W))
run('rebase89-range-diff',['git','range-diff','8af958a874fbdb66d1e513eba12ee02f19507b49..20abb0457aaaefe98a0e70a6af3c0fac32d1ca98','26d95c722880e86f91473afdff6ad489ec8d5576..HEAD'])
run('rebase89-diff',['git','diff','26d95c722880e86f91473afdff6ad489ec8d5576','HEAD'])
preserved={}
for n in ['mcp/server.py','bin/recompute-repo','tools/test_recompute_repo_allowlist.py']:
 a=(L/'main'/n).read_bytes();b=(W/n).read_bytes();preserved[n]={'sha256':hashlib.sha256(b).hexdigest(),'same_as_main':a==b}
tag='recompute-local-chuggie89:'+sha[:12]
build=run('docker89-build',['docker','build','-t',tag,'-'],input=(R/'sources/rebased89.tar').read_bytes())
if build.returncode==0:
 smoke=run('docker89-tools',['docker','run','--rm','--network','none','--entrypoint','sh',tag,'-ec','test "$(id -u)" = 10001; command -v forge; command -v cast; command -v gh; test "$(bun --version)" = 1.4.4; python -c "from mcp.server.fastmcp import FastMCP"'])
 p=run('docker89-server-start',['docker','run','-d','--network','none',tag]);cid=p.stdout.decode().strip()
 if p.returncode==0:
  import time
  for i in range(30):
   log=subprocess.run(['docker','logs',cid],capture_output=True)
   if b'Application startup complete' in log.stderr+log.stdout:break
   time.sleep(1)
  (R/'logs/docker89-server.log').write_bytes(log.stdout+log.stderr)
  run('docker89-inspect',['docker','inspect',cid])
  run('docker89-cleanup',['docker','rm','-f',cid])
(R/'REBASE89.json').write_text(json.dumps({'head':sha,'main':'26d95c722880e86f91473afdff6ad489ec8d5576','resolution':'Only Dockerfile pip dependency conflict: retained PR89 exact pins (mcp1.30 remains <2); no server/command-boundary edits.','preserved':preserved,'runs':rows},indent=2)+'\n')
