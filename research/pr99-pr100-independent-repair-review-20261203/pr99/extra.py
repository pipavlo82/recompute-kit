import hashlib,json,os,subprocess,sys,shutil,tarfile
from pathlib import Path
R=Path(__file__).resolve().parent;O=Path(sys.argv[1]);O.mkdir(exist_ok=False,parents=True);L=Path('/tmp/pr99-independent-20261203');rows=[]
def run(n,args,cwd=None):
 q=subprocess.run(args,cwd=cwd,capture_output=True,timeout=300);(O/(n+'.log')).write_bytes(q.stdout+q.stderr);rows.append({'name':n,'exit':q.returncode});print(n,q.returncode,flush=True);return q
for mode,flags in [('normal',[]),('repeat',[]),('optimized',['-O'])]:
 run('native-'+mode,[sys.executable,*flags,str(L/'conformance/mutation-survival-v0/check.py')])
run('self-check',['bash',str(L/'conformance/mutation-survival-v0/self-check'),str(O/'self-check.json')])
for name in ['test_mutation_survival_self_check','test_mutation_survival_cache_precondition','test_mutation_inventory_nonempty']:
 run(name,[sys.executable,str(L/'tools'/(name+'.py'))])
# Preserve each actual native guard/probe as changed source, with exact anchor checks.
src=(L/'bin/recompute-mutation-survival').read_text();(O/'native-mutants').mkdir()
for i,m in enumerate(json.loads((L/'conformance/mutation-survival-v0/self/mutations.json').read_text())):
 assert src.count(m['find'])==1
 (O/'native-mutants'/f'{i:02}.py').write_text(src.replace(m['find'],m['replace']))
# MCP actual SDK, no network, mock executor. Include recorded main as healthy comparator.
main=O/'main';main.mkdir()
with tarfile.open(R/'sources/main.tar') as t:t.extractall(main,filter='data')
probe=(R/'mcp_probe_original.py').read_text().replace("sys.path.insert(0,'/app/mcp')","sys.path.insert(0,'/review/mcp')").replace("'/app/mcp/server.py'","'/review/mcp/server.py'")
(O/'mcp_probe.py').write_text(probe)
image='sha256:0a9f3dc82a91b5c7aa80ac53bda0908e01eb18bf5b4da4d931e773a8b82dd2b0'
for name,d in [('pr99',L),('main',main)]:
 q=run('mcp-'+name,['docker','run','--rm','--network','none','--entrypoint','python','-v',str(d)+':/review:ro','-v',str(O/'mcp_probe.py')+':/probe.py:ro',image,'/probe.py'])
 (O/('mcp-'+name+'.json')).write_bytes(q.stdout)
paths=['mcp/server.py','bin/recompute-repo','tools/test_recompute_repo_allowlist.py']
pins={}
for name in paths:
 pins[name]={}
 for ref in ['33c00027aefe91975bac247e25e2ee754808d2b7','658c6b18a0edb56da4f3aaf593979db189630023','26d95c722880e86f91473afdff6ad489ec8d5576']:
  q=subprocess.run(['git','-C',str(L),'show',ref+':'+name],capture_output=True);pins[name][ref]=hashlib.sha256(q.stdout).hexdigest() if q.returncode==0 else None
# Prove mutation digest independently for all final controls that actually ran mutants.
checks=[]
for d in Path('/tmp/pr99-controls-final-20261203/controls').glob('99-*'):
 art=json.loads((d/'artifact.json').read_text());m=json.loads((d/'mutations.json').read_text())[0]
 expected=hashlib.sha256(json.dumps({k:m[k] for k in ('file','find','replace')},sort_keys=True).encode()).hexdigest()
 for result in art['results']:
  if 'mutation_sha256' in result:checks.append(result['mutation_sha256']==expected)
(O/'SUMMARY.json').write_text(json.dumps({'runs':rows,'mcp_pins':pins,'mutation_digest_checks':len(checks),'mutation_digests_match':all(checks),'docker_image':image},indent=2)+'\n')
print(json.dumps(rows))
