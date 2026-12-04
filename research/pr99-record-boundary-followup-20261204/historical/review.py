import argparse,hashlib,json,os,runpy,subprocess,sys,tarfile
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('output',type=Path);a=p.parse_args();O=a.output.resolve();O.mkdir(parents=True,exist_ok=False);R=Path(__file__).resolve().parent
def put(n,v):
 p=O/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,indent=2)+'\n')
trees={};mods={}
for name in ['compact','whole','current']:
 d=O/name;d.mkdir()
 with tarfile.open(R/'sources'/f'{name}.tar') as t:t.extractall(d,filter='data')
 trees[name]=d;mods[name]=runpy.run_path(str(d/'bin/recompute-mutation-survival'))
vectors=json.loads((R/'DIGEST_VECTORS.json').read_text());q=subprocess.run(['bun',str(R/'digest.ts'),str(R/'DIGEST_VECTORS.json')],capture_output=True,check=True);(O/'typescript.json').write_bytes(q.stdout);ts={v['id']:v for v in json.loads(q.stdout)};dig=[]
for c in vectors:
 m=c['mutation'];pre=json.dumps({k:m.get(k) for k in ['file','find','replace']},sort_keys=True,ensure_ascii=True).encode();ref=hashlib.sha256(pre).hexdigest()
 row={'id':c['id'],'preimage_hex':pre.hex(),'reference_sha256':ref,'typescript_match':ts[c['id']]['legacy']=={'hex':pre.hex(),'sha256':ref},'implementations':{}}
 for n in mods:
  try:got=mods[n]['mutation_sha256'](m)
  except UnicodeEncodeError:got='UTF8_REJECTION'
  row['implementations'][n]={'digest':got,'legacy_match':got==ref}
 if c['id'].startswith('history/'):
  art=json.loads((R/'historical-digest-artifacts'/c['id'][8:]/'artifact.json').read_text());row['stored']=art['results'][0]['mutation_sha256'];row['historical_match']=row['stored']==ref
 dig.append(row)
put('DIGEST_RESULTS.json',dig)
# Literal ASCII preimage independent of JSON serializer and candidate code.
pre=b'{"file": "mod.py", "find": "n % 2 == 0", "replace": "n % 2 >= 0"}'
put('LITERAL.json',{'preimage_hex':pre.hex(),'sha256':hashlib.sha256(pre).hexdigest(),'expected':'88c2e140ff68b93fcc569cb5a3266b5b98c803107a7e5a5978c318d6e43ccc41'})
W='rule-A';header='import os,sys\nfrom target import x\nn=os.environ.get("RECOMPUTE_KILL_NONCE", "")\nt="RECOMPUTE-KILL:"+n+":"+W\n'
cases={
 'exact':('print(t);sys.exit(1)','KILLED','KILLED','KILLED'),
 'plain-python':('raise AssertionError(t)','KILLED','KILLED','KILLED'),
 'pytest-frame':('print("E       AssertionError: "+t);sys.exit(1)','KILLED','CRASHED','KILLED'),
 'unittest-frame':('print("AssertionError: True is not false : "+t);sys.exit(1)','KILLED','CRASHED','KILLED'),
 'tab-frame':('print("frame\\t"+t);sys.exit(1)','KILLED','CRASHED','KILLED'),
 'witness-prefix':('print(t+"-longer");sys.exit(1)','KILLED','CRASHED','CRASHED'),
 'glued-prefix':('print("NOT-"+t);sys.exit(1)','KILLED','CRASHED','CRASHED'),
 'colon-glued':('print("x:"+t);sys.exit(1)','KILLED','CRASHED','CRASHED'),
 'trailing-text':('print(t+" extra");sys.exit(1)','KILLED','CRASHED','CRASHED'),
 'trailing-space':('print(t+" ");sys.exit(1)','KILLED','CRASHED','CRASHED'),
 'trailing-tab':('print(t+"\\t");sys.exit(1)','KILLED','CRASHED','CRASHED'),
 'split-stream':('sys.stdout.write(t[:-1]);sys.stderr.write(t[-1:]);sys.exit(1)','KILLED','CRASHED','CRASHED'),
 'wrong-nonce':('print("RECOMPUTE-KILL:wrong:"+W);sys.exit(1)','CRASHED','CRASHED','CRASHED'),
 'absent-nonce':('print("RECOMPUTE-KILL::"+W);sys.exit(1)','CRASHED','CRASHED','CRASHED'),
 'stale-nonce':('print("RECOMPUTE-KILL:0123456789abcdef0123456789abcdef:"+W);sys.exit(1)','CRASHED','CRASHED','CRASHED'),
 'embedded_in_log':('print("log: "+t);sys.exit(1)','KILLED','CRASHED','KILLED'),
 'log-midline':('print("log: "+t+" end");sys.exit(1)','KILLED','CRASHED','CRASHED'),
 'unrelated-exception-tail':('raise RuntimeError("unrelated log: "+t)','KILLED','CRASHED','KILLED'),
 'stdout-token-unrelated-stderr':('print(t);raise RuntimeError("unrelated")','KILLED','KILLED','KILLED'),
 'exit-zero-token':('print(t);sys.exit(0)','SURVIVED','SURVIVED','SURVIVED'),
 'witness-LF':('print(t);sys.exit(1)','KILLED','UNVERIFIABLE','UNVERIFIABLE'),
 'witness-CR':('print(t);sys.exit(1)','CRASHED','UNVERIFIABLE','UNVERIFIABLE'),
 'record-CRLF':('sys.stdout.buffer.write((t+"\\r\\n").encode());sys.exit(1)','KILLED','KILLED','KILLED'),
 'bare-CR-midline':('sys.stdout.buffer.write((t+"\\rtrailing").encode());sys.exit(1)','KILLED','KILLED','KILLED'),
 'multiple-CR':('sys.stdout.buffer.write((t+"\\r\\r\\n").encode());sys.exit(1)','KILLED','KILLED','KILLED'),
 'actual-pytest':('', 'KILLED','CRASHED','KILLED'),
 'actual-unittest':('', 'KILLED','CRASHED','KILLED'),
}
def run_case(ver,name,mode='normal',tool=None,label=None):
 body,*expected=cases[name];witness=W+('\nB' if name=='witness-LF' else '\rB' if name=='witness-CR' else '')
 d=O/'controls'/f'{label or ver}-{mode}-{name}';w=d/'fixture';w.mkdir(parents=True)
 (w/'target.py').write_text('x = 1\n');cmd=sys.executable+' -B check.py'
 prefix='W='+repr(witness)+'\n'+header
 code=prefix+'if x==2:\n '+body.replace('\n','\n ')+'\n'
 if name=='actual-pytest':
  code=prefix+'def test_rule():\n assert x==1, t\n';cmd=sys.executable+' -m pytest -q check.py'
 if name=='actual-unittest':
  code=prefix+'import unittest\nclass TestRule(unittest.TestCase):\n def test_rule(self):\n  self.assertFalse(x==2,t)\nif __name__=="__main__":unittest.main()\n'
 (w/'check.py').write_text(code);inv=[{'file':'target.py','find':'x = 1','replace':'x = 2','class':'guard','label':name,'kill_witness':witness}];(d/'mutations.json').write_text(json.dumps(inv)+'\n')
 q=subprocess.run([sys.executable,*(['-O'] if mode=='optimized' else []),str(tool or trees[ver]/'bin/recompute-mutation-survival'),'--dir',str(w),'--test-cmd',cmd,'--mutations',str(d/'mutations.json'),'--out',str(d/'artifact.json')],capture_output=True,timeout=40)
 (d/'stdout.txt').write_bytes(q.stdout);(d/'stderr.txt').write_bytes(q.stderr)
 art=json.loads((d/'artifact.json').read_text());actual=art['results'][0]['verdict'] if art['results'] else art['status'];exp=expected[['compact','whole','current'].index(ver)]
 return {'version':ver,'case':name,'mode':mode,'actual':actual,'expected':exp,'exit':q.returncode,'match':actual==exp and q.returncode=={'KILLED':0,'CRASHED':2,'SURVIVED':1,'UNVERIFIABLE':2}[exp]}
rows=[]
for ver in trees:
 for mode in ['normal','repeat','optimized']:
  for name in cases:rows.append(run_case(ver,name,mode))
put('TOKEN_RESULTS.json',rows)
# Literal normative LF / one-CR parser oracle; independent of candidate parser.
token='RECOMPUTE-KILL:n:rule-A'
def oracle(s):
 for line in s.split('\n'):
  if line.endswith('\r'):line=line[:-1]
  if line==token or line.endswith(' '+token) or line.endswith('\t'+token):return True
 return False
direct=[]
for text in [token,token+'\r',token+'\r\r',token+'\rtrailing','log: '+token,token+' ',token+'\n',token+'\v']:
 direct.append({'input':text,'normative_LF_one_CR':oracle(text),'current':mods['current']['attributed_kill'](text,token)})
put('RECORD_BOUNDARIES.json',direct)
source=(trees['current']/'bin/recompute-mutation-survival').read_text();mutations={
 'substring':('elif token and attributed_kill(out, token):','elif token and token in out:','witness-prefix'),
 'no-stream-separator':('(r.stdout or "") + "\\n" + (r.stderr or "")','(r.stdout or "") + (r.stderr or "")','split-stream'),
 'exact-line-only':('line == token or (line.endswith(token) and line[:-len(token)][-1:] in KILL_FRAME_SEPS)','line == token','actual-unittest'),
 'hyphen-boundary':('KILL_FRAME_SEPS = (" ", "\\t")','KILL_FRAME_SEPS = (" ", "\\t", "-")','glued-prefix'),
 'multiline-precondition-removed':('if witness and ("\\n" in witness or "\\r" in witness):','if False:','witness-LF'),
 'any-failure':('elif token and attributed_kill(out, token):','elif rc != 0:','wrong-nonce'),
 'exit-zero-token-kills':('if rc == 0:','if rc == 0 and not attributed_kill(out, token):','exit-zero-token'),
}
mr=[]
for n,(before,after,case) in mutations.items():
 if source.count(before)!=1:raise RuntimeError('mutation anchor '+n)
 f=O/'mutants'/n;f.parent.mkdir(exist_ok=True);f.write_text(source.replace(before,after))
 try:
  r=run_case('current',case,tool=f,label=n);mr.append({'name':n,'status':'KILLED' if not r['match'] else 'SURVIVED','observation':r,'harness_error':False})
 except Exception as e:mr.append({'name':n,'status':'ERROR_NOT_KILL','error':str(e)})
put('MUTATIONS.json',mr)
put('SUMMARY.json',{'digests':len(dig),'cross_language_match':sum(x['typescript_match'] for x in dig),'legacy_current_match':sum(x['implementations']['current']['legacy_match'] for x in dig),'historical_current_match':sum(x.get('historical_match',False) and x['implementations']['current']['legacy_match'] for x in dig),'token_observations':len(rows),'token_matches':sum(x['match'] for x in rows),'mismatches':[x for x in rows if not x['match']],'mutations':mr})
print((O/'SUMMARY.json').read_text())
