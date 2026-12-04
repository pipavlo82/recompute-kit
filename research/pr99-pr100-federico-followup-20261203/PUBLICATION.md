# Authorized additive publication

This publishes the completed follow-up after its original local closure. The original README/reports correctly say publication had not occurred at that time. Those historical statements and all223 payloads remain byte-identical to the original ZIP. The earlier2987 payload hashes from commit16a70059b8311f802ee02118f458090d303f7b0e remain unchanged. This directory and a separate replay workflow are additive; prior evidence and workflows are not edited.

- [PR99 report](PR99_FINAL_REPORT_EN.md): **ITERATE** at `a237a83dacf88c1fb3934673884e39c50c9cb6bf`.
- [Identity-preserving normative clarification](PR99_NORMATIVE_CLARIFICATION.md).
- [PR100 report](PR100_FINAL_REPORT_EN.md): **APPROVE_SCOPED** at `4c5ee3e2d99a3744d5b308a9644be4480d523a75`.
- [Original evidence ZIP](PR99_PR100_FEDERICO_FOLLOWUP.zip), SHA-256 `cc2bcb80a6a5ca558cd73fa6d7f0f64d698b5fb8cd1e831491a5dda5c482b1f3`.

Federico (@babyblueviper1) identified serialization ambiguity and the substring counterexample; Chuggie (Joseph Angel Lerma) authored the earlier residual findings; Merlini authored the repairs. Pavlo/Codex performed AI-assisted independent reproduction. This is post-disclosure verification, not a claim to first discovery or security certification. Source snapshots retain CC0 notices; SOURCE_LICENSE_CC0.txt also accompanies the scoped closing snapshot. Public review comments are preserved as attributed evidence.

## Reproduce the complete follow-up

Linux, Python3.12, Git, Bun1.4.4; use the pinned Python dependencies from `../pr99-pr100-independent-repair-review-20261203/requirements-replay.txt` in an isolated venv. Then run:

```sh
python3 replay_publication.py /tmp/federico-followup-fresh
```

The output directory must not exist. This verifies original ZIP/extracted-byte identity, all223 follow-up hashes, all2987 prior hashes and both prior ZIP identities. It reruns the55-record Python/TypeScript digest probe on the closing source, the token campaign in normal and optimized modes, both physical mutants including the survivor,65536 boundary pairs, the isolated selection trace and the12-vector native mutation checker. Structured observations are compared against archived results; malformed-input behavior and surviving mutations are expected evidence, not hidden failures.

Expected:55/55 cross-language records,42/42 legacy matches,0/42 compact matches. The42 rows repeat one mutation tuple; they are not42 distinct identities. Token scope remains lexical substitution sensitivity, not field-level enforcement. Original historical source and provenance remain frozen. A research CI pass is not full upstream CI certification, audit of the754 broader PR99 rebase paths, or authorization to execute/deploy.

`SHA256SUMS` and `MANIFEST.json` remain original. `PUBLICATION_SHA256SUMS` covers the additional publication wrapper, ZIP and all payloads except itself. Production HOLD. No upstream PR, merge, automatic comment or ERC-8404 change is part of this publication.
