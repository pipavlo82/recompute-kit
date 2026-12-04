import json,subprocess,tarfile,sys,argparse,hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('output',type=Path);a=p.parse_args();O=a.output;O.mkdir(exist_ok=False);R=Path(__file__).resolve().parent;rows=[]
for ver in ['compact','whole']:
 d=O/ver;d.mkdir()
 with tarfile.open(R/'sources/current.tar') as t:t.extractall(d,filter='data')
 with tarfile.open(R/'sources'/f'{ver}.tar') as t:(d/'bin/recompute-mutation-survival').write_bytes(t.extractfile('bin/recompute-mutation-survival').read())
 q=subprocess.run([sys.executable,str(d/'conformance/mutation-survival-v0/check.py')],capture_output=True,timeout=90);(O/(ver+'.log')).write_bytes(q.stdout+q.stderr);rows.append({'tool_version':ver,'corpus':'current16','exit':q.returncode,'failed_lines':[x for x in q.stdout.decode().splitlines() if x.startswith('FAIL')]})
(O/'RESULTS.json').write_text(json.dumps(rows,indent=2)+'\n');print(rows)
