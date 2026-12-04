W='rule-A'
import os,sys
from target import x
n=os.environ.get("RECOMPUTE_KILL_NONCE", "")
t="RECOMPUTE-KILL:"+n+":"+W
if x==2:
 print("RECOMPUTE-KILL:wrong:"+W);sys.exit(1)
