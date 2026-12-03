import os,re,json,subprocess,shutil
from pathlib import Path
R=Path(__file__).resolve().parent;L=Path(os.environ.get('CHUGGIE_REVIEW_ROOT','/tmp/chuggie-four-pr-review-20261203'));rows=[]
for label in ['pr89','rebase89']:
 p=L/label;docker=(p/'Dockerfile').read_text();ci=(p/'.github/workflows/conformance.yml').read_text();uses=[]
 for f in (p/'.github/workflows').glob('*.yml'):uses+=re.findall(r'^\s*-?\s*uses:\s*([^\s#]+)',f.read_text(),re.MULTILINE)
 checks={'action_refs_pinned':all(re.search(r'@[0-9a-f]{40}$',x) for x in uses),'bun_ci_1_4_4':bool(re.search(r'bun-version:\s*1\.4\.4',ci)),'bun_image_1_4_4':'bun-v1.4.4' in docker,'frozen_install':'bun install --frozen-lockfile' in ci,'lock_present':(p/'bun.lock').is_file(),'uid10001':'--uid 10001 app' in docker and 'USER app' in docker,'python_pins':all(x in docker for x in ['mcp==1.30.0','opentimestamps-client==0.8.0','pycryptodome==4.5.0']),'npm_lock_ignored':'package-lock.json' in (p/'.gitignore').read_text()}
 rows.append({'tree':label,'checks':checks,'action_count':len(uses),'action_refs':uses})
for name,frozen in [('frozen-drift',True),('removed-frozen-guard',False)]:
 d=L/'lock-controls'/name;d.mkdir(parents=True,exist_ok=True)
 for n in ['package.json','bun.lock']:shutil.copyfile(L/'rebase89'/n,d/n)
 data=json.loads((d/'package.json').read_bytes());data['dependencies']['ethers']='6.16.0';(d/'package.json').write_text(json.dumps(data)+'\n')
 cmd=[str(L/'runtime/bun'),'install','--ignore-scripts']+(['--frozen-lockfile'] if frozen else [])
 q=subprocess.run(cmd,cwd=d,capture_output=True,timeout=120);(R/'logs'/f'lock-{name}.log').write_bytes(q.stdout+q.stderr)
 rows.append({'case':name,'exit':q.returncode,'expected':'REJECT_LOCK_DRIFT' if frozen else 'ALLOW_DRIFT_AFTER_GUARD_REMOVAL','control_pass':q.returncode!=0 if frozen else q.returncode==0,'scope':'install configuration control, not semantic mutant kill'})
(R/'LOCK_CONTROLS.json').write_text(json.dumps(rows,indent=2)+'\n');print(json.dumps(rows,indent=2))
