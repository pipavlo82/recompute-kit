# Reproduction

Keep the original package intact. Linux is required for the shell-native fixtures; the recorded run used Ubuntu WSL Python3.12.3 and Docker28.5.1. Chuggie's original commands and logs are in chuggie-original/. Source tar files and pinned-sources.bundle preserve all reviewed revisions.

From a freshly extracted package:

```sh
python3 -B replay.py /tmp/chuggie-independent-fresh-output
```

This verifies every manifest entry, creates new Git worktrees from the offline bundle, reruns original Chuggie examples/tests, performs the trial rebase (retaining the expected conflict), reruns42 native controls,616 model-oracle cases and16 physically changed candidate models, and compares observations. It never overwrites the extracted evidence. The expected rebase conflict is not an unexpected successful merge. Default replay does not rebuild Docker or run the full native conformance campaign.

For the complete recorded campaign use a new output directory, Docker access and a Python environment containing rfc8785==0.1.4, jsonschema==4.26.0 and pycryptodome==4.6.0. Set CHUGGIE_PYTHON to that interpreter's absolute path. Preserve existing system environments; create a dedicated virtual environment if necessary. Foundry must be on PATH for applicable native gates. Docker build needs network access for its pinned and floating dependencies; the resulting smoke containers run network-none.

```sh
CHUGGIE_PYTHON=/path/to/venv/bin/python python3 -B replay.py /tmp/chuggie-independent-full-output --full
```

The full mode resolves only the documented Dockerfile conflict in its disposable worktree, rebuilds and smoke-tests the candidate image, runs the full #81 counterexample, main/rebase native conformance and MCP physical mutants. Local rebased commit IDs can differ because commit timestamps change; compare tree bytes, range-diff and the three preserved MCP files. No push or remote workflow dispatch occurs. Containers created by the smoke are removed; the local research image remains for inspection.

MANIFEST.json and SHA256SUMS.txt cover all packaged payloads excluding themselves and containing ZIP/sidecar. ZIP checksum is external; compare it before extraction. The final archive replay receipt is an external closure artifact to avoid circular hashing. All stdout/stderr, unrun tests and surviving mutants remain evidence, not blanket conformance claims.
