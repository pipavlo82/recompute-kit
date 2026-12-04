# PR #99 independent follow-up — ITERATE

Reviewed HEAD: **9fa9f99f2890b0dcdcb8a73fe9822b4b2bf91e50**. Local research only, 4 December 2026. Production HOLD.

Serialization compatibility and runner framing are repaired. One record-boundary discrepancy remains against the explicit normative LF/one-CR rule. This verdict does not reopen #100, modify upstream, or grant merge approval.

## Exact provenance

| Subject | Commit |
|---|---|
| Original emitted legacy v0 | 658c6b18a0edb56da4f3aaf593979db189630023 |
| Compact / substring implementation | a237a83dacf88c1fb3934673884e39c50c9cb6bf |
| Legacy restored / exact-frame implementation | 38665147774c74c6da8da21bde500da18234e172 |
| Current tail-match implementation | 9fa9f99f2890b0dcdcb8a73fe9822b4b2bf91e50 |
| Federico repair PR #2 head | 0ab03c2beb95369c6f7388ca102b844f4484aba0 |
| Current #70 stacked base | 9f41eac8ef4d572efc159938bc6b65a0b1819e19 |
| Chugar candidate | bce702d215b9d67fc70f01b15cf1f742bf7c9e8f |

GitHub confirms repair #2 MERGED with merge commit equal to reviewed HEAD, and #99 OPEN at the same HEAD at closure. Public discussion and review endpoints were captured. Echo and Federico's latest comments describe the compatibility trade-off. No Chugar comment appeared in the captured #99 issue/review-comment endpoints; his pinned `pr99-exact-witness-and-history` candidate and specification were read instead. His exact-frame proposal is distinguished from Federico's broader tail rule. Upstream-reported counts are not used as independent results below.

## Digest compatibility — VERIFIED within the tested projection

55/55 independent Python/TypeScript legacy preimage and digest comparisons match; current implementation matches all 55. All 42 historical `mutation_sha256` rows match current legacy encoding. Those 42 rows repeat one mutation tuple: they are historical artifact comparisons, not 42 unique digest inputs. The other 13 cover Unicode, control characters, normalization differences, quotes, slashes, BOM inside a value, supplementary characters, unpaired surrogates, empty values and absent fields.

The restricted string/null projection agrees with the published PR99_NORMATIVE_CLARIFICATION.md: sorted file/find/replace keys, comma-space/colon-space, ASCII escaping, UTF-8, no BOM/terminal LF/indentation, decoded values, ignored extra keys, no normalization. Eleven text obligations are recorded in NORMATIVE_DIGEST_MATRIX.json. This is not a general JCS implementation or validation that malformed mutations are executable.

Independently hashed literal ASCII bytes, without calling JSON serialization or candidate digest code:

```text
{"file": "mod.py", "find": "n % 2 == 0", "replace": "n % 2 >= 0"}
88c2e140ff68b93fcc569cb5a3266b5b98c803107a7e5a5978c318d6e43ccc41
```

Historical compact evidence is copied unchanged under historical-compact-evidence. Compact artifacts retain their original schema labels and producing source identity; they are not relabelled or verified under legacy encoding. The source commit is necessary to interpret those old, identically labelled artifacts. New replay artifacts from a237a83 are explicitly version-scoped and are not presented as original historical executions. The original 2,882-file #99 manifest and 223-file follow-up manifest were rehashed unchanged; #100 was not rerun.

## Kill-token behavior and runner compatibility

The independent campaign has 27 cases × 3 versions × 3 outer Python modes = 243 captured observations. All match the predeclared behavior matrix; that number includes known behavior that conflicts with the literal normative record rule, and is NOT a claim of 243 normative passes. Real pytest 9.0.3 and stdlib unittest are run, not only simulated frame strings. `-O` applies to the tool/harness; child pytest/unittest retain their usual invocation.

| Control | a237a83 | 3866514 | 9fa9f99 |
|---|---|---|---|
| Bare token / plain Python assertion | KILLED | KILLED | KILLED |
| Actual pytest / unittest | KILLED | CRASHED | KILLED |
| Longer witness, glued prefix, trailing text/space/tab | KILLED | CRASHED | CRASHED |
| Split stdout/stderr token | KILLED | CRASHED | CRASHED |
| Wrong/missing/stale nonce | CRASHED | CRASHED | CRASHED |
| `log: <token>` at record tail | KILLED | CRASHED | KILLED |
| Token mid-log with following text | KILLED | CRASHED | CRASHED |
| Unrelated RuntimeError whose message ends in token | KILLED | CRASHED | KILLED |
| Token stdout, unrelated failure stderr | KILLED | KILLED | KILLED |
| Exit 0 with token | SURVIVED | SURVIVED | SURVIVED |

Current CR/LF-containing witnesses are UNVERIFIABLE before mutation execution. Genuine CRLF-terminated tokens pass. The artifact preserves CRASHED separately from KILLED and run-level UNVERIFIABLE. A captured token from the first actual mutant is rejected on the second: KILLED, then CRASHED, aggregate exit 2. Sixteen concurrent runs use 48 distinct nonces; caller-provided nonce is not inherited.

The accepted unrelated-error/log-tail cases are consistent with the declared **run attribution** limit: code participating in this run can read and emit its nonce. They do not establish intended assertion execution or semantic causation. The repair broadens framing deliberately; this is not automatically a new assertion-attribution regression. No isolation or resistance to a malicious suite with access to its own nonce is claimed.

The normative spec's “Whole-line match” subsection explicitly defines a space/tab-delimited tail and says a token **mid-line** does not count; read together, it permits `embedded_in_log` when the token ends the record. It is sufficiently explicit on that distinction. CLI docstring line 48 still says a token “inside a log line” does not count, without that qualifier; other comments retain “whole output line” shorthand. Align those descriptions with the normative tail rule.

## Remaining finding F01 — record boundary normalization

Spec line 83 says each stream is split on LF with **one** trailing CR removed. Two code paths implement a broader relation:

1. `bin/recompute-mutation-survival:105` uses `subprocess.run(..., text=True)`, which converts bare CR and CRLF into LF before token matching.
2. Line 124 uses `rstrip("\r")`, removing all trailing CR characters rather than one. This also differs in a direct helper call, independently of subprocess decoding.

Minimal raw record:

```python
sys.stdout.buffer.write((token + "\rtrailing").encode())
sys.exit(1)
```

The literal LF/one-CR oracle sees trailing data and rejects; current capture converts it to `token + "\ntrailing"`, accepts the first normalized line, and the full unchanged CLI reports KILLED / verified-good / exit 0. A second example `token + "\r\r\n"` is also accepted although removing only one CR leaves an extra CR. `record_probe.py` records raw bytes, independent raw-capture output, normative expected acceptance and actual capture/parser output. Full CLI cases live in results/review/controls. Both observations repeat across outer normal/repeat/-O runs and occur already at 3866514; they are not newly introduced by Federico's runner repair.

This is a concrete discrepancy with the literal record grammar, not a nonce freshness bypass or proof of assertion attribution. Resolve it by preserving the documented record boundaries and removing exactly one terminal CR, or explicitly defining a different normalization contract with corresponding positive/negative vectors. Retain the current evidence; do not silently change the oracle. Until that choice is explicit and reproduced, the exact-head verdict is **ITERATE**.

## Regressions, physical mutations and stack

- Current corpus: 16/16 CONFORMANT in normal, repeat and optimized runs.
- Current corpus with a237a83 executable: five failed vectors (legacy literal, changed reason wording, witness-prefix, split-stream, glued-prefix); not all five are distinct semantic defects. With 3866514 executable: unittest-message fails as CRASHED. Raw failures retained.
- Self-check: 16/16 declared guards KILLED, three declared probes SURVIVED, zero CRASHED: baseline isolation, mtime restoration, multiline-witness precondition. These remain native coverage gaps; no survivor is hidden.
- Seven own physical reversions detected by structured expected behavior; zero harness errors counted as kills. The multiline precondition survivor becomes detectable with a new control distinguishing UNVERIFIABLE from CRASHED, even though both give exit 2. Six historical physical regressions also detected; the mtime probe is caught by the historical metadata-only control. Baseline-isolation probe is not newly closed here. These overlapping campaigns are reported separately, not summed into a unique coverage score.
- Historical #17/#70/current #99 controls: 153/153 observed results reproduced, including metadata-only access, wrong file, read-without-execution and different-version execution. Observation remains content-control sensitivity, not execution tracing. All historical expectations and initial failures remain intact.
- Three mutation regression scripts, nonempty self-grader test, wired-tests and execution allowlist test pass. Full conformance: 47/55 PASS, 6 NOT RUN, 2 SKIPPED, exit 0. The declared exclusions and unpinned-execution diagnostics are not passes or certification.
- Current #70 is an ancestor; the diff is confined to the mutation tool and its suite. Runner, MCP server, recompute-repo and allowlist-test bytes match #70 exactly. Actual SDK probe in the prior pinned network-none Docker image passes 11/11, with subprocess/DNS recorders replacing real execution. Existing allowlist tests pass. No untrusted repository execution or new authorization path was introduced by this review.

## Attribution, evidence and limits

Chugar (Joseph Angel Lerma): whole-line finding/candidate and original observation/witness work. Federico: serialization finding and pytest/unittest compatibility repair. Pavlo: byte-exact v0 clarification and historical digest evidence. Merlini/Echo: implementation and integration. This follow-up is AI-assisted independent recomputation, not an independent human cold reading or security certification.

All snapshots, logs, literal bytes, fixture sources, physical mutants, schemas' historical labels, failures and survivors are retained. Dependency setup initially found pytest absent; a separate venv was created and pytest 9.0.3 installed. This setup observation is not a product failure. No upstream code edits, push, merge or comments. Production HOLD.
