import subprocess,tarfile,json,hashlib,sys
from pathlib import Path
R=Path(__file__).resolve().parent;O=Path(sys.argv[1]);O.mkdir(exist_ok=False);rows=[]
for version in [81,100]:
 d=O/f'pr{version}';d.mkdir()
 with tarfile.open(R/f'sources/pr{version}.tar') as t:t.extractall(d,filter='data')
 subprocess.run(['git','init','-q',str(d)],check=True);subprocess.run(['git','-C',str(d),'add','.'],check=True)
 def run(label):
  q=subprocess.run([sys.executable,str(d/'tools/test_documented_identifiers.py')],capture_output=True,cwd=d,timeout=90);(O/f'{version}-{label}.log').write_bytes(q.stdout+q.stderr);rows.append({'pr':version,'case':label,'exit':q.returncode});print(version,label,q.returncode,flush=True)
 run('healthy')
 vf=d/'conformance/encode-json-utf8-lf-v0/encode-json-utf8-lf-v0.vectors.json';mf=vf.parent/'suite.json'
 with (d/'README.md').open('a') as f:f.write('\nIndependent historical unused identifier: 0x'+'a7'*32+'\n')
 v=json.loads(vf.read_text());v['independent_unused_note']='0x'+'a7'*32;vf.write_text(json.dumps(v,indent=2)+'\n');m=json.loads(mf.read_text());m['vectors']['sha256']=hashlib.sha256(vf.read_bytes()).hexdigest();mf.write_text(json.dumps(m,indent=2)+'\n')
 run('unused-note-repinned')
 (O/f'{version}-modified-vectors.json').write_bytes(vf.read_bytes());(O/f'{version}-modified-manifest.json').write_bytes(mf.read_bytes())
(O/'RESULTS.json').write_text(json.dumps(rows,indent=2)+'\n')
