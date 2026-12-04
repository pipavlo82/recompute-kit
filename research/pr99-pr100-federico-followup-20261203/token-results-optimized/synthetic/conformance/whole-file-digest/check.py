import json,hashlib,sys
raw=open("vectors.json").read()
v=json.loads(raw)["vectors"][0]
bad = hashlib.sha256(raw.encode()).hexdigest() != '25d967c9e8a471f1b0a1211587e11f27d63843ce1eb7c9653519623c67e4754c'
print("FAIL" if bad else "OK");sys.exit(1 if bad else 0)
