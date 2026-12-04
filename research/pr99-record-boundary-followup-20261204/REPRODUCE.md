# Reproduce original review plus proposed repair

Linux/WSL, Python3.12, Git, Bun1.4.4. Install dependencies with `python -m pip install -r requirements.txt`. Exact original environment is retained in historical/ENVIRONMENT.json. Use fresh output directories.

```sh
sha256sum -c SHA256SUMS
python replay_publication.py /tmp/pr99-publication-replay
```

This verifies the package and original ZIP payloads, replays historical/replay.py unchanged, then tests the isolated patch and historical controls against that patch. Expected MATCH, while the reviewed upstream verdict remains ITERATE. No live network is needed by the tests after dependency installation. No Docker test is silently inferred from this CI.

Independent subcommands:

```sh
python repair_campaign.py /tmp/pr99-repair
python candidate_regressions.py /tmp/pr99-candidate /tmp/pr99-repair/candidate.py
```

Minimal counterexample: extract historical/sources/current.tar into a disposable tree, then run its bin/recompute-mutation-survival with `--dir <absolute counterexample directory> --test-cmd "python3 check.py" --mutations <absolute counterexample/mutations.json> --out <new artifact.json>`. Original reports KILLED/exit0; repaired candidate reports CRASHED/exit2. `counterexample/regression-vector.json` is a proposed native-suite vector; no upstream files are changed. The fixture imports the mutated target before emitting the raw CR record, so baseline passes and destructive observation rejects.

Original full native/MCP reproduction and optional environment requirements remain in historical/REPRODUCE.md. Initial failures and survivors remain part of the evidence. Internal hashes demonstrate package consistency; externally pin the published ZIP/commit for identity.
