from pathlib import Path
if len(Path("target.py").read_bytes()) != 6: raise RuntimeError("size")
from vendor import x
if x != 1: raise AssertionError("SEMANTIC_RULE_A")
