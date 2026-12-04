import argparse,hashlib,json,subprocess,sys,zipfile
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('output',type=Path);a=p.parse_args();O=a.output.resolve();O.mkdir(exist_ok=False);R=Path(__file__).resolve().parent
for n,h in json.loads((R/'MANIFEST.json').read_text()).items():
 if hashlib.sha256((R/n).read_bytes()).hexdigest()!=h:raise RuntimeError('hash mismatch '+n)
with zipfile.ZipFile(R/'historical/PR99_FOLLOWUP_20261204_EVIDENCE.zip') as z:
 for n,h in json.loads((R/'historical/MANIFEST.json').read_text()).items():
  if hashlib.sha256(z.read(n)).hexdigest()!=h:raise RuntimeError('historical archive mismatch '+n)
commands=[('historical',[sys.executable,str(R/'historical/replay.py'),str(O/'historical')]),('repair',[sys.executable,str(R/'repair_campaign.py'),str(O/'repair')]),('candidate',[sys.executable,str(R/'candidate_regressions.py'),str(O/'candidate'),str(O/'repair/candidate.py')])]
for name,cmd in commands:
 q=subprocess.run(cmd,capture_output=True,timeout=900);(O/(name+'.log')).write_bytes(q.stdout+q.stderr)
 if q.returncode:raise RuntimeError(name+' replay failed; see log')
for n in ['SUMMARY.json','COMPATIBILITY.json','RAW_LAYER_COUNTEREXAMPLES.json','DIRECT_RECORDS.json','REPAIR_MUTATIONS.json','DIGEST_UNCHANGED.json']:
 if json.loads((O/'repair'/n).read_text())!=json.loads((R/'repair-results'/n).read_text()):raise RuntimeError('repair mismatch '+n)
if json.loads((O/'candidate/SUMMARY.json').read_text())!=json.loads((R/'candidate-results/SUMMARY.json').read_text()):raise RuntimeError('candidate historical mismatch')
(O/'RESULT.json').write_text(json.dumps({'status':'MATCH','reviewed_head':'9fa9f99f2890b0dcdcb8a73fe9822b4b2bf91e50','upstream_verdict':'ITERATE','candidate_scope':'54/54 framing controls,55digest,153historical,16native; run attribution only'},indent=2)+'\n')
print('MATCH: historical evidence and isolated repair; upstream verdict remains ITERATE')
