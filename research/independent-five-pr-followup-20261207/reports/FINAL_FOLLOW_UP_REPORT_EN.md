# Recompute-kit Targeted Follow-up — PR #100, #89, #99

Date: 2026-12-07  
Scope: read-only, exact pinned heads, isolated Windows/WSL and disposable Docker replays  
Production status: **HOLD**

## Executive result

PR #100 at `ebf2628044d2bdeb433865edf4bd65484a459445` is **APPROVE_SCOPED** for the targeted newline repair. All ten `Path.write_text` calls in `tools/test_documented_identifiers.py` explicitly pass `newline="\n"`. The old Windows LF/CRLF counterexample fails at `131bdbad6c943099236e86cbacdf6636008fe6ff`; the new revision passes the same controls. The committed-file hashing logic was not changed.

PR #89 at `d30de86ee5ce5c5d0eeb70921ae6640231d7e9bb` is **APPROVE_SCOPED** for the targeted CI-guard repair. Its only diff from `f4fe149ddbb03054afe3b8ae81cc0dcffb8f1743` is the guard change. The Dockerfile is byte-identical to the previously built exact f4fe149 Dockerfile, preserving the independently verified Forge `1.5.1-v1.5.1` and UID `10001` runtime. The corrected guard selects the `version:` attached to `foundry-toolchain`; matching, mismatched, unrelated-before and unrelated-after fixtures all classify correctly. This is scoped to the reviewed commit and controls, not production readiness.

PR #99 at `d91bb75371c0a95af5346b3970a5a81efc414e61` is **APPROVE_SCOPED** for the retargeting follow-up. It is a merge commit with first parent the previously reviewed `e359eff87c2c2cfe4f8cb0456389574716d75992` and second parent current `main` `62f5d953a625446d1dc2e6198d50811e833a23d4`. The PR-specific mutation-survival tool, suite, vectors and mutation inventory bytes are unchanged from e359eff. The retarget carries the expected main-line documentation and `pq-key-binding-v1` changes; no unexpected PR99 tool/suite change was found. The 19-vector suite is `CONFORMANT`, and the complete 25-file `tools/test_*.py` set passed in the pinned Docker environment with Bun `1.4.4` and Forge `1.5.1`.

## PR #100 — Windows newline repair

The exact diff changes ten synthetic or substitution writes, including the line-241 substitution write and the `vectors.json`, `check.py`, `suite.json`, and FILE-control writes. An AST check found 10/10 `write_text` calls and 10/10 explicit LF newline arguments.

The minimized LF-only vector is 218 bytes, 8 LF, 0 CR, SHA-256 `0d01b292f9fd1447b386d5871b3552bbc77e25a318c5001ebe73977872dbee71`. On native Windows, old `Path.write_text` produced 226 bytes, 8 CRLF pairs, SHA-256 `08fe6e1dd4350998adee7b2398a91d78b3ad2ca282749c877912c48a7a00add7`, and `pinned-control-v0: DRIFT`. New `Path.write_text(..., newline="\n")` produced the expected bytes. The old and new Windows full suites were run with a disposable `python3` shim because native Windows did not expose a `python3` command; old exited 1 for DRIFT and new exited 0. The WSL/Linux full suite exited 0 on both revisions. The previous substitution counterexample was also replayed: old produced 27 bytes/4 CRLF and drift; new produced 23 LF-only bytes matching the intended preimage. No committed file was edited.

## PR #89 — Foundry pin guard

The new guard replaces the first-file-wide `sed | head -1` selection with an `awk` selection beginning at `foundry-rs/foundry-toolchain@` and taking that step's own version. The Dockerfile SHA-256 is `38ef87c...856805` at both f4fe149 and d30de86. The existing clean no-cache image is `sha256:38106c1e0eb52fdb1637474e763ce7bb8384d1ce1da63070cf7985243f47d14b`; runtime recheck gave Forge `1.5.1-v1.5.1`, `uid=10001(app)`, and denied writes to `/opt/foundry`.

The disposable replay produced the following semantics: clean matching `0/0`, clean mismatch `1/1`, unrelated version before with matching Foundry `0` (old `1`), unrelated version before with mismatching Foundry `1` (old `0`), unrelated after with matching Foundry `0`, and unrelated after with mismatching Foundry `1`. Thus both prior false rejection and false acceptance are eliminated at d30de86.

## PR #99 — retargeting

The live PR remains open, non-draft and unmerged; issues #17 and #70 remain open. The exact PR99 files retain identical Git blob IDs across e359eff and d91bb75, including `bin/recompute-mutation-survival`, the `mutation-survival-v0` check, suite, vectors, self mutations, and the two PR99 mutation tools. The only suite-path change in the whole e359-to-d91 tree is the unrelated main-line `pq-key-binding-v1/suite.json` change carried by the retarget.

`conformance/mutation-survival-v0/check.py` replayed 19/19 cases and reported `CONFORMANT`. In the pinned Docker replay, all 25 repository test files passed, including the SP1 Forge tests, self-grading tests, mutation inventory, wired-test guard and runtime controls. A raw WSL replay without Bun/Forge is retained as an environment diagnostic: 21/25 passed and four dependency-sensitive tests were blocked identically on both revisions. The Docker result is the applicable complete replay.

## ERC-8373 — preparation only

Public commit `CryptoGeekPT/independent-runs@5407f7cdf93efc478ce521ede679e31f18c79853`, run `2026-12-07-erc-8373-genesis-boundary-derivation`, is recorded as **UPSTREAM_REPORTED / D5 PREPARATION**, not as Pavlo's independent replay. The record reports 14 cases across two profiles: `decision 28/28`, `rule 28/28`, `resolved 20/20`, `evidence 20/20`, `resolution_reason 20/20`, total `116/116`. The README explicitly distinguishes normative decision derivation from inferred evidence and diagnostic implementation labels.

Controls to carry forward are missing companion, invalid/mismatched companion, and unavailable verification evidence. Case 8 remains the boundary discriminator: `A=C=t=1000` with a valid companion is ADMIT under the current `A > C` interpretation but REJECT under `A >= C`; this record does not choose a new profile. Cases 12 and 14 remain healthy ADMIT controls with `A=C-1`. The formal adversarial campaign remains **NOT_STARTED** pending evidence-wording clarification and group freeze.

## Nonclaims

This package does not certify unreviewed future heads, complete hosted CI, production readiness, full security, authenticated historical completeness, or the ERC-8373 normative choice beyond the pinned upstream D5 record. No upstream code, PR, issue, vector, workflow, approval, merge, publication or deployment was changed.
