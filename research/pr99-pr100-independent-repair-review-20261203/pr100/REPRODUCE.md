# Reproduction (Linux)

Original tar sources and notices are included. Use fresh directories; keep all outputs, including initial missing-runtime results. Python3.12.3 and Git are sufficient for synthetic controls; dependencies for real exploration include rfc8785==0.1.4, jsonschema==4.26.0, pycryptodome==4.6.0, Bun1.4.4, ethers6.17.0 (frozen repository lock), Node and Foundry cast. Use a dedicated venv; do not overwrite existing environments.

```sh
python3 verify_evidence.py
mkdir /tmp/pr100-source-fresh
tar xf sources/pr100.tar -C /tmp/pr100-source-fresh
git -C /tmp/pr100-source-fresh init
git -C /tmp/pr100-source-fresh add .
export PR100_ROOT=/tmp/pr100-source-fresh
python3 campaign.py /tmp/pr100-synthetic-fresh
python3 -O campaign.py /tmp/pr100-synthetic-optimized-fresh
python3 historical.py /tmp/pr100-historical-fresh
```

The campaign imports unchanged upstream functions (the full sweep runs on import), runs9 synthetic scenarios through the actual runner and5 physical regressions. historical.py extracts both archived heads and reproduces the original tracked README/unused-note construction with a recomputed vector digest. Compare structured outputs, not absolute paths or temporary directories.

For real exploration, expose the venv, Bun, Node and cast on PATH, then:

```sh
bun install --frozen-lockfile --cwd "$PR100_ROOT"
python3 real.py /tmp/pr100-real-fresh
```

Communication-chain reaches the live ENS MCP endpoint configured by the source; baseline failure makes that result unverifiable, never a refutation. No private keys or signing are needed. Preserve any RUNNER result. real.py labels calldata-prefix inputs explicitly; do not relabel these as standalone hashes. live_probe.py is the preserved local diagnostic with acquisition-time paths; real.py and campaign.py support PR100_ROOT for independent replay.

Normal and optimized results are under initial-controls/ and optimized-controls/. The name initial-controls reflects the first acquisition, including missing-runtime exploratory results; its nine synthetic outcomes are valid. Initial-real/ preserves the unsuccessful cast-free attempt; real-results/ is the complete attempt. No history is overwritten.
