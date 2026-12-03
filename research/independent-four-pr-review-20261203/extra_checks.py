import subprocess,json,os,shutil,hashlib,ast,sys
import os
from pathlib import Path
R=Path(__file__).resolve().parent;L=Path(os.environ.get('CHUGGIE_REVIEW_ROOT','/tmp/chuggie-four-pr-review-20261203'));V=os.environ.get('CHUGGIE_PYTHON','python3')
rows=[];env=os.environ.copy();env['PATH']=str(L/'runtime')+':'+str(Path(shutil.which(V)).parent)+':'+env['PATH']
def run(label,args,cwd=None,**kw):
 p=subprocess.run(args,cwd=cwd,capture_output=True,env=env,timeout=600,**kw);(R/'logs'/f'{label}.log').write_bytes(p.stdout+p.stderr);rows.append({'label':label,'exit':p.returncode});print(label,p.returncode,flush=True);return p
reb=json.loads((R/'REBASE89.json').read_bytes());tag='recompute-local-chuggie89:'+reb['head'][:12];(L/'runtime').mkdir(exist_ok=True)
cid=subprocess.check_output(['docker','create',tag]).decode().strip()
subprocess.run(['docker','cp',cid+':/opt/bun/bin/bun',str(L/'runtime/bun')],check=True);subprocess.run(['docker','rm',cid],check=True)
run('runtime-versions',[V,'-c','import sys,subprocess; print(sys.version); print(subprocess.check_output(["bun","--version"]).decode())'])
for pr in [17,70]:
 for mode,flags in [('normal',[]),('repeat',[]),('optimized',['-O'])]:
  check=L/f'pr{pr}/conformance/mutation-survival-v0'/('check' if pr==17 else 'check.py')
  run(f'native-pr{pr}-{mode}',(['bash',str(check)] if pr==17 else ['python3','-B',*flags,str(check)]))
 run(f'native-self-pr{pr}',['bash',str(L/f'pr{pr}/conformance/mutation-survival-v0/self-check'),str(R/f'native-self-pr{pr}.json')])
# End-to-end documented hash in a declared corpus's unused field; no production source is changed.
W=L/'pr81-counterexample';shutil.copytree(L/'pr81',W,ignore=shutil.ignore_patterns('.git','__pycache__'),dirs_exist_ok=True)
subprocess.run(['git','init','-q',str(W)],check=True);subprocess.run(['git','-C',str(W),'add','.'],check=True)
baseDoc=(W/'README.md').read_bytes();suite=W/'conformance/encode-json-utf8-lf-v0';v=suite/'encode-json-utf8-lf-v0.vectors.json';man=suite/'suite.json';baseV=v.read_bytes();baseM=man.read_bytes();h='0x'+'a7'*32
run('pr81-guard-baseline',[V,'-B','tools/test_documented_identifiers.py'],W)
(W/'README.md').write_bytes(baseDoc+b'\nIndependent test identifier: '+h.encode()+b'\n')
run('pr81-doc-only-missing-corpus',[V,'-B','tools/test_documented_identifiers.py'],W)
for label,value in [('unused-note',h),('changed-unused-note','0x'+'b8'*32)]:
 doc=json.loads(baseV);doc['independent_unused_note']=value;v.write_text(json.dumps(doc,indent=2)+'\n');m=json.loads(baseM);m['vectors']['sha256']=hashlib.sha256(v.read_bytes()).hexdigest();man.write_text(json.dumps(m,indent=2)+'\n')
 run('pr81-full-guard-'+label,[V,'-B','tools/test_documented_identifiers.py'],W)
 run('pr81-actual-checker-'+label,[V,'-B','gate.py','--grade'],suite,input=v.read_bytes())
 (R/'independent'/f'pr81-{label}.json').write_bytes(v.read_bytes())
# Actual consumed field mutation: recompute vector pin so pin rejection cannot masquerade as semantic refutation.
doc=json.loads(baseV);item=next(x for x in doc['vectors'] if x['expect']['status']=='success');print('expected fields',item['expect'],flush=True)
field='sha256' if 'sha256' in item['expect'] else 'bytes_hex';item['expect'][field]='0'*64 if field=='sha256' else '00'
v.write_text(json.dumps(doc,indent=2)+'\n');m=json.loads(baseM);m['vectors']['sha256']=hashlib.sha256(v.read_bytes()).hexdigest();man.write_text(json.dumps(m,indent=2)+'\n')
run('pr81-actual-checker-consumed-field',[V,'-B','gate.py','--grade'],suite,input=v.read_bytes())
(R/'independent/pr81-consumed-field.json').write_bytes(v.read_bytes())
for label in ['main','rebase89']:
 W=L/label
 for mode,flags in [('normal',[]),('repeat',[]),('optimized',['-O'])]:run(f'allowlist-{label}-{mode}',[V,'-B',*flags,'tools/test_recompute_repo_allowlist.py'],W)
 run(f'install-{label}',[str(L/'runtime/bun'),'install','--frozen-lockfile'] if label=='rebase89' else [str(L/'runtime/bun'),'install','--no-save'],W)
 run(f'conformance-{label}',[V,'-B','tools/run_conformance.py'],W)
(R/'EXTRA_RUNS.json').write_text(json.dumps(rows,indent=2)+'\n')
