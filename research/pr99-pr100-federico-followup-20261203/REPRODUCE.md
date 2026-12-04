# Reproduction

Linux, Python3.12, Git and Bun1.4.4 are used. For token checks use a dedicated Python environment containing rfc8785==0.1.4, jsonschema==4.26.0 and pycryptodome==4.6.0. These scripts do not need live ENS, credentials, Docker or network once dependencies and this package are available.

```sh
python3 verify_evidence.py
python3 digest.py /tmp/new-digest --current-archive pr99-closing-scoped.tar --bun /path/to/bun
python3 tokens.py /tmp/new-tokens
python3 -O tokens.py /tmp/new-tokens-optimized
python3 boundary_probe.py /tmp/new-boundary /tmp/new-tokens /tmp/new-digest
```

Every output directory must be new. The scripts extract the archived exact sources into their outputs and never edit historical inputs. digest.py runs the independent TypeScript serializer and compares bytes/hashes against Python and actual upstream expressions.13 synthetic inputs plus42 repeated historical rows produce55records. Historical null/surrogate probes are not admission claims. Default current-archive is the acquisition77e14eed snapshot; the explicit closing-scoped archive isa237a83d and has byte-identical mutation-suite source, separately verified.

tokens.py loads unchanged old/current guard implementations and runs actual synthetic suites through the real runner. Its generated physical mutations are research-only. boundary_probe.py adds lexical property checks and a deliberately isolated component-selection trace; it must not be reported as65536 actual suite executions. Compare structured results and classifications, not temporary absolute paths.

Sources for the other754 changed paths in the late PR99 base transition were not audited; only their path inventory is recorded. The closing99 archive is intentionally scoped to the mutation executable and conformance suite, not a full clone.

HISTORICAL_PRESERVATION.json records every prior hash. The historical payloads themselves remain in the original local/public packages at publication16a70059b8311f802ee02118f458090d303f7b0e; this follow-up does not duplicate all of them. New MANIFEST.json and SHA256SUMS cover new evidence excluding themselves, the containing ZIP and its sidecar. Verify the external ZIP digest before extraction. Setup errors are recorded under history/ and are never counted as findings or mutation kills.
