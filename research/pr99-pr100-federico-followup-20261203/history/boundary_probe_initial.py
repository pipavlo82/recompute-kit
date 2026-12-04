from pathlib import Path
import subprocess,json,sys,contextlib,io,importlib.util
R=Path(__file__).resolve().parent;O=Path(sys.argv[1]);O.mkdir(exist_ok=False)
source=Path('/tmp/followup-tokens-20261203/current/tools/test_documented_identifiers.py')
s=importlib.util.spec_from_file_location('aux_current',source);m=importlib.util.module_from_spec(s)
with contextlib.redirect_stdout(io.StringIO()):s.loader.exec_module(m)
bare='34'*32;pat=m._token(bare);bad=[]
for i in range(256):
 for j in range(256):
  left,right=chr(i),chr(j);text=left+bare+right
  expected=left.lower() not in '0123456789abcdef' and right.lower() not in '0123456789abcdef'
  actual=bool(pat.search(text))
  if actual!=expected:bad.append([i,j,expected,actual])
src=source.read_text();prefix=src[:src.index('\nfails = []')];records=[]
for name,code in [('healthy',prefix),('selection-reverted',prefix.replace('_token(bare).search(f.read_text(encoding="utf-8", errors="replace"))','bare in f.read_text(encoding="utf-8", errors="replace").lower()'))]:
 ns=dict(m.__dict__);exec(compile(code,name,'exec'),ns);calls=[]
 def sentinel(*args,**kwargs):calls.append('called');return False,'selection probe only; no runner execution'
 ns['substitution_refutes']=sentinel
 root=Path('/tmp/followup-tokens-20261203/synthetic');vf=root/'conformance/long-only-no-note/vectors.json'
 result=ns['pinned_by_substitution']('0x'+bare,root,{vf:'long-only-no-note'});records.append({'variant':name,'downstream_calls':len(calls),'final_pin':result[0]})
(O/'BOUNDARIES.json').write_text(json.dumps({'ASCII_Latin1_surrounding_pairs':65536,'mismatches':bad,'component_selection_trace':records,'scope':'regex boundary property and isolated selection trace, not65536 checker executions'},indent=2)+'\n')
q=subprocess.run([sys.executable,'/tmp/followup-digest-20261203/current/conformance/mutation-survival-v0/check.py'],capture_output=True);(O/'current99-check.log').write_bytes(q.stdout+q.stderr)
(O/'NATIVE.json').write_text(json.dumps({'current99_check_exit':q.returncode,'python':sys.version},indent=2)+'\n');print('boundaries',len(bad),'native',q.returncode)
