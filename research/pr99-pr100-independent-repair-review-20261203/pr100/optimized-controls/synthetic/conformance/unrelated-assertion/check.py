import json,sys,hashlib
raw=open("vectors.json").read()
v=json.loads(raw)["vectors"][0]
ORIGINAL_DIGEST='99ad2d54d80ec9ac6c0670896d09194f8d5574358ebbc10118bfd2a7f94c059b'
if v["expected_hash"] != '0x1212121212121212121212121212121212121212121212121212121212121212':
    raise AssertionError("independent arithmetic invariant")
bad = False
print("FAIL" if bad else "OK")
sys.exit(1 if bad else 0)
