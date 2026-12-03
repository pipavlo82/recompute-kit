import hashlib, json, zipfile
from pathlib import Path
R=Path(__file__).resolve().parent
for line in (R/'SHA256SUMS').read_text().splitlines():
 h,n=line.split('  ',1)
 assert hashlib.sha256((R/n).read_bytes()).hexdigest()==h,n
z=R/'CHUGGIE_FOUR_PR_INDEPENDENT_REVIEW.zip'
assert hashlib.sha256(z.read_bytes()).hexdigest()=='ae7ada2cf29c87349c277d6ab7cd0d1cf4033a05874fa53ef53b4b9f6a821b34'
with zipfile.ZipFile(z) as archive:
 m=json.loads(archive.read('MANIFEST.json'))
 assert len(m)==444
 for n in archive.namelist():
  assert archive.read(n)==(R/n).read_bytes(),n
 for n,h in m.items():
  assert hashlib.sha256((R/n).read_bytes()).hexdigest()==h,n
print('PASS: publication manifest, 444 original hashes, and exact archive/extracted identity')
