import os
from pathlib import Path
n=os.environ.get("RECOMPUTE_KILL_NONCE", "")
token="RECOMPUTE-KILL:"+n+":SEMANTIC_RULE_A"
with open('/tmp/pr99-controls-20261203/controls/70-optimized-read-without-execution/nonce-log.jsonl',"a") as f: f.write(__import__("json").dumps({"nonce":n,"size":Path("target.py").stat().st_size,"mtime":Path("target.py").stat().st_mtime_ns,"hex":Path("target.py").read_bytes().hex()})+"\n")
b=Path("target.py").read_bytes()
if b"\x00" in b: raise RuntimeError("content")
from vendor import x
if x != 1: raise AssertionError(token)
