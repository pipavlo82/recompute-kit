import subprocess,json,os,sys
from pathlib import Path
L=Path('/tmp/pr100-independent-20261203');O=Path(sys.argv[1]);O.mkdir(exist_ok=False)
env=os.environ.copy();env['PATH']='/home/msi/.foundry/bin:'+env['PATH']
suite=L/'conformance/communication-chain-v0'
q=subprocess.run(['bun','gate.ts','--grade'],cwd=suite,input=(suite/'communication-chain-v0.vectors.json').read_bytes(),capture_output=True,env=env,timeout=45)
(O/'stdout.txt').write_bytes(q.stdout);(O/'stderr.txt').write_bytes(q.stderr)
(O/'RESULT.json').write_text(json.dumps({'exit':q.returncode,'stdin_sha256':__import__('hashlib').sha256((suite/'communication-chain-v0.vectors.json').read_bytes()).hexdigest()},indent=2)+'\n')
print(q.returncode,q.stderr.decode()[-2000:])
