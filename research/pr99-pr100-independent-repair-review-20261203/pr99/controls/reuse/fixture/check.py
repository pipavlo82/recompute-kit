import os
from pathlib import Path
n=os.environ.get("RECOMPUTE_KILL_NONCE", "")
token="RECOMPUTE-KILL:"+n+":SEMANTIC_RULE_A"
from target import x
p=Path('/tmp/pr99-controls-final-20261203/reuse/first-token.txt')
if x==2:
 p.write_text(token)
 raise AssertionError(token)
if x==3: raise AssertionError(p.read_text())
