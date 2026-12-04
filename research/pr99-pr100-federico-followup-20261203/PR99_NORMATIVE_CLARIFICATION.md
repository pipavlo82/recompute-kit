# Minimal identity-preserving clarification for the historical MutationRun format

For artifacts emitted at658c6b18a0edb56da4f3aaf593979db189630023, define mutation_sha256 as the lowercase SHA-256 hexadecimal digest of the UTF-8 bytes of:

```python
json.dumps(
    {k: mutation.get(k) for k in ("file", "find", "replace")},
    sort_keys=True,
    separators=(", ", ": "),
    ensure_ascii=True,
)
```

No BOM or trailing newline is appended; indentation is absent. The three keys are serialized in the order file, find, replace. Other mutation members and their insertion order do not contribute. The input values are decoded JSON values, not their original JSON lexemes. Valid applied mutations use strings; projecting an absent member produces null for hash computation but does not make a malformed mutation executable.

For string values, escape quote and backslash; use the short JSON escapes for backspace, tab, LF, form feed and CR. Other controls and non-ASCII characters use lowercase four-hex \u escapes; U+007F is escaped too. Supplementary characters use UTF-16 surrogate-pair escapes. Do not normalize Unicode, path text, slashes or line endings inside values. ASCII preimage bytes are also their UTF-8 bytes. See digest.ts for an independent implementation of this string/null projection and the exact byte vectors.

This text pins the already emitted bytes; it does not migrate or recompute historical receipts. The newer compact ensure_ascii=False algorithm at77e14eed/a237a83d is a different identity rule. If retained, explicitly distinguish its serialization/version and define legacy verification; do not silently apply it to old v0 artifacts or relabel historical digests. Alternatively preserve the legacy serializer and add only the normative clarification. This review does not prescribe a new system architecture or alter upstream.

Neither this restricted projection nor Python compact JSON is a general implementation of JCS across arbitrary object keys/numbers. Unpaired surrogates are escaped by the historical algorithm but the new strict UTF-8 encoding fails; the digest probe records that behavior without treating those inputs as admitted filesystem mutations.
