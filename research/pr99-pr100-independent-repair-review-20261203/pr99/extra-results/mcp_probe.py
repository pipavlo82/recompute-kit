"""Actual SDK import and controlled calls; all subprocess execution replaced by a recorder."""
import importlib.util,sys,json,asyncio,socket
sys.path.insert(0,'/review/mcp')
s=importlib.util.spec_from_file_location('reviewed_server','/review/mcp/server.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
names=[t.name for t in asyncio.run(m.mcp.list_tools())];rows=[{'case':'repo-not-registered','pass':'recompute_repo' not in names,'registered':names}]
calls=[]
def fake_run(*a,**kw):calls.append(a);return 0,'@ '+'a'*40,''
m._run=fake_run
socket.getaddrinfo=lambda host,port:[(socket.AF_INET,socket.SOCK_STREAM,6,'',('8.8.8.8',0))]
for cmd in ['pytest -p injected','make test --eval=x','node --test --import=x','forge test; echo marker','go test -exec=x']:
 calls.clear();r=m.recompute_repo('https://github.com/example/repo','main',cmd);rows.append({'case':cmd,'pass':r['pass'] is False and not calls,'result':r,'calls':calls.copy()})
for address in ['127.0.0.1','169.254.169.254','::1','10.0.0.1']:
 socket.getaddrinfo=lambda host,port,address=address:[(socket.AF_INET,socket.SOCK_STREAM,6,'',(address,0))]
 calls.clear();r=m.recompute_repo('https://github.com/example/repo','main','forge test');rows.append({'case':'internal-'+address,'pass':r['pass'] is False and not calls,'calls':calls.copy()})
socket.getaddrinfo=lambda host,port:[(socket.AF_INET,socket.SOCK_STREAM,6,'',('8.8.8.8',0))]
calls.clear();r=m.recompute_repo('https://github.com/example/repo','main','forge test');rows.append({'case':'direct-function-positive-mocked','pass':r['pass'] is True and len(calls)==1,'scope':'Simulated runner, NOT execution permission or successful real execution'})
print(json.dumps({'rows':rows,'failed':sum(not x['pass'] for x in rows),'actual_sdk':True},indent=2))
