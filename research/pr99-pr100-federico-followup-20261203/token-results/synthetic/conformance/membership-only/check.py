import json,hashlib,sys
raw=open("vectors.json").read()
v=json.loads(raw)["vectors"][0]
bad = '0x3434343434343434343434343434343434343434343434343434343434343434' not in raw
print("FAIL" if bad else "OK");sys.exit(1 if bad else 0)
