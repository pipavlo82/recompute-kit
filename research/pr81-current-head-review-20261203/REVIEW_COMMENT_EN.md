Independent replay at #100 f10a65fb26d4e8466efef672ca57953add1a4fbf, stacked on #81 9c8fe03027e6bb26531ada7ba4ea102d85dd842e: APPROVE_SCOPED for unused-note repair and exact-token substitution sensitivity. Current #81 alone still accepts the unused-note counterexample. Both healthy controls pass.

24/24 old/current observations match in normal/repeat/-O; 9/9 additional controls match in normal/-O. Six of seven physical mutants detected; the selection-revert survivor remains documented, not counted as a kill. Both current full conformance runs give 46/54 pass, 6 not run, 2 skipped; existing MCP/allowlist checks pass.

Please align the PR description's 'compares' language with the narrower code docstring: PINNED shows sensitivity to substitution of an exact value, not field-level enforcement or assertion attribution. Membership-only, whole-file digest and unrelated failures can still PIN as disclosed. Our historical six real probes now produce three full-token positives, two rejected calldata prefixes and the negative aggregate control; this does not verify the earlier literal five-hash claim without exact author inputs.

Credit to Chuggie for the original finding, Federico for substring matching, and Merlini for the repair. No merge sign-off beyond this stated scope. Production HOLD.
