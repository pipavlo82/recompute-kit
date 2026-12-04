import argparse,hashlib,json,subprocess,sys
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('output',type=Path);p.add_argument('--native',action='store_true');a=p.parse_args();R=Path(__file__).resolve().parent;O=a.output.resolve();O.mkdir(exist_ok=False)
for n,h in json.loads((R/'MANIFEST.json').read_text()).items():
 if hashlib.sha256((R/n).read_bytes()).hexdigest()!=h:raise RuntimeError('hash mismatch '+n)
rows=[]
for script,label in [('review.py','review'),('record_probe.py','records'),('historical_campaign.py','history'),('corpus_negatives.py','corpus-negatives')]+([('native.py','native')] if a.native else []):
 q=subprocess.run([sys.executable,str(R/script),str(O/label)],capture_output=True,timeout=900)
 (O/(label+'.log')).write_bytes(q.stdout+q.stderr)
 if q.returncode:raise RuntimeError(label+' failed; retained log')
 rows.append({'case':label,'exit':q.returncode})
for path in ['review/DIGEST_RESULTS.json','review/TOKEN_RESULTS.json','review/MUTATIONS.json','review/RECORD_BOUNDARIES.json','records/RESULTS.json','history/SUMMARY.json','history/REUSE.json','corpus-negatives/RESULTS.json']:
 got=json.loads((O/path).read_text());want=json.loads((R/'results'/path).read_text())
 if got!=want:raise RuntimeError('result changed '+path)
if a.native:
 if json.loads((O/'native/RESULTS.json').read_text())!=json.loads((R/'results/native/RESULTS.json').read_text()):raise RuntimeError('native result changed; inspect logs and dependency availability')
(O/'REPLAY_RESULT.json').write_text(json.dumps({'status':'MATCH','runs':rows,'scope':'Exact structured replay including known CR mismatches; MATCH is not normative conformance. Native optional; Docker SDK probe separate.'},indent=2)+'\n')
print('MATCH (known CR record discrepancies preserved; verdict remains ITERATE)')
