import os
from pathlib import Path
n=os.environ.get("RECOMPUTE_KILL_NONCE", "")
token="RECOMPUTE-KILL:"+n+":SEMANTIC_RULE_A"
with open('/tmp/pr99-controls-20261203/controls/observation_mtime_not_restored-normal-metadata-mtime/nonce-log.jsonl',"a") as f: f.write(__import__("json").dumps({"nonce":n,"size":Path("target.py").stat().st_size,"mtime":Path("target.py").stat().st_mtime_ns,"hex":Path("target.py").read_bytes().hex()})+"\n")
if Path("target.py").stat().st_mtime_ns != 1600000000123456789: raise RuntimeError("mtime")
from vendor import x
