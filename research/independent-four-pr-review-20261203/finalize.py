from pathlib import Path
import json,hashlib,zipfile,subprocess,datetime
R=Path(__file__).resolve().parent
def put(n,s): (R/n).write_text(s if isinstance(s,str) else json.dumps(s,indent=2)+'\n',encoding='utf-8',newline='\n')
pins=json.loads((R/'acquisition/PINS_LINUX.json').read_bytes())['pins'];reb=json.loads((R/'REBASE89.json').read_bytes())
findings=[
 {'id':'F17','pr':17,'status':'CONFIRMED','category':'semantic-witness-attribution','disposition':'ITERATE','finding':'Unrelated RuntimeError plus declared witness is KILLED. Own stdout-token/unrelated-exit and different-assertion/same-text controls also yield KILLED. Text matching does not identify the intended assertion or bind its semantic refutation to the mutation/execution.','evidence':['logs/chuggie-pr17-normal.log','independent/NATIVE_CONTROLS.json']},
 {'id':'F70','pr':70,'status':'CONFIRMED_SCOPED','category':'execution-subject-binding','disposition':'ITERATE','finding':'A metadata-only length preflight goes red under destructive observation while a vendor-only semantic test remains green under the actual mutation. SURVIVED is emitted without demonstrating execution of the mutated source. This refutes semantic-execution attribution, not the narrower fact that file metadata affected the probe.','evidence':['logs/chuggie-pr70-normal.log','independent/NATIVE_CONTROLS.json']},
 {'id':'F81','pr':81,'status':'CONFIRMED','category':'corpus-membership-versus-enforcement','disposition':'ITERATE','finding':'Full original documented-identifier guard labels a synthetic newly documented hash PINNED when placed in an unused top-level field of a declared, running corpus. Changing that field leaves the real 48-vector Python/TypeScript gate passing; changing consumed expected SHA-256 refutes it after updating only the experimental vector pin. No claim that an existing documented hash was already unenforced.','evidence':['logs/pr81-full-guard-unused-note.log','logs/pr81-actual-checker-unused-note.log','logs/pr81-actual-checker-changed-unused-note.log','logs/pr81-actual-checker-consumed-field.log']},
 {'id':'F89','pr':89,'status':'CONFIRMED_LOCAL_COMPATIBILITY','category':'integration','disposition':'PASS_SCOPED_LOCAL_REBASE','finding':'Six-commit rebase needed one Dockerfile Python-dependency conflict resolution. Retained exact PR89 pins compatible with main mcp<2. Server, repo runner and allowlist tests remain byte-identical to main. Both native conformance runs 46/54 pass,6 NOT_RUN,2 SKIPPED. Docker builds, UID/tool smoke and actual SDK startup pass; three MCP guard mutants detected. No candidate hosted CI, deployment or isolation certification.','evidence':['REBASE89.json','logs/rebase89-range-diff.log','MCP_MUTATIONS.json','logs/conformance-main.log','logs/conformance-rebase89.log']},
 {'id':'CANDIDATE','status':'PARTIALLY_CONFIRMED','category':'model-versus-integration','finding':'Chuggie decision model matches independent oracle on all 512 mutation evidence states,64 identifier states,40 aggregates. It assumes admitted booleans; it neither produces nor authenticates source/run/assertion identities. Thus the decision correction is supported, real execution binding is NOT_ESTABLISHED.','evidence':['model-repeat.json','model-optimized.json','chuggie-original/candidate.py']},
 {'id':'SURVIVORS','status':'EXPLICITLY_RETAINED','category':'mutation-coverage','finding':'15/16 own decision-model mutants killed,1 equivalent conflict operand reorder survived. Native PR17 self-campaign6 KILLED/1 SURVIVED and PR70 9 KILLED/1 SURVIVED: both retain baseline-isolation-removed probe as known coverage gap, not equivalent or fixed. MCP3/3 killed. Zero crash kills.','evidence':['independent/PHYSICAL_MUTATIONS.json','native-self-pr17.json','native-self-pr70.json','MCP_MUTATIONS.json']}
]
findings.append({'id':'F89-INHERITED-ACTION','pr':89,'status':'CONFIRMED','category':'post-rebase-hardening-completeness','disposition':'ITERATE','finding':'Original PR89 has seven actual Action uses, all SHA-pinned, confirming Chuggie. Rebased tree has an eighth use inherited from current main: foundry-rs/foundry-toolchain@v1. Functional compatibility is not all-actions-pinned closure. Initial scanner comment false positive preserved separately; final anchored statement scanner excludes comments. Frozen-lockfile drift rejects; removing that guard admits the changed dependency.','evidence':['LOCK_CONTROLS.json','logs/lock-frozen-drift.log','logs/lock-removed-frozen-guard.log','logs/rebase89-diff.log']})
put('FINDINGS_MATRIX.json',{'attribution':'Joseph Angel Lerma (@chugarchugarr): original review, repros and candidate correction. Pavlo/Codex: independent execution and additional controls. AI-assisted, not independent unaided human audit.','pins':pins,'findings':findings,'production':'HOLD'})
put('FINAL_REPORT_EN.md',f'''# Independent review of Chuggie's pinned four-PR recompute-kit review

Local research, 2026-12-03. **Production HOLD. No upstream edits, push, publication or merge.** Tri-state semantics are unchanged; no new recompute-kit architecture is proposed.

## Conclusion

The three residual findings in #17, #70 and #81 reproduce against exact full source files. Chuggie's original evidence was narrower (normalized executable sources and an extracted predicate); this campaign expands the execution boundary without retroactively changing his claims. His decision model behaves correctly over the finite admitted-boolean domain tested, but is not an implemented identity-binding adapter. Disposition for the three corrections: **ITERATE**.

#89 achieves **PASS_SCOPED_LOCAL_REBASE** for functionality and tested MCP restrictions, but its overall hardening disposition is **ITERATE**: current main contributes one additional moving-tag Action after rebase. This is not merge approval or deployment isolation closure. Existing main restrictions are preserved, not generalized into a claim that every exposed tool is safe.

## Pins and attribution

| Subject | Exact commit |
| --- | --- |
| Chuggie pinned-four-pr-review | `{pins['review']['sha']}` |
| PR17 | `{pins['pr17']['sha']}` |
| PR70 | `{pins['pr70']['sha']}` |
| PR81 | `{pins['pr81']['sha']}` |
| PR89 original | `{pins['pr89']['sha']}` |
| Main observed | `{pins['main']['sha']}` |
| Disposable rebased89 | `{reb['head']}` |

All supplied abbreviations resolved exactly, all four live heads matched and remained OPEN at acquisition. Review branch matched e95137a. Chuggie's reported main matches this campaign's independently fetched main; the earlier PR API base SHA is not substituted for current main. Acquisition records, exact source tar archives and a self-contained Git bundle preserve pins. Twenty-five existing local checkouts were inventoried without changing their worktrees; experiments use a new directory and Linux disposable worktrees.

Credit: **Joseph Angel Lerma (@chugarchugarr)** for the original residual witness-attribution, semantic-observation and field-enforcement findings and candidate model; prior contributors' credits remain in original source. Chuggie materials and executed.log are preserved unchanged in chuggie-original/. Pavlo/Codex authored the additional controls and this report. This is AI-assisted independent reproduction, not an unaided-human review or security certification.

## PR17: a diagnostic token is not a semantic witness identity

Chuggie's 4/4 historical outputs reproduced on the full pinned executable. The intended assertion yields KILLED/0; a RuntimeError carrying the same text also yields KILLED/0; a crash without the token is CRASHED/2; decorative coverage yields SURVIVED/1. Our additional fixture prints the witness to stdout and then raises an unrelated exception: also KILLED. A different assertion with the same text is likewise indistinguishable. Fixtures and raw MutationRun artifacts are retained under independent/fixtures/.

The artifact commits the mutation inventory, but a substring match does not establish which assertion failed, its identity or the same execution subject. It cannot by itself bind a semantic refutation to a particular mutation. Ordinary non-witness crashes remain distinguished; this is not a claim that every nonzero exit is accepted.

## PR70: destructive observation and the mutated execution are distinct

Chuggie's 6/6 historical outputs reproduced. The metadata-only fixture detects the destructive file-size change, then imports and checks vendor.py. With an equal-length actual target.py mutation it stays green and is called SURVIVED. This demonstrates file-related sensitivity, but not execution of the mutated semantic subject. The native spec says it observes a file; its stronger source-executed and load-bearing-assertion interpretation is not established by that sensitivity.

The same witness attribution issue from #17 persists. No cache fix was removed. Vendor-only without metadata sensitivity stays UNVERIFIABLE/not_observed. Independently established survivors retain verified-bad precedence over absence; nothing here changes that tri-state rule.

## PR81: full-guard counterexample beyond the extracted predicate

The two original synthetic field cases reproduce. We additionally used a disposable full copy of PR81:

1. Original documented-identifier guard passes. Add novel hash `0x` followed by 32 bytes `a7` to README only: guard fails (unaccounted).
2. Add the hash to `independent_unused_note` in the declared encode-json-utf8-lf-v0 corpus. Update that experimental corpus's manifest digest. Full original guard passes and calls the hash PINNED. The real Python/TypeScript checker passes all 48 vectors, including its six negative controls.
3. Replace only the unused-note hash: the documented-identifier guard fails because membership disappeared, while the real checker still passes 48/48.
4. Change a consumed expected SHA-256 and update the experimental corpus pin: both actual adapters disagree at `core-insertion-ba`, and the gate exits1. This is semantic mismatch, not stale-manifest or runtime-error rejection.

This proves the membership/enforcement distinction at the full guard boundary. It does not prove an existing documented hash in the original corpus was unenforced. DERIVED, OUTSIDE_CI, ONCHAIN and offline behavior are unchanged.

## Candidate corrections and physical mutations

All eight original candidate unittest methods pass in normal/repeat/-O. Independent exhaustive finite oracle: **616 cases** (512 mutation-evidence combinations,64 identifier combinations,40 aggregate sequences). Normal and optimized observations agree. These are model cases, not 616 real executions with bound provenance.

The own campaign physically writes 16 changed candidate files: **15 KILLED,1 SURVIVED,0 crash kills**. The survivor swaps operands in a boolean conjunction and is equivalent over the admitted boolean domain. Every removed evidence precondition and identifier enforcement precondition is detected; empty-aggregate and precedence mutations are detected. Sources, digests and mismatch cases are retained.

Crucial limit: `same_subject`, `observed_semantically`, `intended_assertion_failed` and related values are stipulated validated inputs in Chuggie's model. The model contains no producer/validator binding concrete source digest, mutation application, assertion identity and run identity. Passing its tests establishes conditional decision logic, **not an end-to-end repair**. No booleans from untrusted stdout are accepted as real proof by this review.

Native historical campaigns were also rerun unchanged: PR17 **6 KILLED/1 SURVIVED**; PR70 **9 KILLED/1 SURVIVED**. Both survivors are `baseline isolation removed`, explicitly declared probes with a known cross-invocation coverage gap. They remain survivors and are not reclassified as equivalent or fixed. Existing native conformance checks pass (see raw logs). PR17's historical shell checker invokes its own Python command; its optimized-labelled repetition is not a claim that that shell suite itself ran with Python -O. Our own direct native-tool controls did run normal/repeat/-O: **42/42 historical observations matched** across both PRs.

## PR89 rebase, build and MCP restrictions

The initial rebase stopped at the fifth of six commits, a Dockerfile conflict between main's `mcp<2` and PR89's exact Python pins. Conflict text and initial failure are retained. We chose PR89's mcp1.30.0 / opentimestamps-client0.8.0 / pycryptodome4.5.0 pins; mcp1.30.0 satisfies main's <2 restriction. Range-diff preserves the six changes and documents the context adjustment.

`mcp/server.py`, `bin/recompute-repo` and `tools/test_recompute_repo_allowlist.py` are byte-identical to main. Native conformance on both main and rebased tree: **46/54 passed,6 declared NOT RUN,2 live SKIPPED**. Unrun suites are not passes. Bun1.4.4 frozen install succeeds. The tested allowlist passes normal/repeat/-O on both trees.

Docker build uses the exact rebased Git archive. UID10001, tool-path/Bun checks and actual FastMCP import pass. Server starts under network-none and reaches application-startup-complete, then the local container is removed. Actual SDK registry excludes recompute_repo. Controlled direct-function tests cover dangerous runner options and private/link-local/loopback host results with DNS and subprocess execution replaced by recorders. No real untrusted repository is executed. Healthy 11/11 controls pass; physically adding MCP registration, disabling argument grammar or disabling internal-host rejection yields **3/3 KILLED**, with process exit0 and explicit failed assertions rather than crashes.

The ordinary direct-function positive is a mock-backed control, not execution authorization. Other existing MCP tools/routes were not exhaustively audited. Non-root and network-none smoke do not establish production isolation or a rebuilt dependency supply chain. Candidate hosted CI is NOT_EXECUTED because this task forbids publication; full existing workflow steps beyond the recorded local gates are not silently claimed executed. Image/runtime details are local observations, not immutable guarantees for future floating base/toolchain downloads.

All eight original static properties reproduced at PR89's original head, including seven SHA-pinned Action uses. On the rebased tree there are eight uses: main adds `foundry-rs/foundry-toolchain@v1`. This is an inherited integration-hardening gap, not a refutation of Chuggie's seven-use observation at the old head. Minimal counterexample is that one `uses:` line; an exact40-hex Action-pin predicate rejects it. Do not silently drop main's Foundry setup to restore a seven-use count. The newly introduced Action should receive separate pin review before asserting complete pin coverage. Our first scanner also matched the word `uses:` in a comment; that false positive is preserved, and the final scanner anchors to YAML statement lines.

The lockfile negative control changes ethers to6.16.0 while retaining the6.17.0 lock: frozen install rejects drift. Physically removing the frozen-install flag admits it. These are install-configuration controls, not semantic mutation kills, and are not added to the15/16 model or3/3 MCP totals.

## Historical evidence and limits

All original Chuggie files, raw historical results and source pins remain intact. Initial Windows broad discovery was stopped after obtaining enough locations; bounded inventory found25 checkouts. An initial shell-loop setup failed due to argument expansion before creating PR worktrees; the Python setup then created them correctly. A local helper quoting attempt also failed before edits. Neither is an implementation finding. Original research helper versions are retained under history/initial-harnesses/; portable variants only parameterize paths. The initial rebase conflict is preserved, not erased.

See FINDINGS_MATRIX.json, REPRODUCE.md, native-self-pr17.json, native-self-pr70.json, MCP_MUTATIONS.json and SHA256SUMS.txt. Files under sources/ preserve exact public source history; no private credentials, deployment access or upstream writes were needed. Future integration, admitted witness production and production isolation remain outside this finite review.
''')
put('REPRODUCE.md','''# Reproduction

Keep the original package intact. Linux is required for the shell-native fixtures; the recorded run used Ubuntu WSL Python3.12.3 and Docker28.5.1. Chuggie's original commands and logs are in chuggie-original/. Source tar files and pinned-sources.bundle preserve all reviewed revisions.

From a freshly extracted package:

```sh
python3 -B replay.py /tmp/chuggie-independent-fresh-output
```

This verifies every manifest entry, creates new Git worktrees from the offline bundle, reruns original Chuggie examples/tests, performs the trial rebase (retaining the expected conflict), reruns42 native controls,616 model-oracle cases and16 physically changed candidate models, and compares observations. It never overwrites the extracted evidence. The expected rebase conflict is not an unexpected successful merge. Default replay does not rebuild Docker or run the full native conformance campaign.

For the complete recorded campaign use a new output directory, Docker access and a Python environment containing rfc8785==0.1.4, jsonschema==4.26.0 and pycryptodome==4.6.0. Set CHUGGIE_PYTHON to that interpreter's absolute path. Preserve existing system environments; create a dedicated virtual environment if necessary. Foundry must be on PATH for applicable native gates. Docker build needs network access for its pinned and floating dependencies; the resulting smoke containers run network-none.

```sh
CHUGGIE_PYTHON=/path/to/venv/bin/python python3 -B replay.py /tmp/chuggie-independent-full-output --full
```

The full mode resolves only the documented Dockerfile conflict in its disposable worktree, rebuilds and smoke-tests the candidate image, runs the full #81 counterexample, main/rebase native conformance and MCP physical mutants. Local rebased commit IDs can differ because commit timestamps change; compare tree bytes, range-diff and the three preserved MCP files. No push or remote workflow dispatch occurs. Containers created by the smoke are removed; the local research image remains for inspection.

MANIFEST.json and SHA256SUMS.txt cover all packaged payloads excluding themselves and containing ZIP/sidecar. ZIP checksum is external; compare it before extraction. The final archive replay receipt is an external closure artifact to avoid circular hashing. All stdout/stderr, unrun tests and surviving mutants remain evidence, not blanket conformance claims.
''')
with (R/'FINAL_REPORT_EN.md').open('a',encoding='utf-8',newline='\n') as f:
 f.write('\n## Archive replay correction\n\nThe first archive (SHA-256 aed927b8880d15986ca8d90faffdcbb111e13245acc7aadeda2f665bdca8ba2f, retained locally as INITIAL_EVIDENCE.zip) failed before independent controls: a broad portability edit inserted an import into a fixture string and produced a SyntaxError. The failed portable source and replay traceback remain in history/. The portability edit now applies only to the first import declaration, using preserved initial harnesses. No reviewed source, Chuggie candidate, native finding or historical observation was corrected. The final archive must pass a separate fresh replay; this failure is not a mutation kill.\n')
# Curated archive excludes .git/checkout copies, caches and the containing ZIP.
allowed_dirs={'acquisition','sources','logs','chuggie-original','independent','history'}
allowed=[]
for p in sorted(R.rglob('*')):
 if not p.is_file():continue
 rel=p.relative_to(R)
 if '__pycache__' in rel.parts or '.git' in rel.parts:continue
 if len(rel.parts)>1 and rel.parts[0] not in allowed_dirs:continue
 if p.name in ['MANIFEST.json','SHA256SUMS.txt'] or p.suffix=='.zip' or p.name.endswith('.zip.sha256'):continue
 allowed.append(p)
manifest={p.relative_to(R).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in allowed};put('MANIFEST.json',manifest);put('SHA256SUMS.txt',''.join(h+'  '+n+'\n' for n,h in manifest.items()))
archive=R/'CHUGGIE_FOUR_PR_INDEPENDENT_REVIEW.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for p in allowed+[R/'MANIFEST.json',R/'SHA256SUMS.txt']:z.write(p,p.relative_to(R).as_posix())
sha=hashlib.sha256(archive.read_bytes()).hexdigest();put(archive.name+'.sha256',sha+'  '+archive.name+'\n')
print(len(manifest),sha)
