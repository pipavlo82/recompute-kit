W='rule-A'
import os,sys
from target import x
n=os.environ.get("RECOMPUTE_KILL_NONCE", "")
t="RECOMPUTE-KILL:"+n+":"+W
if x==2:
 sys.stdout.buffer.write((t+"\rtrailing").encode());sys.exit(1)
