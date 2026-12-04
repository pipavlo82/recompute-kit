# Reproduce

Linux/WSL Python 3.12.3, git, Bun 1.4.4. Install rfc8785==0.1.4, jsonschema==4.26.0 and pycryptodome; exact environment is recorded in ENVIRONMENT.json. Keep Bun on PATH. No upstream checkout needed; the source tar files contain exact reviewed commits.

```sh
sha256sum -c SHA256SUMS
python replay.py /tmp/pr81-review-fresh
```

This re-extracts sources into disposable directories, runs normal/repeat/-O token controls, normal/-O nine controls and physical mutations, and the complete old-base/current-head unused-note counterexample. Expected MATCH. The Python scripts and fixtures are derived from our frozen prior independent controls, not rewritten upstream implementations. `sources/pr100-old.tar` is cb532bfd (substring-era #100), whereas `sources/pr81.tar` is current #81 9c8fe030. Do not conflate these baselines.

Full current conformance and MCP checks (separate from core replay):

```sh
cd /tmp/pr81-review-fresh/tokens-normal/current
bun add --no-save ethers@6.17.0
python tools/run_conformance.py
python tools/test_recompute_repo_allowlist.py
```

Expected 46/54 suites pass, 6 NOT RUN, 2 SKIPPED; allowlist test exit 0. Install dependencies only in the disposable copy; do not alter evidence. For the base comparison, extract sources/pr81.tar into another disposable directory, git init and git add the source files, then run the same commands. Recorded runs reused a pre-existing ethers 6.17.0 installation by symlink; dependency environments are not embedded in this package. Initial missing-dependency run remains in results.

Optional real-suite probes: set PR100_ROOT to the current disposable tree and run `python real.py /tmp/pr81-real-fresh`. communication-chain may call a live service and requires Foundry cast; not part of offline acceptance. Exact six observed identifiers/results are recorded.

Lexical boundary check: import the current checker module after git init/add; for each left/right character in range(256), compare bool(_token('34'*32).search(left+'34'*32+right)) against both surrounding characters not being ASCII hex digits. Expected zero disagreements across 65536 pairs, not semantic proof.

Historical data are read-only; no push, merge, upstream mutation or production integration. Production HOLD.
