import argparse,hashlib,json,os,subprocess,sys,tarfile,zipfile,shutil
from pathlib import Path
R=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('output',type=Path);a=p.parse_args();O=a.output.resolve()
if O.exists():raise SystemExit('Use a fresh output directory')
if not shutil.which('bun'):raise SystemExit('Bun1.4.4 must be on PATH for the historical full-checker control')
for line in (R/'SHA256SUMS').read_text().splitlines():
 h,n=line.split('  ',1)
 if hashlib.sha256((R/n).read_bytes()).hexdigest()!=h:raise SystemExit('Publication hash mismatch '+n)
for pr,h in [(99,'b2ad780f1e12efcc70a8a01f56190fe1068491f719588a83212ede9651216a1f'),(100,'e8592e37fe8dfa90c738052246ff75d2d1db88bf83d88283ea2a0b1d975fe529')]:
 d=R/f'pr{pr}';z=d/f'PR{pr}_INDEPENDENT_REPAIR_REVIEW.zip'
 if hashlib.sha256(z.read_bytes()).hexdigest()!=h:raise SystemExit('ZIP changed')
 with zipfile.ZipFile(z) as f:
  m=json.loads(f.read('MANIFEST.json'))
  for n in f.namelist():
   if f.read(n)!=(d/n).read_bytes():raise SystemExit('Extracted bytes changed '+n)
  for n,h in m.items():
   if hashlib.sha256(f.read(n)).hexdigest()!=h:raise SystemExit('Historical hash mismatch '+n)
 print('Verified',pr,len(m),'payloads',flush=True)
O.mkdir(parents=True)
env=os.environ.copy();env['PATH']=str(Path(sys.executable).parent)+os.pathsep+env.get('PATH','')
def run(n,args):
 q=subprocess.run(args,capture_output=True,env=env,timeout=1200);(O/(n+'.log')).write_bytes(q.stdout+q.stderr)
 print(n,q.returncode,flush=True)
 if q.returncode:raise RuntimeError(n+' failed; see retained log')
run('pr99',[sys.executable,'-B',str(R/'pr99/campaign.py'),str(O/'pr99-results')])
got=json.loads((O/'pr99-results/SUMMARY.json').read_text());old=json.loads((R/'pr99/controls/SUMMARY.json').read_text())
if got!=old:raise RuntimeError('PR99 summary drift')
if not json.loads((O/'pr99-results/REUSE.json').read_text())['match']:raise RuntimeError('Token reuse drift')
S=O/'pr100-source';S.mkdir()
with tarfile.open(R/'pr100/sources/pr100.tar') as f:f.extractall(S,filter='data')
run('init',['git','init','-q',str(S)]);run('index',['git','-C',str(S),'add','.']);env['PR100_ROOT']=str(S)
for name,flags in [('normal',[]),('optimized',['-O'])]:
 D=O/('pr100-'+name)
 run('pr100-'+name,[sys.executable,*flags,str(R/'pr100/campaign.py'),str(D)])
 for n in ['SUMMARY.json','CONTROLS.json','MUTATIONS.json']:
  if json.loads((D/n).read_text())!=json.loads((R/'pr100/initial-controls'/n).read_text()):raise RuntimeError('PR100 drift '+n)
run('historical',[sys.executable,str(R/'pr100/historical.py'),str(O/'historical')])
if json.loads((O/'historical/RESULTS.json').read_text())!=json.loads((R/'pr100/historical-controls/RESULTS.json').read_text()):raise RuntimeError('Historical outcomes drift')
if 'after substitution: encode-json-utf8-lf-v0: pass' not in (O/'historical/100-unused-note-repinned.log').read_text():raise RuntimeError('Historical rejection must be caused by a passing substituted checker, not missing runtime or DRIFT')
result={'status':'MATCH','original_payloads':2987,'original_archives_unchanged':True,'pr99_cases':153,'pr99_physical_mutations':6,'pr100_cases_per_mode':9,'pr100_physical_mutations_per_mode':5,'full_Docker_MCP_live_exploration':'NOT_EXECUTED by this wrapper'}
(O/'REPLAY_RESULT.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
