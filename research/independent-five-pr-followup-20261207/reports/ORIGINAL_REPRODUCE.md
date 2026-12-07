# Reproduction instructions

All commands below are read-only with respect to upstream. Run from a fresh clone and use detached worktrees at the exact reviewed SHAs.

## Provenance

```sh
git ls-remote https://github.com/trustless-ai/recompute-kit.git refs/heads/main
git ls-remote https://github.com/trustless-ai/recompute-kit.git refs/pull/81/head refs/pull/100/head refs/pull/104/head refs/pull/89/head refs/pull/99/head
git show -s --format='%H %P %s' <HEAD>
git diff --check <BASE> <HEAD>
```

The exact full SHAs, bases and live statuses are in `machine/PROVENANCE.json`.

## PR #81 / #100

```sh
python3 tools/test_documented_identifiers.py
cd conformance/pq-key-binding-v1-profile
python3 ../captured-admission-v0/admission_check.py vectors.json
```

For the stale-digest negative control, restore the old README digest in a disposable copy only and rerun `python3 tools/test_documented_identifiers.py`; the expected result is refusal as an unaccounted bare digest. Do not change the review worktrees.

## PR #99

```sh
python3 conformance/mutation-survival-v0/check.py
python3 bin/recompute-mutation-survival --dir . \
  --test-cmd 'python3 conformance/mutation-survival-v0/check.py' \
  --mutations conformance/mutation-survival-v0/self/mutations.json \
  --out /tmp/pr99-self.json
```

Run `review_tools/pr99_path_controls.py` in the native Windows lane for absolute, traversal, mixed-separator, drive-qualified, symlink, junction and containment controls. The old parent source is pinned as `43603d454d00d51a1c451cc085fd3cfde1de778f`; the exact current-vs-parent diff is in `source-diffs/pr99-absolute-path.diff`.

## PR #89

```sh
bun install --frozen-lockfile
docker build --no-cache --progress=plain -t recompute-kit-pr89-review:ab476e1 .
docker run --rm --entrypoint sh recompute-kit-pr89-review:ab476e1 -c 'id -u; id -un; forge --version; bun --version; python --version'
```

The local image digest and runtime output are in `logs/pr89-docker-image.txt` and `logs/pr89-docker-runtime.txt`. A Docker build does not constitute a GitHub Actions run.

## ERC-8373 preparation-only pin

The public D5 record is pinned at `CryptoGeekPT/independent-runs@abc3b835315d2a7b46ea98fb1bcaf841c59dd00d`, with normative source `ethereum/ERCs@82c4965764958e97a2d8bcd67e347d8c964bd4f3` and D3 candidates `eb00621c24de47a8e714dcb5053cffb5d4c6b473`. This package records the proposed coverage plan only; it does not freeze vectors or launch a formal campaign.
