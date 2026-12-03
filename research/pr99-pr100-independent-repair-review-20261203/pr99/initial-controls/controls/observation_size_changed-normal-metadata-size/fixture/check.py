import os
from pathlib import Path
n=os.environ.get("RECOMPUTE_KILL_NONCE", "")
token="RECOMPUTE-KILL:"+n+":SEMANTIC_RULE_A"
with open('/tmp/pr99-controls-20261203/controls/observation_size_changed-normal-metadata-size/nonce-log.jsonl',"a") as f: f.write(__import__("json").dumps({"nonce":n,"size":Path("target.py").stat().st_size,"mtime":Path("target.py").stat().st_mtime_ns,"hex":Path("target.py").read_bytes().hex()})+"\n")
if Path("target.py").stat().st_size != 6: raise RuntimeError("size")
from vendor import x
if x != 1: raise AssertionError(token)
