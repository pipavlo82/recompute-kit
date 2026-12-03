# PR #99 — independent repair validation

Reviewed HEAD **658c6b18a0edb56da4f3aaf593979db189630023**; requested abbreviation658c6b1 resolves exactly and live HEAD remained unchanged at closing. Stacked parent/base **33c00027aefe91975bac247e25e2ee754808d2b7** (#70). Review date2026-12-03. **APPROVE_SCOPED** for the accidental-witness and size/mtime-only observation repairs. This is not approval to merge the old stack into main or deploy it. **Production HOLD.**

## Evidence and attribution

Chuggie (Joseph Angel Lerma, @chugarchugarr) authored the original residual findings; Merlini authored this repair. Pavlo/Codex independently reproduced and extended the controls, with AI assistance. Prior publication commit5077a1551a8637fd12c866ec7c55fca1895f5a3e and immutable evidence ZIP SHA-256 ae7ada2cf29c87349c277d6ab7cd0d1cf4033a05874fa53ef53b4b9f6a821b34 were checked locally; originals were not changed. Reviewed old17 fa68f66e45dc8be0888ca02f79bfb5ad17fd1a27 and old70 snapshots are included. No security certification is claimed.

## Confirmed narrow repairs

17 independent controls ×3 heads ×normal/repeat/optimized = **153/153 expected observations**. These counts include reproducing documented limitations, not153 security passes. The intended plain assertion, unrelated exception with witness text, stdout witness followed by unrelated death and different assertion using the same plain witness all reproduce old false KILLED outputs. PR99 reports CRASHED/UNVERIFIABLE exit2 for these plain-witness cases. A migrated semantic assertion with this run's token yields KILLED/exit0. A no-witness crash remains CRASHED/exit2. This proves the breaking change: a previously legitimate plain-witness suite must migrate, or becomes unverifiable rather than passing. No unrelated suites were silently rewritten.

Size-only and mtime-only fixtures execute vendor.py rather than target.py. PR99's equal-byte-length NUL control preserves mtime and produces not_observed. Own fixtures log only stat metadata and the nonce in the final campaign; metadata-only test logic does not read target bytes. Source review and physical size/mtime guard removal corroborate the observed boundary. Each target remains unchanged after the tool exits.

## Nonce versus semantic attribution

All **144 sequential PR99 invocations** observed fresh nonempty32-hex nonces; no caller-supplied nonce propagated. Sixteen concurrent tool invocations generated48 distinct baseline/control/mutant nonces and returned the expected healthy result. A token captured from the first mutation reused by the second gives KILLED then CRASHED, aggregateUNVERIFIABLE/exit2. Missing and wrong-token controls fail closed. These are finite experimental freshness observations, not proof that random collisions are impossible.

A correct token printed by an unrelated RuntimeError, by a different assertion falsely labelled A, or to stdout immediately before unrelated death **still yields KILLED/verified-good**. The actual intended assertion does not run in these controls. Thus the nonce establishes current-run output provenance under a trusted suite, not semantic assertion identity. Merlini's normative scope paragraph explicitly acknowledges malicious/misdeclared token emission; this is a **confirmed documented limitation, not a newly introduced regression**. Source wording saying that only the intended assertion can read/emit the nonce is nevertheless too strong. Replace it with a statement about code in that process possessing the current nonce. The label KILLED is supportable only under the suite author's correct assertion-declaration premise, not as independently established semantic attribution.

42 emitted mutation digests were independently recomputed over file/find/replace and matched. The digest does not bind an assertion identity, executed code trace or nonce into the result row. It must not be promoted to such evidence.

## Observation versus execution

Wrong-file/vendor-only access stays not_observed. Reading target content to reject NUL while executing vendor.py passes the observation control but produces SURVIVED for the actual mutant. Reading the changed bytes while executing another version and printing the correct token produces KILLED. These controls independently confirm the disclosed absence of execution tracing. Neither mutation application, content access nor run-token emission alone proves that the mutated semantic subject executed. No architecture change is proposed here.

## Native guards and independent physical regressions

Native check.py:12/12 normal, repeat and outer Python-O; child commands remain whatever the unchanged upstream checker invokes (not every child is claimed optimized). Native self-check: **11 guards KILLED, two probes SURVIVED, zero CRASHED**. Preserve both probes: baseline isolation removed and mtime-restoration removal. The original mtime probe survives its original corpus; our independent mtime control detects it. These are separate coverage statements, not a rewritten historical result.

Three original regression scripts pass: test_mutation_survival_self_check, test_mutation_survival_cache_precondition, test_mutation_inventory_nonempty. Own six physically changed tools are detected: witness-only kills, any-nonzero kills, size drift, missing mtime restore, fixed nonce and caller nonce forwarding. All return readable contract artifacts; no tool crash or runtime error is counted as a kill. The missing-mtime mutant changes the structured result from not_observed to CRASHED; detecting that classification mismatch is distinct from counting the child failure as a semantic kill. Raw changed source, stdout, stderr and expected observations are retained.

## Stack and MCP boundary

The repair is one commit directly on #70 and changes only mutation-survival implementation/fixtures/specification. MCP server and repo runner bytes match #70. However, #70 predates the restrictions in the previously reviewed main26d95c722880e86f91473afdff6ad489ec8d5576. At exact PR99 HEAD the actual SDK still registers recompute_repo and lacks the newer argument/host gates: **10 negative controls fail, one mock positive passes**. The recorded main comparator passes11/11. Calls use a fake executor/DNS and network-none Docker; no untrusted repository command was executed.

This is inherited stack state, **not an MCP regression introduced by PR99**. Main's restrictions are not certified preserved by reviewing this old-base tree. Any later integration must retain and retest them on the resulting exact HEAD. That integration and global run_conformance43/55 author claim are NOT_EXECUTED here. #81/PINNED is explicitly outside this report and is reviewed separately as PR100.

## Initial errors and limits

The first campaign had six expectation mismatches: mtime-only cases on old17/70 were predicted SURVIVED but actually CRASHED because applying the real mutant also changes mtime. The hypothesis was wrong, not the implementation result. Initial script,153 raw observations and summary are preserved under initial_campaign.py and initial-controls/. The final expectation is CRASHED on oldheads; final logger no longer reads content merely for diagnostics. No upstream file was edited. Discovery had a nonexistent guessed filename and a shell-quoting grep failure before substantive checks; neither is evidence of a product defect.

No push, issue, comment, merge, permission-path change or deployment occurred. Full upstream CI, unlimited adversarial safety and authenticated semantic execution remain NOT_ESTABLISHED. See FINDINGS_MATRIX.json and REPRODUCE.md.
