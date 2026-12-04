import json,hashlib,sys
raw=open("vectors.json").read()
v=json.loads(raw)["vectors"][0]
bad = v["expected_sig"] != '0xab3434343434343434343434343434343434343434343434343434343434343434cd'
print("FAIL" if bad else "OK");sys.exit(1 if bad else 0)
