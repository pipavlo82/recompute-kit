# Recompute-kit five-PR independent review — additive publication

This directory publishes the five-PR independent review and its two additive
follow-ups. It is additive to the historical publication at
`research/independent-four-pr-review-20261203`; that directory and all files
already present there are preserved byte-for-byte.

The final follow-up reviewed exact PR heads for #100, #89 and #99 and records
the five-PR matrix for #81, #100, #89, #99 and #104. The review is scoped to
the pinned commits and evidence listed in `machine/SOURCE_PINS.json`.

## Verdicts

| PR | Reviewed HEAD | Verdict |
|---|---|---|
| #81 | `9c8fe03027e6bb26531ada7ba4ea102d85dd842e` | `ITERATE` |
| #100 | `ebf2628044d2bdeb433865edf4bd65484a459445` | `APPROVE_SCOPED` |
| #89 | `d30de86ee5ce5c5d0eeb70921ae6640231d7e9bb` | `APPROVE_SCOPED` |
| #99 | `d91bb75371c0a95af5346b3970a5a81efc414e61` | `APPROVE_SCOPED` |
| #104 | `e9bae4371e0d6a6c70123212c6c97b628df284c1` | `APPROVE_SCOPED` |

These are textual, scoped review verdicts. No GitHub formal approval, merge,
issue closure or upstream modification is implied. Production remains `HOLD`.

## Contents

- `reports/ORIGINAL_FIVE_PR_CONSOLIDATED_REVIEW_EN.md` — readable original report.
- `reports/TARGETED_FOLLOW_UP_REPORT_EN.md` — prior additive #89/#100 follow-up.
- `reports/FINAL_FOLLOW_UP_REPORT_EN.md` — final additive #100/#89/#99 follow-up.
- `reports/ORIGINAL_REPRODUCE.md`, `reports/TARGETED_REPRODUCE.md` and
  `reports/FINAL_REPRODUCE.md` — exact reproduction instructions.
- `machine/SOURCE_PINS.json`, `machine/RESULTS.json` and the ERC-8373 D5
  preparation record.
- `VERDICT_MATRIX.json` — machine-readable five-PR verdict matrix.
- `artifacts/` — the original five-PR archive and both additive follow-up
  archives, copied without modification.
- `SHA256SUMS` — exact manifest for every publication file except the manifest
  itself.

## Verification

From a fresh clone, run:

```powershell
python -B research/independent-five-pr-followup-20261207/verify_publication.py
```

The verifier checks exact manifest coverage, SHA-256 values, archive sizes and
ZIP CRCs. It does not execute upstream code or mutate upstream repositories.

## Nonclaims

The package does not claim production readiness, complete security, complete
authenticated historical state, or approval of unreviewed future commits. The
ERC-8373 formal adversarial campaign remains pending group freeze.
