# Independent four-PR review — publication, 2026-12-03

**Production HOLD. Research only; no upstream PR, merge, deployment or production authorization.**

This publishes the completed local review without rewriting its historical artifacts. The original report's "no publication" and hosted-CI-not-executed statements describe the original research phase. This wrapper records the subsequent authorized publication. The original ZIP and its 444 manifest payloads are unchanged.

Chuggie (Joseph Angel Lerma, @chugarchugarr) is the original discoverer of the residual findings in **#17, #70 and #81**, and author of the candidate decision model. Pavlo's contribution is AI-assisted independent reproduction, additional adversarial controls, and verification of candidate corrections. See [ATTRIBUTION.md](ATTRIBUTION.md).

## Results and boundaries

- 616 finite model/oracle checks; 42 native historical observations reproduced.
- Candidate physical mutations: 15/16 detected; one equivalent boolean-conjunction-order survivor. No crash counted as a kill.
- Separate native historical campaigns retain their baseline-isolation survivors as coverage gaps; they are not the equivalent model survivor.
- PR #89: **local rebase PASS; Docker smoke PASS; tested MCP restrictions PASS (3/3 physical mutants detected)**.
- `foundry-rs/foundry-toolchain@v1` was inherited from main, **not introduced by original PR #89**. Overall hardening remains ITERATE.
- Main/rebased conformance: 46/54 passed, 6 NOT_RUN, 2 SKIPPED. This is **not full upstream CI certification**, a production security certification, or an implemented end-to-end semantic witness binding.
- Existing tri-state model and upstream architecture are unchanged.

Base: `26d95c722880e86f91473afdff6ad489ec8d5576`. Review: `e95137a614d6529a4afbc62054e747aeb3b0412e`. All reviewed PR pins are in the [original English report](FINAL_REPORT_EN.md) and acquisition records.

## Evidence and reproduction

- [FINAL_REPORT_EN.md](FINAL_REPORT_EN.md), [FINDINGS_MATRIX.json](FINDINGS_MATRIX.json), [REPRODUCE.md](REPRODUCE.md).
- `independent/` contains physical mutants, fixtures, minimal counterexamples and results; `logs/` preserves execution logs and historical failures.
- [Original evidence ZIP](CHUGGIE_FOUR_PR_INDEPENDENT_REVIEW.zip): SHA-256 `ae7ada2cf29c87349c277d6ab7cd0d1cf4033a05874fa53ef53b4b9f6a821b34`.
- `MANIFEST.json` and `SHA256SUMS.txt` are the original 444-payload inventories. New `SHA256SUMS` covers the publication files except itself. `verify_publication.py` verifies both inventories and exact archive/extracted-byte identity.
- `ARCHIVE_REPLAY_VERIFICATION.json` preserves the prior full clean-archive replay. Post-publication clean-clone replay and hosted CI are reported separately; this historical receipt does not stand in for them.

Run from this directory on Linux:

```sh
python3 verify_publication.py
python3 -B replay.py /tmp/four-pr-fresh-output
```

For Docker/rebase/native conformance and MCP controls use `--full` as documented in REPRODUCE.md. Hosted research CI runs the default offline-bundle replay only. No existing upstream workflow is modified; no statement about other workflow results follows from this research job.

Licensing/provenance and pattern-scan scope: [PUBLICATION_AUDIT.json](PUBLICATION_AUDIT.json). Public source snapshots retain CC0 notices. Local research paths/tool versions are retained as provenance; no credentials or private correspondence are included. A pattern scan is not a proof that every possible secret is absent.
