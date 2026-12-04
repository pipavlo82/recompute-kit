"""Offline core replay. Needs Python, git, rfc8785, and Bun on PATH."""
import argparse,hashlib,json,os,subprocess,sys
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('output',type=Path);a=p.parse_args()
R=Path(__file__).resolve().parent;O=a.output.resolve();O.mkdir(exist_ok=False,parents=True)
for n,h in json.loads((R/'MANIFEST.json').read_text()).items():
 if hashlib.sha256((R/n).read_bytes()).hexdigest()!=h:raise RuntimeError('hash mismatch: '+n)
rows=[]
for mode in ['normal','repeat','optimized']:
 flags=['-O'] if mode=='optimized' else []
 target=O/('tokens-'+mode)
 q=subprocess.run([sys.executable,*flags,str(R/'tokens.py'),str(target)],capture_output=True)
 (O/(mode+'.log')).write_bytes(q.stdout+q.stderr)
 if q.returncode:raise RuntimeError('token replay failed: '+mode)
 s=json.loads((target/'SUMMARY.json').read_text())
 if (s['matches'],s['token_matches'])!=(24,12):raise RuntimeError(s)
 if [v['status'] for v in s['physical_mutations']]!=['KILLED','SURVIVED']:raise RuntimeError(s)
 rows.append({'mode':mode,'summary':s})
 if mode!='repeat':
  env=dict(os.environ,PR100_ROOT=str(target/'current'));c=O/('campaign-'+mode)
  q=subprocess.run([sys.executable,*flags,str(R/'campaign.py'),str(c)],env=env,capture_output=True)
  (O/('campaign-'+mode+'.log')).write_bytes(q.stdout+q.stderr)
  if q.returncode:raise RuntimeError('campaign failed')
  cs=json.loads((c/'SUMMARY.json').read_text())
  if (cs['matches'],cs['mutation_kills'])!=(9,5):raise RuntimeError(cs)
q=subprocess.run([sys.executable,str(R/'historical.py'),str(O/'history')],capture_output=True)
(O/'history.log').write_bytes(q.stdout+q.stderr)
if q.returncode:raise RuntimeError('historical replay failed')
history=json.loads((O/'history/RESULTS.json').read_text())
if [x['exit'] for x in history]!=[0,0,0,1]:raise RuntimeError(history)
text=(O/'history/100-unused-note-repinned.log').read_text()
if 'substitution control does not show' not in text:raise RuntimeError('wrong rejection cause')
(O/'REPLAY_RESULT.json').write_text(json.dumps({'status':'MATCH','runs':rows,'historical':history},indent=2)+'\n')
print('MATCH: core replay; full native suite/MCP/live exploration are separate recorded checks')
