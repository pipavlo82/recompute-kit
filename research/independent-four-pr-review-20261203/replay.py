"""Replay a preserved evidence package in a new directory. Linux, Python3, Git."""
import argparse,hashlib,json,os,shutil,subprocess,sys
from pathlib import Path
R=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('output',type=Path);p.add_argument('--full',action='store_true');a=p.parse_args();D=a.output.resolve()
if D.exists():raise SystemExit('Use a new output directory; historical evidence is never overwritten.')
manifest=json.loads((R/'MANIFEST.json').read_bytes())
for n,h in manifest.items():
 if hashlib.sha256((R/n).read_bytes()).hexdigest()!=h:raise RuntimeError('Hash mismatch '+n)
D.mkdir(parents=True);L=D/'execution';L.mkdir();E=D/'evidence';E.mkdir();(E/'logs').mkdir();(E/'acquisition').mkdir()
for n in ['setup_linux.py','independent.py','model_campaign.py','rebase89.py','extra_checks.py','mcp_mutations.py','mcp_probe.py','lock_controls.py']:
 shutil.copyfile(R/n,E/n)
env=os.environ.copy();env['CHUGGIE_REVIEW_ROOT']=str(L)
def run(name,cmd):
 q=subprocess.run(cmd,capture_output=True,env=env,timeout=1800);(D/(name+'.log')).write_bytes(q.stdout+q.stderr);print(name,q.returncode,flush=True)
 if q.returncode:raise RuntimeError(name)
run('clone',['git','clone','--quiet','--no-checkout',str(R/'sources/pinned-sources.bundle'),str(L/'repo')])
run('refs',['git','-C',str(L/'repo'),'fetch','--quiet',str(R/'sources/pinned-sources.bundle'),'refs/review/*:refs/review/*'])
run('chuggie-replay',[sys.executable,'-B',str(E/'setup_linux.py')])
run('independent-replay',[sys.executable,'-B',str(E/'independent.py')])
for mode,flags in [('repeat',[]),('optimized',['-O'])]:run('model-'+mode,[sys.executable,'-B',*flags,str(E/'model_campaign.py'),str(E/f'model-{mode}.json')])
if json.loads((E/'independent/NATIVE_CONTROLS.json').read_bytes())!=json.loads((R/'independent/NATIVE_CONTROLS.json').read_bytes()):raise RuntimeError('Native result drift')
if json.loads((E/'model-optimized.json').read_bytes())!=json.loads((R/'model-optimized.json').read_bytes()):raise RuntimeError('Model result drift')
if a.full:
 for n in ['rebase89','extra_checks','mcp_mutations','lock_controls']:run(n,[sys.executable,'-B',str(E/(n+'.py'))])
 for n in ['EXTRA_RUNS.json','MCP_MUTATIONS.json','LOCK_CONTROLS.json']:
  if json.loads((E/n).read_bytes())!=json.loads((R/n).read_bytes()):raise RuntimeError('Full replay observations differ: '+n)
 old=json.loads((R/'REBASE89.json').read_bytes());new=json.loads((E/'REBASE89.json').read_bytes())
 if old['preserved']!=new['preserved'] or old['runs']!=new['runs']:raise RuntimeError('Rebase/build/preservation drift')
 oldtree=json.loads((R/'acquisition/PINS_LINUX.json').read_bytes())['pins']['main']['sha']
 if new['main']!=oldtree:raise RuntimeError('Main drift')
else:print('Full Docker/rebase/native-suite campaign NOT_EXECUTED by default. Use --full with dependencies and Docker.')
(D/'REPLAY_RESULT.json').write_text(json.dumps({'status':'MATCH','full':a.full,'manifest_members':len(manifest),'native_controls':42,'model_cases':616,'model_mutants':16,'survivor':'equivalent_conflict_order'},indent=2)+'\n')
