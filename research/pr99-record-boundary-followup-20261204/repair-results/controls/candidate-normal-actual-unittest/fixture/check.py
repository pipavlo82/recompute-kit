W='rule-A'
import os,sys
from target import x
n=os.environ.get("RECOMPUTE_KILL_NONCE", "")
t="RECOMPUTE-KILL:"+n+":"+W
import unittest
class TestRule(unittest.TestCase):
 def test_rule(self):
  self.assertFalse(x==2,t)
if __name__=="__main__":unittest.main()
