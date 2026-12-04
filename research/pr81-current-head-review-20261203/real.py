import contextlib,io,importlib.util,json,re,sys,os
from pathlib import Path
L=Path(os.environ.get('PR100_ROOT','/tmp/pr100-independent-20261203'));O=Path(sys.argv[1]);O.mkdir(parents=True,exist_ok=False)
s=importlib.util.spec_from_file_location('p100',L/'tools/test_documented_identifiers.py');m=importlib.util.module_from_spec(s)
with contextlib.redirect_stdout(io.StringIO()):s.loader.exec_module(m)
rows=[]
for suite in ['communication-chain-v0','companion-envelope-v0','dex-calldata-v0','ens-write-v0','erc8275-win-rate-bps-v0','aggregate-budget-v0']:
 vf=L/'conformance'/suite/(suite+'.vectors.json');raw=vf.read_text()
 strict=list(dict.fromkeys(re.findall(r'0x[0-9a-fA-F]{64}\b',raw)))
 if strict:ident=strict[0];kind='standalone_32_byte_hex'
 else:
  ident=re.search(r'0x[0-9a-fA-F]{64}',raw).group();kind='64_hex_prefix_of_longer_calldata_NOT_standalone_hash'
 ok,why=m.pinned_by_substitution(ident,L,{vf:suite})
 row={'suite':suite,'identifier':ident,'identifier_kind':kind,'pinned':ok,'detail':why};rows.append(row);print(json.dumps(row),flush=True)
(O/'RESULTS.json').write_text(json.dumps(rows,indent=2)+'\n')
