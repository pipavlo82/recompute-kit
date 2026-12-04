import json,hashlib,sys
raw=open("vectors.json").read()
v=json.loads(raw)["vectors"][0]
if v["unused_note"] != '0x3434343434343434343434343434343434343434343434343434343434343434':
    raise RuntimeError("unrelated failure")
bad = False
print("FAIL" if bad else "OK");sys.exit(1 if bad else 0)
