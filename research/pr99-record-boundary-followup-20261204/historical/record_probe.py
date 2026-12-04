"""Minimal raw-output versus normative LF/one-CR counterexamples; no code repair."""
import argparse,json,runpy,shlex,subprocess,sys,tarfile,hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('output',type=Path);a=p.parse_args();O=a.output.resolve();O.mkdir(exist_ok=False);R=Path(__file__).resolve().parent;T=O/'tree';T.mkdir()
with tarfile.open(R/'sources/current.tar') as t:t.extractall(T,filter='data')
m=runpy.run_path(str(T/'bin/recompute-mutation-survival'));token='RECOMPUTE-KILL:nonce:rule-A'
def oracle(raw):
 for line in raw.split(b'\n'):
  if line.endswith(b'\r'):line=line[:-1]
  t=token.encode()
  if line==t or line.endswith(b' '+t) or line.endswith(b'\t'+t):return True
 return False
rows=[]
for name,tail in [('LF',b'\n'),('CRLF',b'\r\n'),('bare-CR-followed-by-text',b'\rtrailing'),('two-CR-LF',b'\r\r\n'),('space-LF',b' \n')]:
 raw=token.encode()+tail;cmd=shlex.quote(sys.executable)+' -c '+shlex.quote('import sys;sys.stdout.buffer.write('+repr(raw)+');sys.exit(1)')
 q=subprocess.run(cmd,shell=True,capture_output=True);rc,out=m['run'](cmd,str(T),'nonce');actual=m['attributed_kill'](out,token)
 rows.append({'case':name,'raw_stdout_hex':q.stdout.hex(),'raw_exit':q.returncode,'captured_text_repr':repr(out),'normative_raw_record_accept':oracle(raw),'actual_accept':actual,'match':oracle(raw)==actual})
(O/'RESULTS.json').write_text(json.dumps(rows,indent=2)+'\n')
print(json.dumps(rows,indent=2))
