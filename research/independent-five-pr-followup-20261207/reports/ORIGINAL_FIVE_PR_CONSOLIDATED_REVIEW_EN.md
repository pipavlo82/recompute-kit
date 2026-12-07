# recompute-kit — Independent Scoped Review of PRs #81, #100, #99, #89 and #104

Review date: 2026-12-07  
Reviewer: Pavlo Tvardovskyi (`pipavlo82`)  
Repository: `trustless-ai/recompute-kit`

## Scope and provenance

This is an independent read-only review from a fresh clone and detached worktrees. The live PR metadata was checked before replay. The repository `main` at review time was `565516b10eb8bc3fa7e01e0091e280e0f5fc9107`.

| PR | Requested / reviewed HEAD | Base | Live status | Relationship | Scoped verdict |
|---|---|---|---|---|---|
| #81 | `9c8fe03` / `9c8fe03027e6bb26531ada7ba4ea102d85dd842e` | `26d95c722880e86f91473afdff6ad489ec8d5576` | open, non-draft | base for #100 | ITERATE |
| #100 | `131bdba` / `131bdbad6c943099236e86cbacdf6636008fe6ff` | #81 HEAD | open, non-draft | stacked on #81 | ITERATE |
| #99 | `e359eff` / `e359eff87c2c2cfe4f8cb0456389574716d75992` | `9f41eac8ef4d572efc159938bc6b65a0b1819e19` | open, non-draft | parent is `43603d454d00d51a1c451cc085fd3cfde1de778f` | APPROVE_SCOPED |
| #89 | `ab476e1` / `ab476e19441fd97a7aa5c2d19d83685be60e74fd` | `26d95c722880e86f91473afdff6ad489ec8d5576` | open, non-draft | independent | ITERATE |
| #104 | `e9bae43` / `e9bae4371e0d6a6c70123212c6c97b628df284c1` | `26d95c722880e86f91473afdff6ad489ec8d5576` | open, non-draft | independent documentation PR | APPROVE_SCOPED |

No requested HEAD drift was observed. No upstream files, PRs, approvals, comments, merges or publications were changed.

## Independent results

### PR #81 and stacked PR #100 — documented identifiers

PR #81's own head runs its new documented-identifier checker successfully on Linux: 6 identifiers are accounted for (2 derived, 1 outside-CI, 3 on-chain). The frozen PQ profile replay is 15/15. However, the #81 head still quotes the stale bare core-checker digest `7a2369ae889419318629a33e16a9f683939cfcf787478d4e38284ef9ec23f471` and its checker does not scan bare 64-hex file digests. This is a real coverage gap in #81 alone, not a failure of the six identifiers it does classify.

PR #100's stacked head adds whole-token bare-digest handling, FILE/EXTERNAL accounts, substitution controls and the corrected README digest. On Linux, `tools/test_documented_identifiers.py` passes: 15 identifiers are accounted for (2 derived, 0 PINNED, 1 outside-CI, 3 on-chain, 4 FILE and 5 EXTERNAL). The PQ profile remains 15/15 and `suite.json`'s checker pin equals the independently recomputed checker bytes (`d5880500…`). The four FILE digests and four file-backed EXTERNAL digests were recomputed from the pinned source bytes; the fifth EXTERNAL profile digest was independently reproduced by the pinned external RVR Python adapter at `9dd36e8…`, yielding `51f79442…`.

The old digest was physically restored in an isolated PR #100 copy. The checker refused it as an unaccounted bare digest. This confirms the stale-README control is load-bearing. The historical ERC-8275 vector digest (`01d354ec…`), captured-admission checker digest (`d5880500…`) and chronicle vector digest (`c369bd39…`) were independently recomputed and unchanged by these PRs.

A native Windows run of the #100 checker fails its new synthetic substitution control before grading the real identifiers: `Path.write_text()` produces platform-newline bytes while the control hashes LF bytes, so the temporary control reports `DRIFT`. The same PR passes in the isolated Linux/WSL clone. This is a portability/harness defect in the new control, not evidence that the FILE or EXTERNAL classifications are wrong; it is why #100 remains ITERATE.

### PR #99 — mutation-survival

The Linux/WSL independent replay gives 19/19 `mutation-survival-v0` vectors and `CONFORMANT`. The independent self-application of all 22 physical operators gives exactly 18 KILLED, 3 SURVIVED probes and 1 CRASHED probe, with `verified-good` and the expected source ref `e359eff87c2c2cfe4f8cb0456389574716d75992`.

The survivors are not hidden guard failures: `baseline isolation removed`, `observation control keeps mtime` and `multi-line witness precondition removed` are explicitly declared probes. They expose diagnostic/coverage boundaries and are not semantic kills. The `confinement to --dir removed` probe is CRASHED and is not counted as a kill. The guard `absolute file accepted when it points inside --dir` is independently KILLED.

The pre-fix parent `43603d454d00d51a1c451cc085fd3cfde1de778f` accepts an absolute path that points inside `--dir`; its observation control resolves `os.path.join(workspace, absolute_path)` outside the disposable copy and overwrites the real fixture with NUL bytes. At the reviewed head, the same absolute-in-dir case returns `UNVERIFIABLE` with `file_outside_dir` and does not touch the real fixture. Native Windows controls additionally covered positive in-root operation, `..` traversal, mixed separators, drive-qualified paths, sibling-prefix containment, root itself, symlink escape and junction escape. All escape cases were refused with `file_outside_dir`; the positive control was KILLED.

Native Windows execution of the repository's declared `python3` commands was NOT_RUN because `python3` is not on the Windows PATH. This is an environment limitation; the WSL replay is the valid Linux lane. No implementation defect was established.

### PR #89 — CI and container hardening

The action pins resolve to real upstream commits: checkout `11d5960a…`, setup-python `a26af69b…`, setup-node `49933ea…`, setup-bun `0c5077e…`, foundry-toolchain `dba66c2…`, and upload-artifact `ea165f8…`. `bun install --frozen-lockfile` succeeds. A clean no-cache Docker build succeeds and the image runs as UID 10001 / user `app`; `/app` is writable by that user and `/opt/foundry` is not writable. Local runtime imports pass, Bun is 1.4.4, and the image contains Forge, `gh` and `pdftotext`.

The Dockerfile still invokes unversioned `foundryup`; the built image reports Forge 1.10.1 while CI explicitly requests Foundry `v1.5.1`. Therefore the CI action is pinned but the container's Foundry toolchain is not reproducible to the same version. This is the residual ITERATE blocker. Full pip lockfile completeness was not treated as a blocking requirement, per scope.

### PR #104 — review and credit

The documentation diff is internally consistent at the reviewed head. `CONTRIBUTORS.md` attributes findings rather than relabelling authorship, and the rules in `CONTRIBUTING.md` preserve scoped approvals, unresolved-objection boundaries, stacked bottom-up merging and Production HOLD. The live PR state confirms #99 and #100 are open, matching the wording “addressed in”, not “fixed in” or “merged”. No existing contributor record is rewritten.

## ERC-8373 preparation-only note

The public D5 record at `CryptoGeekPT/independent-runs@abc3b835315d2a7b46ea98fb1bcaf841c59dd00d` was located and its README/output pins record normative source `ethereum/ERCs@82c4965764958e97a2d8bcd67e347d8c964bd4f3`, D3 candidates `eb00621c24de47a8e714dcb5053cffb5d4c6b473`, and 8/8 decision/rule comparisons across v1/v2. It remains an upstream/public D5 record, not my recompute-kit replay and not a frozen conformance corpus. The proposed adversarial coverage plan is recorded separately; no vectors are frozen and no formal campaign is launched. The as-of erratum remains pending the separate Zexo PR and pinned erratum record.

## Overall limitation

These are scoped code/document reviews. They do not establish production readiness, complete security, full CI execution, authenticated history completeness, or correctness outside the stated controls. The project remains Production HOLD under the review constraints.
