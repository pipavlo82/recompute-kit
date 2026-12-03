"""Independent PR100 controls through the unchanged implementation and actual runner."""
import argparse,contextlib,hashlib,importlib.util,io,json,os,re,shutil,subprocess,sys
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('output',type=Path);p.add_argument('--real',action='store_true');a=p.parse_args();O=a.output.resolve();O.mkdir(parents=True,exist_ok=False)
L=Path(os.environ.get('PR100_ROOT','/tmp/pr100-independent-20261203'))
spec=importlib.util.spec_from_file_location('pr100_reviewed',L/'tools/test_documented_identifiers.py');m=importlib.util.module_from_spec(spec)
buf=io.StringIO()
with contextlib.redirect_stdout(buf):spec.loader.exec_module(m)
(O/'original-full-sweep.log').write_text(buf.getvalue())
H='0x'+'12'*32;I='0x'+'34'*32
cases={
 'compares-target':('bad = v["expected_hash"] != '+repr(H),True),
 'unused-note':('bad = v["other"] != '+repr(I),False),
 'membership-only':('bad = '+repr(H)+' not in raw',True),
 'whole-file-digest':('bad = hashlib.sha256(raw.encode()).hexdigest() != ORIGINAL_DIGEST',True),
 'unrelated-assertion':('if v["expected_hash"] != '+repr(H)+':\n    raise AssertionError("independent arithmetic invariant")\nbad = False',True),
 'other-field-same-identifier':('bad = v["unused_note"] != '+repr(H),True),
 'other-identifier':('bad = v["other"] != '+repr(I),False),
 'baseline-red':('bad = True',False),
 'runtime-error-after-substitution':('if v["expected_hash"] != '+repr(H)+':\n    raise RuntimeError("unrelated parser failure")\nbad = False',True),
}
root=O/'synthetic';(root/'tools').mkdir(parents=True);shutil.copyfile(L/'tools/run_conformance.py',root/'tools/run_conformance.py')
rows=[]
for name,(body,expected) in cases.items():
 d=root/'conformance'/name;d.mkdir(parents=True)
 raw=json.dumps({'vectors':[{'expected_hash':H,'unused_note':H,'other':I}]},indent=2)+'\n';vf=d/'vectors.json';vf.write_text(raw)
 code='import json,sys,hashlib\nraw=open("vectors.json").read()\nv=json.loads(raw)["vectors"][0]\nORIGINAL_DIGEST='+repr(hashlib.sha256(raw.encode()).hexdigest())+'\n'+body+'\nprint("FAIL" if bad else "OK")\nsys.exit(1 if bad else 0)\n'
 (d/'check.py').write_text(code)
 manifest={'profile':name.replace('-','_'),'vectors':{'path':'vectors.json','sha256':hashlib.sha256(raw.encode()).hexdigest()},'adapter':{'kind':'stdio','cmd':'python3 check.py','contract':'self_grading'},'runtime':{'commands':['python3']}}
 (d/'suite.json').write_text(json.dumps(manifest,indent=2)+'\n')
 rc=m._load_runner(root);before=rc._run_one(d,manifest,name)
 actual,why=m.pinned_by_substitution(H,root,{vf:name})
 no_repin,why_no=m.substitution_refutes(H,root,str(vf.relative_to(root)),name,repin=False)
 rows.append({'case':name,'expected_observed_pin':expected,'pinned':actual,'match':actual==expected,'baseline_ok':before.ok,'baseline_kind':before.kind,'detail':why,'without_repin':no_repin,'without_repin_detail':why_no,'old_membership_pins':bool(m.pinned_in(H,{'vectors':raw.lower()}))})
(O/'CONTROLS.json').write_text(json.dumps(rows,indent=2)+'\n')
# Physical mutations to copied original implementation functions. Initial import executes unchanged full sweep.
source=(L/'tools/test_documented_identifiers.py').read_text();boundary=source.index('\nfails = []')
mutants={
 'membership_only':('if ok:\n            return True,', 'if True:\n            return True,'),
 'repin_removed':('if repin:', 'if False:'),
 'drift_counts':('after[l].kind == "SUITE"','after[l].kind in ("SUITE", "DRIFT")'),
 'baseline_not_required':('passing = [label for label, r in before.items() if r.ok]','passing = list(before)'),
 'any_failure_counts':('after[l].kind == "SUITE"','True'),
}
mr=[];(O/'mutants').mkdir()
for name,(x,y) in mutants.items():
 assert source.count(x)==1
 changed=source[:boundary].replace(x,y);f=O/'mutants'/(name+'.py');f.write_text(source.replace(x,y))
 ns=dict(m.__dict__);exec(compile(changed,str(f),'exec'),ns)
 checks=[]
 for case in ['compares-target','unused-note','baseline-red']:
  d=root/'conformance'/case;got,why=ns['pinned_by_substitution'](H,root,{d/'vectors.json':case});checks.append({'case':case,'expected':cases[case][1],'actual':got,'detail':why})
 d=root/'conformance'/'unused-note';got,why=ns['substitution_refutes'](H,root,str((d/'vectors.json').relative_to(root)),d.name,repin=False);checks.append({'case':'DRIFT-not-refutation','expected':False,'actual':got,'detail':why})
 # A declaring suite whose checker exits 2 only after substitution is RUNNER, not SUITE.
 d=root/'conformance'/'compares-target';saved=(d/'check.py').read_text();(d/'check.py').write_text(saved.replace('sys.exit(1 if bad else 0)','sys.exit(2 if bad else 0)'))
 got,why=ns['pinned_by_substitution'](H,root,{d/'vectors.json':d.name});checks.append({'case':'RUNNER-not-refutation','expected':False,'actual':got,'detail':why});(d/'check.py').write_text(saved)
 mr.append({'name':name,'status':'KILLED' if any(c['actual']!=c['expected'] for c in checks) else 'SURVIVED','runtime_error':False,'checks':checks})
(O/'MUTATIONS.json').write_text(json.dumps(mr,indent=2)+'\n')
if a.real:
 real=[]
 for suite in ['communication-chain-v0','companion-envelope-v0','dex-calldata-v0','ens-write-v0','erc8275-win-rate-bps-v0','aggregate-budget-v0']:
  vf=L/'conformance'/suite/(suite+'.vectors.json');raw=vf.read_text();hashes=list(dict.fromkeys(re.findall(r'0x[0-9a-fA-F]{64}\b',raw)))
  if not hashes:hashes=['0x'+h for h in dict.fromkeys(re.findall(r'(?<![0-9a-fA-F])[0-9a-fA-F]{64}(?![0-9a-fA-F])',raw))]
  for ident in hashes[:12]:
   ok,why=m.pinned_by_substitution(ident,L,{vf:suite});real.append({'suite':suite,'identifier':ident,'pinned':ok,'detail':why});print(suite,ident,ok,flush=True)
   if ok or suite=='aggregate-budget-v0':break
 (O/'REAL_HASHES.json').write_text(json.dumps(real,indent=2)+'\n')
(O/'SUMMARY.json').write_text(json.dumps({'cases':len(rows),'matches':sum(r['match'] for r in rows),'mutation_kills':sum(r['status']=='KILLED' for r in mr),'mutations':len(mr),'documented_accounts':{k:len(v) for k,v in m.accounted.items()}},indent=2)+'\n')
print((O/'SUMMARY.json').read_text())
