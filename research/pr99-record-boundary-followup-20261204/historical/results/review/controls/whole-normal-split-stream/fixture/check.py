W='rule-A'
import os,sys
from target import x
n=os.environ.get("RECOMPUTE_KILL_NONCE", "")
t="RECOMPUTE-KILL:"+n+":"+W
if x==2:
 sys.stdout.write(t[:-1]);sys.stderr.write(t[-1:]);sys.exit(1)
