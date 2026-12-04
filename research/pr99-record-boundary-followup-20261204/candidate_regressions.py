import argparse,io,json,shutil,subprocess,sys,tarfile
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('output',type=Path);p.add_argument('candidate',type=Path);a=p.parse_args();O=a.output.resolve();O.mkdir(exist_ok=False);R=Path(__file__).resolve().parent;H=R/'historical';S=O/'stage';(S/'sources').mkdir(parents=True)
shutil.copyfile(H/'historical_campaign.py',S/'historical_campaign.py')
for n in ['pr17.tar','pr70.tar']:shutil.copyfile(H/'sources'/n,S/'sources'/n)
candidate=a.candidate.read_bytes()
with tarfile.open(H/'sources/current.tar') as src,tarfile.open(S/'sources/pr99.tar','w') as dst:
 for m in src.getmembers():
  if not m.isfile():dst.addfile(m);continue
  b=candidate if m.name=='bin/recompute-mutation-survival' else src.extractfile(m).read();m.size=len(b);dst.addfile(m,io.BytesIO(b))
q=subprocess.run([sys.executable,str(S/'historical_campaign.py'),str(O/'history')],capture_output=True,timeout=300);(O/'history.log').write_bytes(q.stdout+q.stderr)
if q.returncode:raise RuntimeError('candidate history harness error')
summary=json.loads((O/'history/SUMMARY.json').read_text())
if summary['matches']!=153 or not summary['concurrent_match'] or not summary['concurrent_nonce_unique']:raise RuntimeError(summary)
tree=O/'history/pr99'
q=subprocess.run([sys.executable,str(tree/'conformance/mutation-survival-v0/check.py')],capture_output=True,timeout=90);(O/'candidate-vectors.log').write_bytes(q.stdout+q.stderr)
if q.returncode:raise RuntimeError('candidate vectors fail')
(O/'SUMMARY.json').write_text(json.dumps({'historical':summary,'current_vectors_exit':q.returncode,'candidate_sha256':__import__('hashlib').sha256(candidate).hexdigest()},indent=2)+'\n')
print('candidate historical153, concurrency, physical regressions, native16 MATCH')
