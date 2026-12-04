# PR100 — independent token-boundary follow-up

**Verdict: APPROVE_SCOPED at4c5ee3e2d99a3744d5b308a9644be4480d523a75** for the substring boundary repair and the narrowed substitution-sensitivity claim. Base remains83afb9882458c073fd23b1aa0a674c8bd88b5063. This does not establish field-level enforcement or authorize merge/deployment. Production HOLD. The earlier ITERATE atcb532bfd76ea8963dea78ab6b97db3d96f27600c remains a historical verdict on different bytes.

## Attribution

Federico (@babyblueviper1), review7395629703, supplied the note-hash/longer-compared-value counterexample and proposed the whole-hex-run boundary regex. Chuggie (Joseph Angel Lerma) owns the original membership/enforcement finding; Merlini authored the patch and narrowed wording. Pavlo/Codex independently reproduced the old/new behavior, boundary oracle and physical regressions with AI assistance. This follow-up credits the disclosed findings and does not claim first discovery.

## Confirmed repair

The old head matches bare hex as a substring both when selecting vector files and when replacing occurrences. With unused_note="0x"+"34"*32 and a compared64-byte value beginning with that32-byte value, the note falsely pins because substitution changes the longer compared value too. We reproduce this through the unchanged pinned_by_substitution function and actual runner: old true, new false. The modified vectors digest is recomputed; a missing re-pin gives DRIFT and is not accepted. Healthy baselines pass.

The current helper implements Federico's exact proposed rule in selection and replacement:

```python
re.compile(r"(?<![0-9a-fA-F])" + re.escape(bare) + r"(?![0-9a-fA-F])", re.I)
```

Twelve direct boundary cases match an independent character-scanning oracle: whole prefixed/bare values, uppercase, prefix/suffix/middle of a longer hex sequence, adjacent hexadecimal digits, nonhex delimiters, multiple occurrences, long-plus-separate-note and a short address. A supplemental65536 ASCII/Latin-1 surrounding-character pairs has0 mismatches. These are lexical property checks, not65536 end-to-end checker executions or proof of JSON field identity. Nonhex delimiters intentionally delimit hex runs; the regex is not a JSON string parser.

Twelve synthetic checker scenarios across old/current heads yield24/24 expected observations, reproduced under Python-O. Full and bare/uppercase compared tokens still pin; prefix/suffix/middle note cases and longer-value-only cases no longer pin. Every occurrence of the complete token is still replaced together. Same historical accounts remain2DERIVED,0PINNED,1OUTSIDE_CI,3ONCHAIN. The admission/classification runner and tri-state model are not changed by this follow-up.

## Limits remain distinct from the substring repair

Membership-only checking still pins if the substituted full value is the membership criterion. A checker reading a different field with the same complete identifier still pins. Whole-file digest checking still pins. An unrelated RuntimeError triggered by the substituted value still receives runner-kind SUITE and can pin. A genuinely different untouched identifier does not pin. These observations do not refute the narrow lexical repair and are not new regressions.

Current top-level documentation now says PINNED establishes sensitivity to the exact value, explicitly not which field or comparison reacted, nor whether the red is a comparison failure. That wording addresses the prior overclaim sufficiently for this scoped approval. Do not use token boundaries as evidence of exact-field comparison, intended assertion execution, independent source truth or authorization.

## Physical regressions and survivor

Reverting substitution to substring replacement is KILLED by the prefix-note counterexample, with structured evidence and no runtime-error kill. Reverting only file selection to substring matching **SURVIVES the end-to-end PINNED checks**, because the unchanged boundary-aware replacement independently refuses to alter the longer value. Preserve this survivor; do not call it a full semantic-equivalence proof. A separate isolated selection trace detects its effect: healthy performs0 downstream substitution calls for a long-only file, reverted selection performs1, but both final pins are false. Thus the component contract differs even though tested final verdicts are protected by the second boundary.

No broader field-level repair is claimed. No upstream edit, push, merge or automatic message occurred. See token-results/, token-results-optimized/, boundary-results/ and the explicit reproduction commands.
