import os
from pathlib import Path
import subprocess,json,hashlib
R=Path(__file__).resolve().parent;L=Path(os.environ.get('CHUGGIE_REVIEW_ROOT','/tmp/chuggie-four-pr-review-20261203'));base=(L/'rebase89/mcp/server.py').read_text();tag='recompute-local-chuggie89:'+json.loads((R/'REBASE89.json').read_bytes())['head'][:12]
variants={'healthy':None,'register_repo_tool':('def recompute_repo(', '@mcp.tool()\ndef recompute_repo('),'skip_command_grammar':('return _test_cmd_problem(runner, cmd[len(runner):].split())','return None'),'skip_internal_host_gate':('if _host_is_internal(host):','if False:')};rows=[]
for name,change in variants.items():
 d=L/'mcp-mutants'/name;d.mkdir(parents=True,exist_ok=True);p=d/'server.py'
 if change and base.count(change[0])!=1:raise RuntimeError(name)
 p.write_text(base if change is None else base.replace(*change))
 out=subprocess.run(['docker','run','--rm','--network','none','-i','--mount',f'type=bind,src={p},dst=/app/mcp/server.py,readonly','--entrypoint','python',tag,'-'],input=(R/'mcp_probe.py').read_bytes(),capture_output=True,timeout=60)
 (R/'logs'/f'mcp-{name}.log').write_bytes(out.stdout+out.stderr)
 res=json.loads(out.stdout) if out.returncode==0 else {'error':'runtime error'}
 status='CRASH' if out.returncode else 'PASS' if name=='healthy' and res['failed']==0 else 'KILLED' if res['failed']>0 else 'SURVIVED'
 dest=R/'independent/mcp-mutants';dest.mkdir(exist_ok=True);(dest/f'{name}.py').write_bytes(p.read_bytes());(dest/f'{name}.json').write_text(json.dumps(res,indent=2)+'\n')
 rows.append({'name':name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'exit':out.returncode,'status':status,'failed_controls':res.get('failed')});print(rows[-1],flush=True)
(R/'MCP_MUTATIONS.json').write_text(json.dumps(rows,indent=2)+'\n')
