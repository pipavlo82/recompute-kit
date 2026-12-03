# PR #100 — independent substitution-control review

Reviewed HEAD **cb532bfd76ea8963dea78ab6b97db3d96f27600c**, live HEAD unchanged at closing. Stacked base **83afb9882458c073fd23b1aa0a674c8bd88b5063** (#81). Date2026-12-03. **ITERATE** on verdict wording/evidence scope; the original unused-note counterexample is repaired. **Production HOLD.** No new regression is inferred merely because a documented limitation remains.

## Provenance and method

Chuggie (Joseph Angel Lerma, @chugarchugarr) owns the original membership/enforcement finding and candidate rule. Merlini authored PR100. Pavlo/Codex independently executed full historical source, created adversarial fixtures and physically changed candidate implementations. AI-assisted, no security certification. The preceding independent publication5077a1551a8637fd12c866ec7c55fca1895f5a3e and original ZIP ae7ada2cf29c87349c277d6ab7cd0d1cf4033a05874fa53ef53b4b9f6a821b34 remain unchanged.

The unchanged PR100 module is loaded and its own pinned_by_substitution/substitution_refutes functions call the actual run_conformance module copied into each independent fixture. Healthy baseline execution, repinned vector digest and runner failure kinds are preserved. The tests do not substitute an independent mock for the decision under review. The baseline classifier SUITE with ok=true is a healthy result; kind alone is not failure. No field declaration or execution-tracing architecture was added.

## Original counterexample repaired

Full old81 and new100 healthy identifier sweeps both exit0. The exact previous construction is repeated: append novel0xa7…a7 to tracked README, place it only in independent_unused_note of encode-json-utf8-lf-v0 vectors, recompute vectors.sha256. Old81 calls it PINNED and exits0. New100 runs the actual check, finds substitution does not refute, and exits1. The rejection is not stale-digest DRIFT. Historical accounts remain2 DERIVED,0 PINNED,1 OUTSIDE_CI,3 ONCHAIN; no previously documented identifier was silently reclassified.

## Nine independent controls, normal and optimized

All9 observed outcomes match the independent hypotheses in both runs. These are discriminating observations, not9 semantic-security passes.

| Checker behavior | Baseline | Repinned substitution | PR100 PINNED |
| --- | --- | --- | --- |
| Compares intended expected_hash to independent constant | green | SUITE failure | yes |
| Ignores target note, checks another identifier | green | green | no |
| Merely tests hard-coded target membership in raw vectors | green | SUITE failure | yes |
| Digests entire vectors file against stored original digest | green | SUITE failure | yes |
| Raises unrelated AssertionError only after substitution | green | SUITE failure | yes |
| Checks unused_note with same identifier, not expected_hash | green | SUITE failure | yes |
| Checks different identifier unchanged by substitution | green | green | no |
| Always red | red | not eligible | no |
| Unrelated RuntimeError only after substitution | green | SUITE failure | yes |

For healthy controls, omitting the digest re-pin produces DRIFT and is correctly not counted. Runner exit2 is also excluded by the added negative control. Healthy before/after and reason records are retained in CONTROLS.json.

The whole-file-checksum limit is explicitly disclosed by Merlini. Other controls demonstrate the same broader limitation: substitution establishes **a failure dependency on replaced bytes**, not which field, identifier use or semantic assertion caused the failure. Every occurrence of the bare identifier is replaced, so checking a different field containing the same value is indistinguishable. A checker that merely tests membership can still pin; a generic unrelated error with exit1 is runner SUITE. We do not count that RuntimeError as a semantic mutation kill.

These weaknesses predate the stronger field-enforcement claim; they are residual limits, not automatically new regressions. Nevertheless, the docstring says PINNED is a hash a running suite is SHOWN to compare and contrasts it with membership. Our membership-only and wrong-field controls do not establish that statement. **ITERATE** requests a consistent scope statement: PINNED here means an admitted baseline passed and a repinned substitution produced a suite failure, under a trusted-checker/field-declaration assumption. Alternatively, evidence binding to a named comparison would be required before making the stronger claim. This report does not require inventing a new account label or replacing tri-state semantics.

## Physical mutations

Five independently constructed physical mutants remove the baseline condition, accept membership alone, remove re-pin, count DRIFT, or count any failure kind. **5/5 detected**,0 harness runtime errors. Complete changed source and control mismatches are retained under mutants/ and MUTATIONS.json. These recreate the five reported regression classes; they are not asserted byte-identical to unpublished author mutant files. Original checker/runner snapshots remain frozen.

## Real suite exploration and its limits

After supplying Bun1.4.4, ethers6.17.0, Python dependencies and Foundry cast, five suite-level positive substitution outcomes reproduce: communication-chain, companion-envelope, dex-calldata, ens-write and erc8275-win-rate-bps. aggregate-budget-v0 identifier0x0000000000000000000000000000000000000000000000000000000000000001 remains green and is not pinned. Exact inputs and reasons are in real-results/RESULTS.json.

The author PR body does not specify all five exact input hashes. Our strict32-byte-hex scan finds no standalone hash in dex-calldata/ens-write vectors; for those two exploratory tests we deliberately record a64-hex prefix of longer calldata. Those are not independently established hash identities and are labelled accordingly. The remaining examples are32-byte hex values; not every such value is itself a proved cryptographic digest. Thus the claim of five positive suite responses is reproduced, but the literal claim of **five verified hashes** is only PARTIALLY_CONFIRMED. Request the exact author inputs before claiming identity with their exploratory run. These are not newly documented PINNED entries in the main sweep.

communication-chain uses a live ENS MCP construction request. Initial attempts lacked cast on PATH and returned RUNNER, not refutation; all initial records remain. An explicit unmodified stdin run with cast available exited0, followed by the complete substitution attempt. The successful live response is an observation at this time, not a permanent/offline guarantee. ethers installation alone did not solve the missing-cast precondition. No original source or lockfile was modified.

## Stack, history and disposition

Only tools/test_documented_identifiers.py changes relative to exact #81. The runner and tri-state model are untouched. No #99 nonce code is incorporated or credited to this repair. Both source worktrees remained clean at closure. No upstream publication, push, comment, merge or deployment occurred. Full hosted CI and production security certification are NOT_ESTABLISHED. Final disposition: **ITERATE**, while explicitly confirming repair of the original unused-note counterexample.
