from pathlib import Path
import subprocess,json,sys,os,argparse,tarfile
p=argparse.ArgumentParser();p.add_argument('output',type=Path);a=p.parse_args();O=a.output.resolve();O.mkdir(exist_ok=False);R=Path(__file__).resolve().parent;T=O/'tree';T.mkdir()
with tarfile.open(R/'sources/current.tar') as t:t.extractall(T,filter='data')
subprocess.run(['git','init','-q',str(T)],check=True);subprocess.run(['git','-C',str(T),'add','.'],check=True)
rows=[]
commands=[('vectors-normal',[sys.executable,'conformance/mutation-survival-v0/check.py']),('vectors-repeat',[sys.executable,'conformance/mutation-survival-v0/check.py']),('vectors-O',[sys.executable,'-O','conformance/mutation-survival-v0/check.py']),('self-check',['bash','conformance/mutation-survival-v0/self-check',str(O/'self-check.json')])]
for n in ['test_mutation_survival_self_check','test_mutation_survival_cache_precondition','test_mutation_inventory_nonempty','test_self_grading_nonempty','test_wired_tests','test_recompute_repo_allowlist']:
 commands.append((n,[sys.executable,'tools/'+n+'.py']))
for n,c in commands:
 q=subprocess.run(c,cwd=T,capture_output=True,timeout=420);(O/(n+'.log')).write_bytes(q.stdout+q.stderr);rows.append({'case':n,'exit':q.returncode});print(n,q.returncode,flush=True)
# Existing dependency installation reused only in this disposable tree.
deps=Path('/tmp/pr100-independent-20261203/node_modules')
if deps.exists():(T/'node_modules').symlink_to(deps,target_is_directory=True)
q=subprocess.run([sys.executable,'tools/run_conformance.py'],cwd=T,capture_output=True,timeout=240);(O/'full-conformance.log').write_bytes(q.stdout+q.stderr);rows.append({'case':'full-conformance','exit':q.returncode})
(O/'RESULTS.json').write_text(json.dumps(rows,indent=2)+'\n');print(rows)
