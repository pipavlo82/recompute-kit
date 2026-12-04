import argparse,contextlib,hashlib,importlib.util,io,json,re,shutil,subprocess,sys,tarfile
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('output',type=Path);a=p.parse_args();R=Path(__file__).resolve().parent;O=a.output.resolve();O.mkdir(parents=True,exist_ok=False)
def put(n,v):(O/n).write_text(json.dumps(v,indent=2)+'\n')
mods={};trees={}
for ver in ['old','current']:
 d=O/ver;d.mkdir();trees[ver]=d
 with tarfile.open(R/f'sources/pr100-{ver}.tar') as t:t.extractall(d,filter='data')
 subprocess.run(['git','init','-q',str(d)],check=True);subprocess.run(['git','-C',str(d),'add','.'],check=True)
 s=importlib.util.spec_from_file_location('review_'+ver,d/'tools/test_documented_identifiers.py');m=importlib.util.module_from_spec(s);buf=io.StringIO()
 with contextlib.redirect_stdout(buf):s.loader.exec_module(m)
 (O/(ver+'-sweep.log')).write_text(buf.getvalue());mods[ver]=m
H='0x'+'34'*32;bare=H[2:];I='0x'+'56'*32
# Independent boundary oracle over surrounding ASCII hex digits, not regex.
def positions(text):
 out=[];s=text.lower();start=0
 while True:
  i=s.find(bare,start)
  if i<0:return out
  j=i+len(bare)
  if (i==0 or s[i-1] not in '0123456789abcdef') and (j==len(s) or s[j] not in '0123456789abcdef'):out.append(i)
  start=i+1
strings={'full':H,'bare':bare,'uppercase':H.upper(),'prefix-long':H+'ab'*32,'suffix-long':'0x'+'ab'*32+bare,'middle-long':'0xab'+bare+'cd','hex-left':'a'+bare,'hex-right':bare+'f','nonhex-delimited':'tag_'+bare+'_end','multiple':H+' '+H,'long-plus-note':H+'ab'*32+' '+H,'address-short':H[:42]}
tokenrows=[]
for n,t in strings.items():
 pat=re.compile(r'(?<![0-9a-fA-F])'+re.escape(bare)+r'(?![0-9a-fA-F])',re.I);expected=positions(t);actual=[m.start() for m in mods['current']._token(bare).finditer(t)];suggested=[m.start() for m in pat.finditer(t)];tokenrows.append({'case':n,'input':t,'independent_positions':expected,'proposed_positions':suggested,'current_positions':actual,'match':expected==actual==suggested})
put('TOKEN_MATRIX.json',tokenrows)
root=O/'synthetic';(root/'tools').mkdir(parents=True);shutil.copyfile(trees['current']/'tools/run_conformance.py',root/'tools/run_conformance.py')
cases={
 'full-compared':(H,'compare',True,True),
 'prefix-note-Federico':(H+'ab'*32,'compare',True,False),
 'suffix-note':('0x'+'ab'*32+bare,'compare',True,False),
 'middle-note':('0xab'+bare+'cd','compare',True,False),
 'full-uppercase':(H.upper(),'compare',True,True),
 'bare-compared':(bare,'compare',True,True),
 'multiple-exact-other-field':(H,'other-field',True,True),
 'membership-only':(H,'membership',True,True),
 'whole-file-digest':(H,'digest',True,True),
 'unrelated-failure':(H,'unrelated',True,True),
 'other-identifier':(I,'compare',False,False),
 'long-only-no-note':(H+'ab'*32,'no-note',True,False),
}
rows=[]
for n,(compared,kind,oldexp,newexp) in cases.items():
 d=root/'conformance'/n;d.mkdir(parents=True);doc={'vectors':[{'expected_sig':compared,'unused_note':H,'other':I}]}
 if kind=='no-note':del doc['vectors'][0]['unused_note']
 raw=json.dumps(doc,indent=2)+'\n';vf=d/'vectors.json';vf.write_text(raw)
 body='bad = v["expected_sig"] != '+repr(compared)
 if kind=='other-field':body='bad = v["unused_note"] != '+repr(H)
 if kind=='membership':body='bad = '+repr(H)+' not in raw'
 if kind=='digest':body='bad = hashlib.sha256(raw.encode()).hexdigest() != '+repr(hashlib.sha256(raw.encode()).hexdigest())
 if kind=='unrelated':body='if v["unused_note"] != '+repr(H)+':\n    raise RuntimeError("unrelated failure")\nbad = False'
 (d/'check.py').write_text('import json,hashlib,sys\nraw=open("vectors.json").read()\nv=json.loads(raw)["vectors"][0]\n'+body+'\nprint("FAIL" if bad else "OK");sys.exit(1 if bad else 0)\n')
 man={'profile':n.replace('-','_'),'vectors':{'path':'vectors.json','sha256':hashlib.sha256(raw.encode()).hexdigest()},'adapter':{'kind':'stdio','cmd':'python3 check.py','contract':'self_grading'},'runtime':{'commands':['python3']}};(d/'suite.json').write_text(json.dumps(man,indent=2)+'\n')
 for ver,exp in [('old',oldexp),('current',newexp)]:
  m=mods[ver];rc=m._load_runner(root);baseline=rc._run_one(d,man,n);pin,why=m.pinned_by_substitution(H,root,{vf:n});nr,why_nr=m.substitution_refutes(H,root,str(vf.relative_to(root)),n,repin=False)
  rows.append({'case':n,'version':ver,'baseline_ok':baseline.ok,'pinned':pin,'expected_observed':exp,'match':pin==exp,'detail':why,'without_repin':nr,'without_repin_detail':why_nr})
put('RESULTS.json',rows)
# Prove both guards independently: physical reversions of selection vs substitution.
source=(trees['current']/'tools/test_documented_identifiers.py').read_text();prefix=source[:source.index('\nfails = []')];mutants={
 'substring_substitution':('new = _token(bare).sub(lambda mt: mt.group(0).translate(_SHIFT), text)','new = re.sub(re.escape(bare), lambda mt: mt.group(0).translate(_SHIFT), text, flags=re.I)'),
 'substring_selection':('_token(bare).search(f.read_text(encoding="utf-8", errors="replace"))','bare in f.read_text(encoding="utf-8", errors="replace").lower()'),
}
mr=[];(O/'mutants').mkdir()
for n,(x,y) in mutants.items():
 if prefix.count(x)!=1:raise RuntimeError('anchor')
 ns=dict(mods['current'].__dict__);exec(compile(prefix.replace(x,y),n,'exec'),ns);(O/'mutants'/(n+'.py')).write_text(source.replace(x,y))
 checks=[]
 for case in ['full-compared','prefix-note-Federico','long-only-no-note']:
  d=root/'conformance'/case;pin,why=ns['pinned_by_substitution'](H,root,{d/'vectors.json':case});checks.append({'case':case,'pinned':pin,'detail':why})
 # Selection-only reversion may not alter final pins because substitution independently blocks it.
 mr.append({'name':n,'status':'KILLED' if any(c['pinned']!=cases[c['case']][3] for c in checks) else 'SURVIVED','checks':checks,'scope':'end-to-end PINNED output, not just file-selection trace'})
put('MUTATIONS.json',mr)
summary={'token_cases':len(tokenrows),'token_matches':sum(x['match'] for x in tokenrows),'end_to_end_cases':len(rows),'matches':sum(x['match'] and x['baseline_ok'] for x in rows),'accounts_old':{k:len(v) for k,v in mods['old'].accounted.items()},'accounts_current':{k:len(v) for k,v in mods['current'].accounted.items()},'physical_mutations':[{'name':x['name'],'status':x['status']} for x in mr]}
put('SUMMARY.json',summary);print(json.dumps(summary))
