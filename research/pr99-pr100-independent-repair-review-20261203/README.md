# Independent repair reviews: PR99 and PR100

These are the immutable 2026-12-03 evidence packages, published after the local reviews were completed. Historical reports correctly state that no publication had occurred at review closure; this wrapper records the later authorized publication. **Production HOLD. No merge or deployment approval.**

| Review | Exact reviewed HEAD | Disposition | Evidence |
| --- | --- | --- | --- |
| PR99 | `658c6b18a0edb56da4f3aaf593979db189630023` | APPROVE_SCOPED: accidental-witness and size/mtime repair only | [Report](pr99/FINAL_REPORT_EN.md), [ZIP](pr99/PR99_INDEPENDENT_REPAIR_REVIEW.zip) |
| PR100 | `cb532bfd76ea8963dea78ab6b97db3d96f27600c` | ITERATE on PINNED evidence wording; original unused-note repair confirmed | [Report](pr100/FINAL_REPORT_EN.md), [ZIP](pr100/PR100_INDEPENDENT_REPAIR_REVIEW.zip) |

Chuggie (Joseph Angel Lerma, @chugarchugarr) authored the original findings; Merlini authored the repairs. Pavlo/Codex performed AI-assisted independent reproduction and adversarial testing. No unaided-human review or security certification is claimed. The supplied source snapshots preserve their CC0-1.0 notices; original attribution and historical failures are retained. Own research contributions follow the repository's CC0-1.0 dedication.

PR99's disclosed nonce/observation limits are not reclassified as new regressions. Its old stacked base predates main's MCP restrictions; no approval of main integration follows. PR100 substitution sensitivity does not necessarily establish exact-field semantic comparison. The literal five-hashes claim is partially confirmed: two of our exploratory inputs are calldata prefixes, explicitly labelled as such.

## Verify and reproduce

Use Linux with Python3.12, Git and Bun1.4.4 on PATH. A fresh virtual environment is recommended:

```sh
python3 -m venv /tmp/repair-review-venv
/tmp/repair-review-venv/bin/pip install -r requirements-replay.txt
/tmp/repair-review-venv/bin/python replay_publication.py /tmp/repair-review-results
```

The output directory must not already exist. The wrapper verifies the publication manifest, both ZIP digests, every original payload and exact ZIP/extracted-byte identity before running the unchanged research scripts. It compares stable observations; random nonces and absolute paths are intentionally not compared byte for byte.

Default replay covers PR99's153 observations,16 concurrent invocations,token reuse and6 physical mutants; PR100's9 synthetic scenarios and5 physical mutants, normal/-O, plus the historical unused-note construction. It does not repeat Docker/MCP or live ENS exploration. Their historical evidence and independent reproduction instructions remain in [PR99 REPRODUCE](pr99/REPRODUCE.md) and [PR100 REPRODUCE](pr100/REPRODUCE.md). Hosted research CI has this same scope, not full upstream CI certification. The live exploratory result is not an offline guarantee.

Original ZIP SHA-256:

- PR99: `b2ad780f1e12efcc70a8a01f56190fe1068491f719588a83212ede9651216a1f`
- PR100: `e8592e37fe8dfa90c738052246ff75d2d1db88bf83d88283ea2a0b1d975fe529`

Original manifests remain under each review. The outer SHA256SUMS covers all publication files except itself. PUBLICATION_AUDIT.json records provenance/license and secret-pattern checks; pattern scanning is not a universal proof of secret absence. Local diagnostic paths and test nonces are research provenance, not credentials. REVIEW_COMMENT_EN.md files are drafts only; publishing the evidence does not send those comments.

This branch starts from prior review publication5077a1551a8637fd12c866ec7c55fca1895f5a3e. It does not alter that review, any upstream PR, production code or existing workflow.
