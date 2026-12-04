import json,hashlib,sys
raw=open("vectors.json").read()
v=json.loads(raw)["vectors"][0]
bad = v["expected_sig"] != '0xabababababababababababababababababababababababababababababababab3434343434343434343434343434343434343434343434343434343434343434'
print("FAIL" if bad else "OK");sys.exit(1 if bad else 0)
