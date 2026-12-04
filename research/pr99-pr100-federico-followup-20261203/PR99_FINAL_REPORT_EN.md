# PR99 — independent digest-identity follow-up

**Verdict: ITERATE on serialization compatibility at a237a83dacf88c1fb3934673884e39c50c9cb6bf. Production HOLD.** The previous APPROVE_SCOPED at658c6b18a0edb56da4f3aaf593979db189630023 remains historical and concerned accidental-witness/metadata repairs; it is not silently rewritten into approval of a new digest rule.

## HEAD chronology and scope

At acquisition HEAD was77e14eed36038021661d7cd76a1fe021e0cdc529, base33c00027aefe91975bac247e25e2ee754808d2b7. During review it becamea237a83dacf88c1fb3934673884e39c50c9cb6bf, base9f41eac8ef4d572efc159938bc6b65a0b1819e19. The entire bin/recompute-mutation-survival and conformance/mutation-survival-v0 delta between these two heads is empty. Exact tool/spec/suite SHA-256 values are in provenance/PR99_HEAD_TRANSITION.json. The broader transition changes754 paths; those unrelated base changes were not audited. We reran the digest probe and12/12 native vectors against the closing scoped snapshot rather than claiming whole-base equivalence.

## Attribution and evidence preservation

Federico (@babyblueviper1), review7395612861, identified that “over file/find/replace” does not specify the serialization. Chuggie (Joseph Angel Lerma) authored the earlier residual findings; Merlini authored the fixes. Pavlo/Codex independently computed preimage bytes and tested cross-language implementations, with AI assistance. This is a post-disclosure follow-up, not a cold discovery claim. Public review JSON and source snapshots are preserved. All2987 earlier payload hashes were checked, and prior reports, manifests and ZIPs remain unchanged; HISTORICAL_PRESERVATION.json preserves the full hash lists.

## Independently established serialization

The old implementation hashes a three-field object using Python json.dumps(sort_keys=True), default comma-space and colon-space separators, default ensure_ascii=True, then UTF-8 encoding. The fixed key order is file, find, replace, regardless of inventory insertion order. Extra metadata is excluded. There is no newline or BOM. Values are not Unicode-normalized or path-normalized. Escaping is significant: controls use JSON escapes, non-ASCII and DEL use lowercase hexadecimal escapes, supplementary characters use surrogate pairs.

The acquired/current implementation factors mutation_sha256 into a helper and explicitly uses compact separators and ensure_ascii=False. That fixes the earlier specification ambiguity for new output but **changes the preimage**, including ordinary ASCII mutations. The MutationRun schema still uses recompute-kit.mutation-survival.v0. The source commit can distinguish generations, but an explicit legacy/version verification rule is not supplied by this serializer change.

Independent Python and TypeScript (executed by Bun1.4.4) agree on all55 probe records for both generations. The set is13 synthetic edge cases plus42 historical artifact rows, not55 distinct valid execution scenarios. Cases cover reordered object members, ignored extras, Unicode BMP/astral characters, composed/decomposed forms, quotes, backslash, literal escape text, control characters, DEL, U+2028/U+2029, BOM inside a value, terminal LF inside a value, empty and absent fields, and unpaired surrogate probes. The TypeScript serializer does not import Python or candidate code. Exact actual implementation expressions are evaluated separately and compared to the independent preimages.

All42 historical rows recompute under the legacy algorithm; **0/42 match under the compact algorithm**. These rows repeat the same mutation tuple across scenarios, so this is not42 distinct digest identities. Their files are unmodified. Full preimage hexadecimal bytes, digests, alternate key order, BOM and appended-newline controls are retained.

For file=target.py, find="x = 1", replace="x = 2":

```text
legacy: {"file": "target.py", "find": "x = 1", "replace": "x = 2"}
SHA256: d95aea565cf274b044332897589b44d22e3398801cfc1618c66abd219f4da32c
compact: {"file":"target.py","find":"x = 1","replace":"x = 2"}
SHA256: 9d4a6776a6a164c1335ba62eab8bb00972799e0fff72714e1463cf14bdc44c36
```

Federico's abbreviated example digests are not claimed identical: his comment does not include the exact example mutation tuple. His serialization ambiguity and digest-difference finding are independently CONFIRMED.

## Minimal resolution and limits

PR99_NORMATIVE_CLARIFICATION.md supplies the identity-preserving normative rule for historical artifacts. Keeping the old serializer and specifying it precisely needs no historical digest rewrite. Retaining compact serialization instead requires a distinguishable generation and an explicit legacy-verification rule; changing historical evidence is not a solution. No upstream edits were made.

Current wording correctly distinguishes run attribution from intended assertion attribution. The native12/12 checks remain CONFORMANT, but they do not establish digest compatibility: the serializer mismatch is independently visible despite those green verdict tests. This follow-up does not rerun all nonce/concurrency/MCP tests or certify754 rebased paths. The old inherited-MCP observation must not be automatically applied to the newly rebased head. Unpaired-surrogate failures are out-of-domain probes, not evidence that valid filesystem mutations crash. No push, merge, comment or production change occurred.
