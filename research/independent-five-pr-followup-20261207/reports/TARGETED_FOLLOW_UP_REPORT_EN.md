# recompute-kit — Targeted Follow-up Review

Review date: 2026-12-07  
Reviewer: Pavlo Tvardovskyi (`pipavlo82`)  
Repository: `trustless-ai/recompute-kit`

This is an additive follow-up to the five-PR review. The original evidence package and all previous reports remain unchanged.

## Scope and provenance

PR #89 was reviewed at the requested exact commit `f4fe149ddbb03054afe3b8ae81cc0dcffb8f1743`, whose base is `ab476e19441fd97a7aa5c2d19d83685be60e74fd`. The live PR subsequently advanced to `d30de86ee5ce5c5d0eeb70921ae6640231d7e9bb`; that newer commit is recorded but not included in this verdict.

PR #100 was reviewed at `131bdbad6c943099236e86cbacdf6636008fe6ff`, base `9c8fe03027e6bb26531ada7ba4ea102d85dd842e`.

## PR #89 — exact f4fe149 follow-up

### Docker rebuild and runtime

A clean no-cache build of the exact f4fe149 worktree completed successfully:

```text
docker build --no-cache --progress=plain -t recompute-kit-pr89-f4fe149-review:20261207 <f4fe149-worktree>
```

The resulting image identifier was `recompute-kit-pr89-f4fe149-review@sha256:38106c1e0eb52fdb1637474e763ce7bb8384d1ce1da63070cf7985243f47d14b`.

The Dockerfile uses `ARG FOUNDRY_VERSION=v1.5.1`, installs with `foundryup --install`, and checks `forge --version` during the image build. The clean image reported:

```text
uid=10001
user=app
forge Version: 1.5.1-v1.5.1
bun=1.4.4
python=Python 3.12.16
mcp_import=PASS
app_write=PASS
foundry_path_writable=DENIED
forge_version_assertion=PASS
```

The previous runtime controls therefore remain satisfied: non-root UID, writable application directory, non-writable Foundry installation path, Python/MCP availability, and the requested Forge version.

### CI/image guard defect

At f4fe149, `.github/workflows/conformance.yml:155` selects the first matching `version: v…` line:

```sh
ci="$(sed -n 's/^ *version: *\(v[0-9][0-9.]*\).*/\1/p' .github/workflows/conformance.yml | head -1)"
```

The actual image value is read from `Dockerfile:24`.

Two physical disposable workflow copies confirmed the guard is not selecting the version associated with `foundry-toolchain`:

| Disposable case | Unrelated earlier version | Actual foundry-toolchain version | Image ARG | Naive guard | Semantic oracle |
|---|---:|---:|---:|---:|---:|
| False rejection | `v9.9.9` | `v1.5.1` | `v1.5.1` | exit 1 | exit 0 |
| False acceptance | `v1.5.1` | `v1.10.1` | `v1.5.1` | exit 0 | exit 1 |

The false-acceptance case demonstrates that the guard can report agreement while the actual Foundry action version and Docker image version disagree. The false-rejection case demonstrates that an unrelated earlier version can reject a correct Foundry pairing. The corrected semantic oracle selected the `version:` line following the `foundry-toolchain` step.

### Scoped verdict

**ITERATE for f4fe149.** The Docker pin itself is independently verified, but the CI/image mismatch guard is semantically unsound. The live `d30de86…` commit is not included in this review; no verdict is made for that newer HEAD.

## PR #100 — native newline follow-up

The exact source file at `131bdba` has SHA-256 `2257c1861ea60e1f2d19ec48df70947abbeeb34e55b40bde68ed549c42f81a6e`.

Relevant lines are:

```text
241: vf.write_text(new, encoding="utf-8")
331: (d / "vectors.json").write_text(vec, encoding="utf-8")
340: "sha256": hashlib.sha256(vec.encode()).hexdigest()
367: (_pd / "vectors.json").write_text(_pvec, encoding="utf-8")
376: "sha256": hashlib.sha256(_pvec.encode()).hexdigest()
```

### Minimized byte counterexample

The disposable vector text has 218 expected LF-only bytes and 8 LF characters. Its expected SHA-256 is:

```text
0d01b292f9fd1447b386d5871b3552bbc77e25a318c5001ebe73977872dbee71
```

On native Windows, the line-331-style default `Path.write_text(..., encoding="utf-8")` produced 226 bytes: 8 CR characters, 8 CRLF pairs, and a different actual SHA-256:

```text
08fe6e1dd4350998adee7b2398a91d78b3ad2ca282749c877912c48a7a00add7
```

The resulting control output is `pinned-control-v0: DRIFT`. The full checker exited 1 with:

```text
the declaring check does not pass unmodified (pinned-control-v0: DRIFT), so a red after substitution would prove nothing
```

The same disposable write using `write_bytes(expected_bytes)` produced 218 bytes, zero CR characters, 8 LF characters, and the expected digest. An explicit text write with `newline="\n"` produced the same LF-only bytes and digest. These tests modified disposable files only.

### Substitution path

Line 241 performs the same platform-sensitive operation after replacing a token. In the minimized Windows fixture, the pre-write file was 23 LF-only bytes with SHA-256 `080d51f49b27c73d17f51f3b808515a425d16218aa40021eed2ca1d204e59224`. The line-241-style default write produced 27 bytes with 4 CRLF pairs and SHA-256 `022e32a7595916ead7261c556884ce4b4c1f700e736d61206c50bf1da4b6ce96`; it therefore drifted from the LF preimage. On Linux/WSL, the corresponding post-substitution file remained LF-only, with SHA-256 `6d82ab8ab7767823287782f892896bb80ee87e2b7552be54ea539a875cf537cd`, and no newline-induced drift.

### Cross-platform controls

| Lane | Full checker | Default writer | `write_bytes` | `newline="\n"` |
|---|---|---|---|---|
| Native Windows Python 3.12.10 | exit 1; `pinned-control-v0: DRIFT` | 226-byte CRLF drift | expected 218-byte digest | expected 218-byte digest |
| Linux/WSL Python 3.12.3 | exit 0; 15 identifiers accounted for | expected 218-byte digest | expected 218-byte digest | expected 218-byte digest |

### Scoped verdict

**ITERATE.** The FILE/EXTERNAL logic and Linux replay remain healthy, but the synthetic substitution controls and the line-241 substitution path are not portable across native Windows and Linux because default `Path.write_text` newline translation changes hashed bytes. The portable repair should write the exact bytes being hashed, or use an explicit `newline="\n"` policy, in disposable control generation and substitution writes. No committed blob or upstream file was changed.

## ERC-8373 preparation-only record

The expanded D3 candidate revision was recorded from public `babyblueviper1/invinoveritas@a41525c4459078c7b3816ef9fc31263ba1224e68`, path `examples/erc8373-d3-candidates`. The public source contains 14 candidate cases across two profiles; its author reports 28/28 comparisons over five result fields: `decision`, `rule`, `evidence`, `resolved`, and `resolution_reason`.

This remains **UPSTREAM_CANDIDATE_ONLY**. It is not an independent replay, frozen vector revision, D5 classification, or formal adversarial campaign. The next gate is the new D5 classification and group freeze. No formal ERC-8373 adversarial campaign was started.

## Nonclaims

This follow-up does not establish correctness of the live #89 `d30de86…` HEAD, production readiness, complete CI execution, or full security. The original evidence package remains frozen and unchanged. No upstream code, PR, formal approval, merge, publication, or deployment was performed.
