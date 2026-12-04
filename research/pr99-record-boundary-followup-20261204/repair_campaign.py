"""Independent raw-record repair experiment; exact upstream code stays frozen."""
import argparse,ast,contextlib,difflib,hashlib,io,json,os,runpy,subprocess,sys,tarfile
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('output',type=Path);a=p.parse_args();O=a.output.resolve();O.mkdir(exist_ok=False,parents=True);R=Path(__file__).resolve().parent;H=R/'historical'
def put(n,v):
 p=O/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,indent=2)+'\n')
with tarfile.open(H/'sources/current.tar') as t:original=t.extractfile('bin/recompute-mutation-survival').read().decode()
replacements=[('import sys, os, json, argparse, subprocess, hashlib, shutil, tempfile, secrets','import sys, os, json, argparse, subprocess, hashlib, shutil, tempfile, secrets, io'),('capture_output=True, text=True, env=env)','capture_output=True, env=env)'),('return r.returncode, (r.stdout or "") + "\\n" + (r.stderr or "")','''# Decode with the existing default encoding/strict error behavior, preserving CR/LF.
    def decode_record_bytes(data):
        return io.TextIOWrapper(io.BytesIO(data or b""), newline="").read()
    return r.returncode, decode_record_bytes(r.stdout) + "\\n" + decode_record_bytes(r.stderr)'''),('line = line.rstrip("\\r")','line = line[:-1] if line.endswith("\\r") else line')]
candidate=original
for x,y in replacements:
 if candidate.count(x)!=1:raise RuntimeError('repair anchor')
 candidate=candidate.replace(x,y)
(O/'original.py').write_text(original);(O/'candidate.py').write_text(candidate)
(O/'proposed.patch').write_text(''.join(difflib.unified_diff(original.splitlines(True),candidate.splitlines(True),fromfile='a/bin/recompute-mutation-survival',tofile='b/bin/recompute-mutation-survival')))
# Reuse all independently defined fixture source and controls, not candidate logic.
tree=ast.parse((H/'review.py').read_text());ns={'O':O,'sys':sys,'json':json,'subprocess':subprocess,'Path':Path,'trees':{'current':O}}
for node in tree.body:
 if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id in ['W','header','cases'] for t in node.targets):exec(compile(ast.Module(body=[node],type_ignores=[]),'historical-fixtures','exec'),ns)
 if isinstance(node,ast.FunctionDef) and node.name=='run_case':exec(compile(ast.Module(body=[node],type_ignores=[]),'historical-runner','exec'),ns)
# Change only the expected CURRENT outcome for two documented record mismatches.
for name in ['bare-CR-midline','multiple-CR']:
 c=ns['cases'][name];ns['cases'][name]=(*c[:-1],'CRASHED')
rows=[]
for variant in ['original','candidate']:
 for mode in ['normal','optimized']:
  for name in ns['cases']:
   row=ns['run_case']('current',name,mode,tool=O/(variant+'.py'),label=variant);row['variant']=variant;rows.append(row)
put('COMPATIBILITY.json',rows)
# Layer experiment: record raw stdout/stderr, subprocess-normalized text, and candidate-preserved text.
modules={n:runpy.run_path(str(O/(n+'.py'))) for n in ['original','candidate']};token='RECOMPUTE-KILL:nonce:rule-A';record_rows=[]
import shlex
for suffix in ['\n','\r\n','\rtrailing','\r\r\n',' \n']:
 raw=(token+suffix).encode();cmd=shlex.quote(sys.executable)+' -c '+shlex.quote('import sys;sys.stdout.buffer.write('+repr(raw)+');sys.exit(1)')
 q=subprocess.run(cmd,shell=True,capture_output=True);rr={'raw_stdout_hex':q.stdout.hex(),'raw_stderr_hex':q.stderr.hex(),'suffix':suffix,'expected':'KILLED' if suffix in ['\n','\r\n'] else 'CRASHED'}
 for n,m in modules.items():
  rc,out=m['run'](cmd,str(O),'nonce');rr[n]={'captured_text':out,'captured_hex':out.encode().hex(),'observed':'KILLED' if m['attributed_kill'](out,token) else 'CRASHED','exit':rc}
 record_rows.append(rr)
put('RAW_LAYER_COUNTEREXAMPLES.json',record_rows)
# Exact one-CR helper; isolate from subprocess decoder.
direct=[]
for n,m in modules.items():
 for suffix in ['','\r','\r\r','\rtrailing']:
  direct.append({'variant':n,'suffix':suffix,'expected':suffix in ['','\r'],'observed':m['attributed_kill'](token+suffix,token)})
put('DIRECT_RECORDS.json',direct)
# Physical repair reversions. Whole-campaign failure is an observation, not a semantic mutation kill.
mutants={'normalize-newlines':('newline=""','newline=None'),'strip-all-CR':('line = line[:-1] if line.endswith("\\r") else line','line = line.rstrip("\\r")')}
mr=[]
for n,(x,y) in mutants.items():
 f=O/'mutants'/n;f.parent.mkdir(exist_ok=True);f.write_text(candidate.replace(x,y));m=runpy.run_path(str(f))
 r=ns['run_case']('current','bare-CR-midline' if n=='normalize-newlines' else 'multiple-CR',tool=f,label=n)
 direct_actual=m['attributed_kill'](token+'\r\r',token)
 detected=not r['match'] or (n=='strip-all-CR' and direct_actual)
 mr.append({'name':n,'status':'DETECTED' if detected else 'SURVIVED','cli_observation':r,'direct_double_CR_accept':direct_actual,'harness_error':False})
put('REPAIR_MUTATIONS.json',mr)
# Candidate digest identities remain exact on all55 recorded inputs.
vs=json.loads((H/'DIGEST_VECTORS.json').read_text());digest_rows=[]
for v in vs:
 ref=hashlib.sha256(json.dumps({k:v['mutation'].get(k) for k in ['file','find','replace']},sort_keys=True).encode()).hexdigest()
 digest_rows.append({'id':v['id'],'reference':ref,'candidate':modules['candidate']['mutation_sha256'](v['mutation'])})
put('DIGEST_UNCHANGED.json',digest_rows)
summary={'candidate_matches':sum(r['match'] for r in rows if r['variant']=='candidate'),'candidate_cases':54,'original_normative_mismatches':[{'case':r['case'],'mode':r['mode']} for r in rows if r['variant']=='original' and not r['match']],'candidate_digest_matches':sum(r['reference']==r['candidate'] for r in digest_rows),'repair_mutations':mr,'scope':'Output-only framing/run attribution; no assertion attribution proof'}
put('SUMMARY.json',summary)
if summary['candidate_matches']!=54 or summary['candidate_digest_matches']!=55 or any(r['status']!='DETECTED' for r in mr):raise RuntimeError(summary)
print(json.dumps(summary))
