import argparse,ast,hashlib,json,runpy,subprocess,sys,tarfile
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('output',type=Path);p.add_argument('--bun',default='bun');p.add_argument('--current-archive',default='pr99-current.tar');a=p.parse_args();R=Path(__file__).resolve().parent;O=a.output.resolve();O.mkdir(parents=True,exist_ok=False)
def put(n,v):(O/n).write_text(json.dumps(v,ensure_ascii=True,indent=2)+'\n')
snap={}
for ver in ['old','current']:
 d=O/ver;d.mkdir()
 with tarfile.open(R/'sources'/(a.current_archive if ver=='current' else 'pr99-old.tar')) as t:t.extractall(d,filter='data')
 src=(d/'bin/recompute-mutation-survival').read_text();ns=runpy.run_path(str(d/'bin/recompute-mutation-survival'))
 tree=ast.parse(src);expr=next(v for n in ast.walk(tree) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='row' for t in n.targets) and isinstance(n.value,ast.Dict) for k,v in zip(n.value.keys,n.value.values) if isinstance(k,ast.Constant) and k.value=='mutation_sha256')
 snap[ver]=(ns,compile(ast.Expression(expr),ver,'eval'))
values=[('ascii','target.py','x = 1','x = 2'),('unicode','шлях/😀.py','café','cafe\u0301'),('quotes','a"b.py','a\\b','/path/'),('controls','tab\t.py','\b\f\n\r\t\x00\x1f','\x7f'),('separators','x.py','\u2028','\u2029'),('bom','\ufeffname.py','before','after\n'),('normalization','a.py','é','e\u0301'),('literal-escape','a.py','\\u00e9','é'),('surrogate-high','a.py','\ud800','x'),('surrogate-low','a.py','\udfff','x'),('nonbmp','𐀀.py','😀','🧪')]
vectors=[{'id':n,'mutation':{'replace':r,'irrelevant':'ignored','find':f,'file':file}} for n,file,f,r in values]
vectors += [{'id':'empty','mutation':{'file':'','find':'','replace':''}}, {'id':'absent-fields-not-admitted-mutation','mutation':{}}]
historical=[]
for d in sorted((R/'historical-digest-artifacts').iterdir()):
 m=json.loads((d/'mutations.json').read_bytes())[0];art=json.loads((d/'artifact.json').read_bytes());stored=art['results'][0]['mutation_sha256'];vectors.append({'id':'history/'+d.name,'mutation':m});historical.append({'id':'history/'+d.name,'stored':stored})
put('VECTORS.json',vectors)
q=subprocess.run([a.bun,str(R/'digest.ts'),str(O/'VECTORS.json')],capture_output=True,timeout=30);(O/'typescript.stdout.json').write_bytes(q.stdout);(O/'typescript.stderr.txt').write_bytes(q.stderr)
if q.returncode:raise RuntimeError('TypeScript failed')
ts={x['id']:x for x in json.loads(q.stdout)};rows=[]
for c in vectors:
 m=c['mutation'];row={'id':c['id']}
 for name,legacy,ver in [('legacy',True,'old'),('compact',False,'current')]:
  try:
   obj={k:m.get(k) for k in ['file','find','replace']};pre=json.dumps(obj,sort_keys=True,ensure_ascii=legacy,**({} if legacy else {'separators':(',',':')})).encode('utf8')
   ref={'hex':pre.hex(),'sha256':hashlib.sha256(pre).hexdigest()};got=eval(snap[ver][1],dict(snap[ver][0],m=m))
   if got!=ref['sha256']:raise RuntimeError('Actual implementation differs')
  except UnicodeEncodeError:ref={'error':'invalid_unicode_or_domain'}
  row[name]=ref;row[name+'_typescript_match']=ref==ts[c['id']][name]
 rows.append(row)
for h in historical:
 r=next(x for x in rows if x['id']==h['id']);h['legacy_matches']=h['stored']==r['legacy']['sha256'];h['current_matches']=h['stored']==r['compact']['sha256']
put('RESULTS.json',rows);put('HISTORICAL_IDENTITIES.json',historical)
# Explicit alternative preimages show why "JSON over the three fields" is insufficient.
m=vectors[0]['mutation'];obj={k:m[k] for k in ['file','find','replace']};variants={'legacy':json.dumps(obj,sort_keys=True),'compact':json.dumps(obj,sort_keys=True,separators=(',',':'),ensure_ascii=False),'reversed':json.dumps(dict(reversed(list(obj.items())))),'newline':json.dumps(obj,sort_keys=True)+'\n','BOM':'\ufeff'+json.dumps(obj,sort_keys=True)}
put('ALTERNATIVE_PREIMAGES.json',{n:{'text':s,'hex':s.encode().hex(),'sha256':hashlib.sha256(s.encode()).hexdigest()} for n,s in variants.items()})
summary={'vectors':len(rows),'cross_language_matches':sum(x['legacy_typescript_match'] and x['compact_typescript_match'] for x in rows),'historical_rows':len(historical),'historical_old_match':sum(x['legacy_matches'] for x in historical),'historical_current_match':sum(x['current_matches'] for x in historical),'surrogate_inputs':'legacy hashes escaped units; current Python strict UTF8 rejects; not admitted filesystem mutation guarantees'}
put('SUMMARY.json',summary);print(json.dumps(summary))
