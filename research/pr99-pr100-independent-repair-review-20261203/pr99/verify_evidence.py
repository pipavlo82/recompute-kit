import hashlib,json
from pathlib import Path
r=Path(__file__).resolve().parent
m=json.loads((r/'MANIFEST.json').read_bytes())
for n,h in m.items():
 if hashlib.sha256((r/n).read_bytes()).hexdigest()!=h:raise SystemExit('MISMATCH '+n)
print('PASS',len(m),'payload hashes')
