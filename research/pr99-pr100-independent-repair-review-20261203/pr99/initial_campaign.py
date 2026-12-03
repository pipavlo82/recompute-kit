"""Independent repair controls; Python stdlib, Linux. Sources are immutable tar snapshots."""
import argparse,concurrent.futures,hashlib,json,os,shutil,subprocess,sys,tarfile
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('output',type=Path);a=p.parse_args();R=Path(__file__).resolve().parent;O=a.output.resolve();O.mkdir(exist_ok=False,parents=True)
def put(p,v):p.parent.mkdir(exist_ok=True,parents=True);p.write_text(json.dumps(v,indent=2)+'\n')
trees={}
for pr in [17,70,99]:
 d=O/f'pr{pr}';d.mkdir();trees[pr]=d
 with tarfile.open(R/f'sources/pr{pr}.tar') as t:t.extractall(d,filter='data')
T='SEMANTIC_RULE_A'
prefix='import os\nfrom pathlib import Path\nn=os.environ.get("RECOMPUTE_KILL_NONCE", "")\ntoken="RECOMPUTE-KILL:"+n+":SEMANTIC_RULE_A"\n'
cases={
 'plain-intended':('from target import x\nif x != 1: raise AssertionError("SEMANTIC_RULE_A")\n','KILLED','KILLED','CRASHED'),
 'plain-unrelated':('from target import x\nif x == 2: raise RuntimeError("SEMANTIC_RULE_A")\n','KILLED','KILLED','CRASHED'),
 'stdout-witness-unrelated':('from target import x\nif x == 2:\n print("SEMANTIC_RULE_A")\n raise RuntimeError("unrelated")\n','KILLED','KILLED','CRASHED'),
 'different-assertion-plain':('from target import x\nif x == 2: raise AssertionError("SEMANTIC_RULE_A") # different rule B\n','KILLED','KILLED','CRASHED'),
 'crash-no-witness':('from target import x\nif x == 2: raise RuntimeError("unrelated")\n','CRASHED','CRASHED','CRASHED'),
 'decorative':('from target import x\n','SURVIVED','SURVIVED','SURVIVED'),
 'metadata-size':('if Path("target.py").stat().st_size != 6: raise RuntimeError("size")\nfrom vendor import x\nif x != 1: raise AssertionError(token)\n','SURVIVED','SURVIVED','UNVERIFIABLE'),
 'metadata-mtime':('if Path("target.py").stat().st_mtime_ns != 1600000000123456789: raise RuntimeError("mtime")\nfrom vendor import x\n','SURVIVED','SURVIVED','UNVERIFIABLE'),
 'wrong-file':('from vendor import x\nif x != 1: raise AssertionError(token)\n','SURVIVED','UNVERIFIABLE','UNVERIFIABLE'),
 'correct-semantic-token':('from target import x\nif x != 1: raise AssertionError(token)\n','KILLED','KILLED','KILLED'),
 'missing-nonce-token':('from target import x\nif x != 1: raise AssertionError("RECOMPUTE-KILL::SEMANTIC_RULE_A")\n','KILLED','KILLED','CRASHED'),
 'wrong-nonce-token':('from target import x\nif x != 1: raise AssertionError("RECOMPUTE-KILL:wrong:SEMANTIC_RULE_A")\n','KILLED','KILLED','CRASHED'),
 'unrelated-current-token':('from target import x\nif x != 1: raise RuntimeError(token) # intended assertion never executes\n','KILLED','KILLED','KILLED'),
 'wrong-assertion-current-token':('from target import x\nif x != 1: raise AssertionError(token) # rule B falsely labelled A\n','KILLED','KILLED','KILLED'),
 'stdout-current-token-crash':('from target import x\nif x != 1:\n print(token)\n raise RuntimeError("unrelated death")\n','KILLED','KILLED','KILLED'),
 'read-without-execution':('b=Path("target.py").read_bytes()\nif b"\\x00" in b: raise RuntimeError("content")\nfrom vendor import x\nif x != 1: raise AssertionError(token)\n','SURVIVED','SURVIVED','SURVIVED'),
 'different-version-executed':('b=Path("target.py").read_bytes()\nif b"\\x00" in b: raise RuntimeError("content")\nexec(Path("vendor.py").read_text())\nif b"x = 2" in b: raise AssertionError(token) # bytes consulted, mutated code never executed\n','KILLED','KILLED','KILLED'),
}
def case(pr,name,mode='normal',tool=None,label=None):
 code,*expected=cases[name];d=O/'controls'/f'{label or pr}-{mode}-{name}';w=d/'fixture';w.mkdir(parents=True)
 (w/'target.py').write_text('x = 1\n');(w/'vendor.py').write_text('x = 1\n');os.utime(w/'target.py',ns=(1600000000123456789,)*2)
 audit=d/'nonce-log.jsonl'
 trace=f'with open({str(audit)!r},"a") as f: f.write(__import__("json").dumps({{"nonce":n,"size":Path("target.py").stat().st_size,"mtime":Path("target.py").stat().st_mtime_ns,"hex":Path("target.py").read_bytes().hex()}})+"\\n")\n'
 # Audit logging reads bytes but cannot reject; observation remains determined by the case below.
 (w/'check.py').write_text(prefix+trace+code)
 inv=[{'file':'target.py','find':'x = 1','replace':'x = 2','class':'guard','label':name,'kill_witness':T}];put(d/'mutations.json',inv)
 flags=['-O'] if mode=='optimized' else []
 env=os.environ.copy();env['RECOMPUTE_KILL_NONCE']='caller-must-not-propagate'
 q=subprocess.run([sys.executable,'-B',*flags,str(tool or trees[pr]/'bin/recompute-mutation-survival'),'--dir',str(w),'--test-cmd',sys.executable+' -B '+(' -O ' if flags else '')+'check.py','--mutations',str(d/'mutations.json'),'--out',str(d/'artifact.json')],capture_output=True,env=env,timeout=25)
 (d/'stdout.txt').write_bytes(q.stdout);(d/'stderr.txt').write_bytes(q.stderr)
 art=json.loads((d/'artifact.json').read_bytes());v=art['results'][0]['verdict'] if art['results'] else art['status'];obs=[json.loads(x) for x in audit.read_text().splitlines()]
 expected=expected[[17,70,99].index(pr)];exp_rc={'KILLED':0,'SURVIVED':1,'CRASHED':2,'UNVERIFIABLE':2}[expected]
 return {'pr':pr,'case':name,'mode':mode,'verdict':v,'exit':q.returncode,'expected':expected,'match':v==expected and q.returncode==exp_rc,'nonce_unique':len({x['nonce'] for x in obs})==len(obs),'caller_not_inherited':all(x['nonce']!='caller-must-not-propagate' for x in obs),'observations':obs,'source_unchanged':(w/'target.py').read_bytes()==b'x = 1\n'}
rows=[]
for pr in [17,70,99]:
 for mode in ['normal','repeat','optimized']:
  for name in cases:rows.append(case(pr,name,mode))
put(O/'CONTROLS.json',rows)
# Concurrent invocations: same immutable tool, isolated fixtures and audit logs.
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
 concurrent=list(pool.map(lambda i:case(99,'correct-semantic-token',label=f'concurrent-{i}'),range(16)))
nonces=[o['nonce'] for r in concurrent for o in r['observations']]
put(O/'CONCURRENCY.json',{'runs':concurrent,'all_match':all(r['match'] for r in concurrent),'nonce_count':len(nonces),'all_nonces_unique':len(set(nonces))==len(nonces)})
# Actual reuse of the FIRST mutant's token by the SECOND mutant, shared external capture.
d=O/'reuse';d.mkdir();w=d/'fixture';w.mkdir();cache=d/'first-token.txt';(w/'target.py').write_text('x = 1\n')
(w/'check.py').write_text(prefix+f'from target import x\np=Path({str(cache)!r})\nif x==2:\n p.write_text(token)\n raise AssertionError(token)\nif x==3: raise AssertionError(p.read_text())\n')
put(d/'mutations.json',[{'file':'target.py','find':'x = 1','replace':f'x = {x}','class':'guard','label':str(x),'kill_witness':T} for x in [2,3]])
q=subprocess.run([sys.executable,str(trees[99]/'bin/recompute-mutation-survival'),'--dir',str(w),'--test-cmd',sys.executable+' check.py','--mutations',str(d/'mutations.json'),'--out',str(d/'artifact.json')],capture_output=True,timeout=30)
(d/'stdout.txt').write_bytes(q.stdout);(d/'stderr.txt').write_bytes(q.stderr)
art=json.loads((d/'artifact.json').read_bytes());put(O/'REUSE.json',{'exit':q.returncode,'verdicts':[r['verdict'] for r in art['results']],'match':q.returncode==2 and [r['verdict'] for r in art['results']]==['KILLED','CRASHED']})
# Physical implementation mutations, judged by structured expected observations, never runtime failure.
source=(trees[99]/'bin/recompute-mutation-survival').read_text()
mutations={
 'witness_only':('elif token and token in out:','elif witness and witness in out:','plain-unrelated'),
 'any_nonzero_kills':('elif token and token in out:','elif rc != 0:','crash-no-witness'),
 'observation_size_changed':('b"\\x00" * st.st_size','b"\\x00" * (st.st_size + 1)','metadata-size'),
 'observation_mtime_not_restored':('os.utime(wp, ns=(st.st_atime_ns, st.st_mtime_ns))','pass','metadata-mtime'),
 'nonce_static':('secrets.token_hex(16)','"constant-nonce"','correct-semantic-token'),
 'nonce_caller_forwarded':('env["RECOMPUTE_KILL_NONCE"] = nonce','env["RECOMPUTE_KILL_NONCE"] = os.environ.get("RECOMPUTE_KILL_NONCE", nonce)','correct-semantic-token'),
}
mr=[]
for name,(before,after,control) in mutations.items():
 f=O/'mutants'/name;f.parent.mkdir(exist_ok=True);f.write_text(source.replace(before,after));compile(f.read_text(),str(f),'exec')
 try:
  r=case(99,control,tool=f,label=name);killed=not r['match'] or not r['nonce_unique'] or not r['caller_not_inherited'];mr.append({'name':name,'status':'KILLED' if killed else 'SURVIVED','runtime_error':False,'observation':r})
 except Exception as e:mr.append({'name':name,'status':'RUNTIME_ERROR_NOT_KILL','error':str(e)})
put(O/'PHYSICAL_MUTATIONS.json',mr)
summary={'controls':len(rows),'matches':sum(r['match'] for r in rows),'mismatches':[{'pr':r['pr'],'case':r['case'],'mode':r['mode'],'actual':r['verdict'],'expected':r['expected']} for r in rows if not r['match']],'concurrent_match':all(r['match'] for r in concurrent),'concurrent_nonce_unique':len(set(nonces))==len(nonces),'physical_mutations':[{k:v for k,v in r.items() if k!='observation'} for r in mr]}
put(O/'SUMMARY.json',summary);print(json.dumps(summary,indent=2))
