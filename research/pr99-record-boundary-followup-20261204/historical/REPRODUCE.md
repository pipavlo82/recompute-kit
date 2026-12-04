# Reproduction

Linux / WSL, Python 3.12.3, Git, Bun 1.4.4. Create an isolated venv; install pytest==9.0.3, rfc8785==0.1.4, jsonschema==4.26.0 and pycryptodome==4.7.0. Exact installed dependency versions are in ENVIRONMENT.json. Put the venv and Bun on PATH. The source tar archives are pinned; do not run against an unpinned checkout.

```sh
sha256sum -c SHA256SUMS
python replay.py /tmp/pr99-followup-clean
# Optional full native/self-check/regression repeat:
python replay.py /tmp/pr99-followup-native --native
```

MATCH means the structured observations were reproduced, including the known CR record mismatches. It does not mean those mismatches passed the normative oracle. Normal/repeat/-O token observations, all 55 digest comparisons, actual pytest/unittest, seven physical mutants, historical controls/concurrency/stale-nonce checks and current-corpus negative controls are included in default replay. Native self-check and full runner are separate, optional because they are slower. The optional full runner reuses an ethers installation only if `/tmp/pr100-independent-20261203/node_modules` exists; otherwise two suites may be UNVERIFIABLE for missing dependency. Install ethers@6.17.0 in the disposable native tree and rerun `python tools/run_conformance.py` for the recorded 47/55 result. This path is a recorded local dependency location, not a #100 review or source dependency.

Individual commands:

```sh
python review.py /tmp/pr99-token-digest
python record_probe.py /tmp/pr99-record-bytes
python historical_campaign.py /tmp/pr99-historical
python corpus_negatives.py /tmp/pr99-old-tool-negatives
python native.py /tmp/pr99-native
```

Every output directory must be new. Source extraction never modifies historical inputs. `historical_campaign.py` is our earlier independent harness with only the two physical-mutation anchors adapted from substring matching to the new `attributed_kill` call. Original remains unchanged. Replayed artifacts have producing version labels; compact outputs are not reinterpreted as legacy v0.

Docker SDK verification is recorded separately in results/mcp.json and results/mcp-probe.py. Its image ID is in ENVIRONMENT.json. With an extracted current source at /tmp/current and the recorded probe at /tmp/probe.py:

```sh
docker run --rm --network none --read-only --tmpfs /tmp:rw,nosuid,nodev --cap-drop ALL --security-opt no-new-privileges \
  --mount type=bind,src=/tmp/current/mcp,dst=/app/mcp,readonly \
  --mount type=bind,src=/tmp/probe.py,dst=/tmp/probe.py,readonly \
  --entrypoint python3 sha256:0a9f3dc82a91b5c7aa80ac53bda0908e01eb18bf5b4da4d931e773a8b82dd2b0 /tmp/probe.py
```

Expected 11/11 with zero failures. The image is a prior local research artifact, not embedded in this ZIP; if unavailable mark that separate step NOT_EXECUTED. No need to access live services for the token/digest/native core. No push, merge or messages. Production HOLD.
