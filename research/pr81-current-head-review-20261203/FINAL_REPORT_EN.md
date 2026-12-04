# Independent current-head review: PR #81 and stacked PR #100

AI-assisted independent reproduction by Pavlo/Codex. Local only. Production HOLD.

## Pins and verdicts

- #81: `9c8fe03027e6bb26531ada7ba4ea102d85dd842e` — ITERATE when assessed alone: corpus membership still accepts an unused note.
- #100: `f10a65fb26d4e8466efef672ca57953add1a4fbf` — APPROVE_SCOPED for original unused-note repair and whole-token substitution sensitivity. Not approval of field-level semantic enforcement, security certification, or merging.
- Historical reviewed #100 `4c5ee3e2d99a3744d5b308a9644be4480d523a75` checker bytes are unchanged. The current base and runner were executed afresh in this campaign rather than relying on that equality or upstream CI.
- Both PRs OPEN at acquisition. #100 base exactly equals current #81 head. Only tools/test_documented_identifiers.py differs across that stack. The runner, MCP server and recompute-repo execution restrictions are unchanged across it.

## Independently reproduced

Healthy full identifier sweeps pass on both current heads. A novel documented 0xa7… hash in an unused encode-json vectors field, with suite digest recomputed, is accepted by #81 and rejected by #100. Historical classifications remain 2 DERIVED, 0 PINNED, 1 OUTSIDE_CI, 3 ONCHAIN. No tri-state model changed.

Whole-token campaign: 12 lexical cases; 24 old/current end-to-end observations all match in normal, repeat and Python -O. Separate 65,536 surrounding ASCII/Latin-1 pairs match an independent character-membership oracle. These are lexical properties, not 65,536 semantic suite executions.

Nine additional controls match in normal and -O: intended compare, unused note, membership only, file digest, unrelated assertion, other field/same identifier, other identifier, baseline-red and unrelated RuntimeError. Healthy baselines and repinned substitutions are explicit. DRIFT without repin is rejected. A checker exit 2 is not a semantic refutation. A RuntimeError producing exit 1 is classified SUITE by the existing self-grading runner and can PIN: this is a disclosed attribution limit, not evidence of an intended assertion.

Seven physical mutations: five guard reversions plus substring replacement reversion detected; selection-only reversion SURVIVED because the replacement guard still blocks the attack. Results preserved in both modes. No harness exception is counted as a mutation kill. The survivor is not claimed globally equivalent.

Full native conformance: both current #81 and #100 46/54 PASS, 6 NOT RUN, 2 SKIPPED, process exit 0. These declared exclusions are not passes. The initial #100 run had 44/54 PASS and missing ethers dependency (exit 2); retained in results/pr81-full-initial.log. Reused existing local ethers 6.17.0 for the corrected disposable run. Runner also reports uncovered vector files and unpinned executed files; these existing warnings are retained, not certified away. 176 existing execution allowlist/MCP nonregistration checks pass. This is not a new complete isolation audit or hosted CI certification.

## Remaining wording and real-input limits

PINNED establishes sensitivity of a declared running checker to replacing an exact hex value after baseline success and repinning. It does not establish which occurrence/field was read, an intended comparison, or that the failure was a comparison at all. Membership-only, whole-file digest, another field with the same token and unrelated failure still PIN. Code docstring and success output explicitly disclose this; the PR description and some negative diagnostics retain stronger compares/enforcement wording. Suggested clarification is provided separately; no upstream edits made.

The old six recorded real-suite inputs now yield three PINNED (communication-chain, companion-envelope, erc8275), two correctly rejected 64-hex prefixes of longer calldata (dex, ENS), and an unpinned aggregate-budget identifier. This is not five verified standalone hashes. Author's exact original five inputs were not supplied, so their claim remains NOT_ESTABLISHED for this head. The communication-chain exploratory call uses live service/cast and is not a hermetic guarantee. All exact inputs and observations retained.

## Provenance and preservation

Chuggie (Joseph Angel Lerma) owns the original #81 membership finding and candidate rule. Federico owns the substring counterexample. Merlini implemented the fixes and stated limits. Pavlo/Codex independently reproduced and added adversarial controls. Historical 2,987 payload hashes plus 223 follow-up payload hashes were rechecked unchanged. Historical failures and survivors retained. New source archives are pinned; source license notices remain inside archives.

No upstream change, push, merge, comment, ERC-8404 work or production integration. Results are scoped to supplied independent probes and exact source commits. No full semantic enforcement or operator independence claim.
