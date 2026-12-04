import argparse,hashlib,json,os,shutil,subprocess,sys,zipfile
from pathlib import Path
R=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('output',type=Path);a=p.parse_args();O=a.output.resolve()
if O.exists():raise SystemExit('Use a new output directory')
if not shutil.which('bun'):raise SystemExit('Bun1.4.4 must be on PATH')
def sha(b):return hashlib.sha256(b).hexdigest()
for line in (R/'PUBLICATION_SHA256SUMS').read_text().splitlines():
 h,n=line.split('  ',1)
 if sha((R/n).read_bytes())!=h:raise RuntimeError('Publication mismatch '+n)
def archive(d,n,h):
 z=d/n
 if sha(z.read_bytes())!=h:raise RuntimeError('ZIP identity mismatch '+n)
 with zipfile.ZipFile(z) as f:
  m=json.loads(f.read('MANIFEST.json'))
  for n,h in m.items():
   if sha(f.read(n))!=h or f.read(n)!=(d/n).read_bytes():raise RuntimeError('Historical mismatch '+n)
  for n in f.namelist():
   if f.read(n)!=(d/n).read_bytes():raise RuntimeError('Extracted identity mismatch '+n)
 return len(m)
prior=R.parent/'pr99-pr100-independent-repair-review-20261203'
n=archive(prior/'pr99','PR99_INDEPENDENT_REPAIR_REVIEW.zip','b2ad780f1e12efcc70a8a01f56190fe1068491f719588a83212ede9651216a1f')+archive(prior/'pr100','PR100_INDEPENDENT_REPAIR_REVIEW.zip','e8592e37fe8dfa90c738052246ff75d2d1db88bf83d88283ea2a0b1d975fe529')
fresh=archive(R,'PR99_PR100_FEDERICO_FOLLOWUP.zip','cc2bcb80a6a5ca558cd73fa6d7f0f64d698b5fb8cd1e831491a5dda5c482b1f3')
if (n,fresh)!=(2987,223):raise RuntimeError('Payload count drift')
hist=json.loads((R/'HISTORICAL_PRESERVATION.json').read_bytes())
for pkg in hist['packages']:
 for path,h in pkg['manifest'].items():
  if sha((prior/('pr'+str(pkg['pr']))/path).read_bytes())!=h:raise RuntimeError('Preserved manifest mismatch')
print('Verified2987 prior and223 follow-up payloads; all three ZIPs unchanged',flush=True)
O.mkdir(parents=True);env=os.environ.copy();env['PATH']=str(Path(sys.executable).parent)+os.pathsep+env.get('PATH','')
def run(n,args):
 q=subprocess.run(args,capture_output=True,env=env,timeout=300);(O/(n+'.log')).write_bytes(q.stdout+q.stderr);print(n,q.returncode,flush=True)
 if q.returncode:raise RuntimeError(n+' failed; see log')
def compare(actual,expected):
 if json.loads(actual.read_bytes())!=json.loads(expected.read_bytes()):raise RuntimeError('Replay drift '+str(actual))
run('digest',[sys.executable,str(R/'digest.py'),str(O/'digest'),'--current-archive','pr99-closing-scoped.tar'])
for n in ['SUMMARY.json','RESULTS.json','HISTORICAL_IDENTITIES.json','ALTERNATIVE_PREIMAGES.json']:
 compare(O/'digest'/n,R/'digest-results-closing'/n)
for mode,flags in [('normal',[]),('optimized',['-O'])]:
 D=O/('tokens-'+mode);run('tokens-'+mode,[sys.executable,*flags,str(R/'tokens.py'),str(D)])
 for n in ['SUMMARY.json','RESULTS.json','TOKEN_MATRIX.json','MUTATIONS.json']:compare(D/n,R/'token-results'/n)
run('boundary',[sys.executable,str(R/'boundary_probe.py'),str(O/'boundary'),str(O/'tokens-normal'),str(O/'digest')])
compare(O/'boundary/BOUNDARIES.json',R/'boundary-results/BOUNDARIES.json')
native=json.loads((O/'boundary/NATIVE.json').read_bytes())
if native['current99_check_exit']!=0:raise RuntimeError('Native check failed')
log=(O/'boundary/current99-check.log').read_text()
if len([x for x in log.splitlines() if x.startswith('OK   ')])!=12:raise RuntimeError('Native12-vector count changed')
result={'status':'MATCH','historical_payloads':2987,'followup_payloads':223,'cross_language_inputs':55,'legacy_matches':42,'compact_matches':0,'boundary_pairs':65536,'native_vectors':12,'physical_mutation_statuses':['KILLED','SURVIVED']}
(O/'REPLAY_RESULT.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
