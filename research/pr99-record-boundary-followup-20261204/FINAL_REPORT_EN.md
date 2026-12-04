# PR99 publication addendum: exact-head ITERATE

Reviewed and live at publication preparation: **9fa9f99f2890b0dcdcb8a73fe9822b4b2bf91e50**. Original detailed report: historical/FINAL_REPORT_EN.md. Original 3,095 manifested payloads and ZIP are byte-identical; failures, compact-schema labels and all three native probe survivors are preserved. This additive package does not alter upstream or reassess #100.

| Claim | Classification |
|---|---|
| Digest compatibility | VERIFIED in the 55-input / 42-historical-row scope |
| Runner compatibility | VERIFIED for plain Python, pytest9.0.3, unittest and recorded framing controls |
| CR normalization discrepancy | CONFIRMED against literal LF / one-terminal-CR specification |
| Assertion-level attribution | NOT_ESTABLISHED |

## Exact normalization layer

At reviewed bin/recompute-mutation-survival:105, subprocess.run(..., text=True) asks Popen.communicate to decode and translate newlines. CPython3.12.3's Popen._translate_newlines first decodes bytes, then replaces CRLF with LF and bare CR with LF. NORMALIZATION_LAYER.txt preserves the actual runtime function. The shell, fixture and emitted bytes are not the source of this translation. At line124, attributed_kill additionally uses rstrip(CR), removing all terminal CRs, independently of subprocess decoding.

For raw output `RECOMPUTE-KILL:nonce:rule-A` followed by hex `0d747261696c696e67` (CR + trailing), no LF record ends with the token. The literal normative result is CRASHED / UNVERIFIABLE / exit2. Current text capture produces `token + LF + trailing`; it scores KILLED / verified-good / exit0. Exact raw stdout/stderr hex, captured strings and expected/observed results are in repair-results/RAW_LAYER_COUNTEREXAMPLES.json. The fixed nonce is a deterministic layer probe; the complete CLI fixture under counterexample/ obtains a fresh nonce from its own run. Full CLI outcomes are retained separately in repair-results/COMPATIBILITY.json and their artifacts. A second counterexample has two CRs before LF.

## Narrow proposed repair, not applied upstream

PROPOSED_REPAIR.patch captures subprocess output as bytes, then decodes with io.TextIOWrapper(..., newline=""). This retains the existing default encoding and strict decode-error policy while preserving CR and LF bytes as characters. The streams still have a separating LF. The token parser removes exactly one terminal CR. It does not loosen nonce checking, permitted space/tab framing, witness validation, baseline/observation preconditions, exit precedence or digest encoding.

The patch deliberately implements the existing literal record contract. It does not add a new architecture or schema. An alternative would be an explicit normative normalization change; that would need its own review and must not be silently substituted for the recorded rule.

Candidate results: **54/54** full CLI observations (27 cases, normal and outer -O), including actual plain Python/pytest/unittest, CRLF, exact and framed tails, trailing data, stdout/stderr split, wrong/stale/missing nonce, multiline witnesses and exit0. All **55/55** digest inputs remain unchanged. Independent historical campaign **153/153**, 16 concurrent runs, stale-token reuse and six historical physical regressions reproduce. Current native corpus **16/16** passes against the isolated candidate. Two physical repair reversions (newline normalization restored / strip-all-CR restored) are both detected by valid structured outcomes, not harness crashes. Raw and helper-level tests isolate the two mechanisms.

The candidate continues accepting `log: <token>` and an unrelated exception with a correctly delimited current-run token at the tail, and a stdout token with an unrelated stderr failure. That preserves the agreed run-attribution boundary. It does not prove the intended assertion fired. CRLF remains accepted. Historical/native survivors are not reclassified as killed by these two additional repair tests; native self-check anchors were not rewritten to claim a new candidate self-check score.

## Historical regression and publication boundaries

The original reviewed-head results remain: 55 cross-language inputs,42 historical rows;16 vectors in three modes;16 guards killed/3 probes survived;153 historical observations;47/55 full conformance passes,6 NOT RUN,2 SKIPPED;11/11 actual SDK MCP controls with mocked execution. Hosted research replay repeats the original offline token/digest/historical campaigns and the new candidate campaigns. It does not re-run full native conformance or Docker isolation, and is not upstream CI certification. The original report records those separate local checks and limitations.

This is AI-assisted research. Chugar owns the whole-line finding, Federico the serialization finding and runner compatibility repair, Pavlo the byte-exact v0 clarification and historical digest evidence; Echo/Merlini implemented/integrated the upstream changes. The current CR-boundary follow-up is our independent reproduction. Publication is in Pavlo's separate research directory only. No upstream modification, merge or automatic message. Production HOLD.
