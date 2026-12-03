"""Independent finite controls; never modify pinned source trees."""
import ast,copy,dataclasses,hashlib,importlib.util,itertools,json,os,shutil,subprocess,sys
import os
from pathlib import Path
R=Path(__file__).resolve().parent;L=Path(os.environ.get('CHUGGIE_REVIEW_ROOT','/tmp/chuggie-four-pr-review-20261203'));O=R/'independent';O.mkdir(exist_ok=True)
def write(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2)+'\n')
def load(p):
 name='candidate_'+hashlib.sha256(str(p).encode()).hexdigest()[:12];s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);sys.modules[name]=m;s.loader.exec_module(m);return m
W='SEMANTIC_RULE_A';cases=[
 ('intended','from target import x\nif x != 1: raise AssertionError("SEMANTIC_RULE_A")\n','KILLED'),
 ('witness-in-stdout-unrelated-exit','from target import x\nif x == 2:\n print("SEMANTIC_RULE_A")\n raise RuntimeError("unrelated setup")\n','KILLED'),
 ('different-assertion-same-text','from target import x\nif x == 2:\n raise AssertionError("SEMANTIC_RULE_A") # Rule B, intended rule A never runs\n','KILLED'),
 ('no-witness-crash','from target import x\nif x == 2: raise RuntimeError("unrelated")\n','CRASHED'),
 ('decorative-observed','from target import x\nif False: raise AssertionError("SEMANTIC_RULE_A")\n','SURVIVED'),
 ('metadata-only-vendor','import os
from pathlib import Path\nif len(Path("target.py").read_bytes()) != 6: raise RuntimeError("size")\nfrom vendor import x\nif x != 1: raise AssertionError("SEMANTIC_RULE_A")\n','SURVIVED'),
 ('vendor-no-observation','from vendor import x\nif x != 1: raise AssertionError("SEMANTIC_RULE_A")\n',None),
]
rows=[]
for pr in [17,70]:
 tool=L/f'pr{pr}/bin/recompute-mutation-survival'
 for mode,flags in [('normal',[]),('repeat',[]),('optimized',['-O'])]:
  for name,code,expected in cases:
   root=O/f'fixtures/pr{pr}-{mode}-{name}';root.mkdir(parents=True,exist_ok=True);work=root/'fixture';work.mkdir(exist_ok=True)
   (work/'target.py').write_text('x = 1\n');(work/'vendor.py').write_text('x = 1\n');(work/'check.py').write_text(code)
   inv=[{'file':'target.py','find':'x = 1','replace':'x = 2','class':'guard','label':name,'kill_witness':W}];write(root/'mutations.json',inv)
   # Each physical target change is applied by the unchanged native tool itself.
   cmd=['python3','-B',*flags,str(tool),'--dir',str(work),'--test-cmd','python3 '+(' '.join(flags)+' ' if flags else '')+'check.py','--mutations',str(root/'mutations.json'),'--out',str(root/'artifact.json')]
   p=subprocess.run(cmd,capture_output=True,timeout=30);(root/'stdout.txt').write_bytes(p.stdout);(root/'stderr.txt').write_bytes(p.stderr)
   a=json.loads((root/'artifact.json').read_bytes());v=a['results'][0]['verdict']
   expected=expected or ('UNVERIFIABLE' if pr==70 else 'SURVIVED')
   rows.append({'pr':pr,'mode':mode,'case':name,'actual':v,'exit':p.returncode,'expected_historical':expected,'match':v==expected,'source_restored':(work/'target.py').read_bytes()==b'x = 1\n'})
write(O/'NATIVE_CONTROLS.json',rows)
original=R/'chuggie-original/candidate.py';source=original.read_text();m=load(original)
pre=['baseline_green','applied_once','same_subject','observed_semantically','adapter_admitted','completed'];allnames=pre+['unrelated_failure','intended_assertion_failed','suite_green']
def oracle(d):
 if any(d[n] is not True for n in pre):return 'UNVERIFIABLE'
 if d['unrelated_failure']:return 'UNVERIFIABLE'
 outcomes={(True,False):'KILLED',(False,True):'SURVIVED'}
 return outcomes.get((d['intended_assertion_failed'],d['suite_green']),'UNVERIFIABLE')
def evaluate(mod):
 bad=[];total=0
 for bits in itertools.product([False,True],repeat=9):
  d=dict(zip(allnames,bits));expected=oracle(d);actual=mod.mutation(mod.Evidence(**d));total+=1
  if actual!=expected:bad.append({'kind':'mutation','input':d,'actual':actual,'expected':expected})
 for bits in itertools.product([False,True],repeat=6):
  names=['declared','exact_field','admitted_checker','same_context','baseline_compared_equal','substitution_refuted_at_field'];d=dict(zip(names,bits));expected='UNACCOUNTED' if not bits[0] else 'PINNED' if sum(bits)==6 else 'DECLARED_ONLY';actual=mod.identifier(mod.IdentifierEvidence(**d));total+=1
  if actual!=expected:bad.append({'kind':'identifier','input':d,'expected':expected,'actual':actual})
 for size in range(4):
  for seq in itertools.product(['KILLED','SURVIVED','UNVERIFIABLE'],repeat=size):
   expected=(1,'verified-bad') if any(x=='SURVIVED' for x in seq) else (0,'verified-good') if len(seq)>0 and set(seq)=={'KILLED'} else (2,'UNVERIFIABLE');actual=mod.aggregate(list(seq));total+=1
   if actual!=expected:bad.append({'kind':'aggregate','input':seq,'actual':actual,'expected':expected})
 return {'total':total,'mismatches':bad}
write(O/'CANDIDATE_ORACLE_HEALTHY.json',evaluate(m))
mutations={}
for n in pre:mutations['remove_'+n]=(f'e.{n},' if n!='completed' else 'e.completed', '' if n!='completed' else 'True')
mutations.update({'ignore_unrelated':('e.unrelated_failure or ','False or '),'ignore_conflict':('(e.intended_assertion_failed and e.suite_green)','False'),'empty_aggregate_pass':('guards and all','all'),'wrong_aggregate_precedence':("if 'SURVIVED' in guards:","if 'SURVIVED' in guards and 'UNVERIFIABLE' not in guards:"),'equivalent_conflict_order':('e.intended_assertion_failed and e.suite_green','e.suite_green and e.intended_assertion_failed')})
for n in ['exact_field','admitted_checker','same_context','baseline_compared_equal','substitution_refuted_at_field']:
 mutations['identifier_ignore_'+n]=('all(vars(e).values())',f'all(v for k,v in vars(e).items() if k != {n!r})')
mutantrows=[]
for n,(a,b) in mutations.items():
 if source.count(a)!=1:raise RuntimeError('mutation anchor '+n)
 p=O/'mutants'/f'{n}.py';p.parent.mkdir(exist_ok=True);p.write_text(source.replace(a,b));res=evaluate(load(p));write(O/'mutants'/f'{n}.json',res)
 mutantrows.append({'name':n,'source_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'status':'KILLED' if res['mismatches'] else 'SURVIVED','mismatch_count':len(res['mismatches']),'crash':False})
write(O/'PHYSICAL_MUTATIONS.json',mutantrows)
print('native',len(rows),'matches',sum(x['match'] for x in rows),'candidate cases',evaluate(m)['total'],'mutants',len(mutantrows),'survivors',[x['name'] for x in mutantrows if x['status']=='SURVIVED'])
