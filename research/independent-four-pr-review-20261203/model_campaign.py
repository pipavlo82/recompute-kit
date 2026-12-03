"""Repeat independent oracle against physically saved candidate mutants."""
import ast,sys,json,hashlib,importlib.util,itertools
from pathlib import Path
R=Path(__file__).resolve().parent
tree=ast.parse((R/'independent.py').read_text());functions=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in ['oracle','evaluate','load']]
pre=['baseline_green','applied_once','same_subject','observed_semantically','adapter_admitted','completed'];allnames=pre+['unrelated_failure','intended_assertion_failed','suite_green']
exec(compile(ast.Module(functions,[]),'independent oracle','exec'))
rows=[]
for name,p in [('healthy',R/'chuggie-original/candidate.py')]+[(p.stem,p) for p in sorted((R/'independent/mutants').glob('*.py'))]:
 data=evaluate(load(p));rows.append({'name':name,'source_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'cases':data['total'],'mismatches':len(data['mismatches']),'status':'PASS' if name=='healthy' and not data['mismatches'] else 'KILLED' if data['mismatches'] else 'SURVIVED'})
out=Path(sys.argv[1]);out.write_text(json.dumps(rows,indent=2)+'\n');print(json.dumps(rows))
