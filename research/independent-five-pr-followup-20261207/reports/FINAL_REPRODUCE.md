# Reproduction instructions

All commands below use the additive workspace and read-only checkouts. Previous evidence packages are outside this package and remain frozen.

## Provenance

```powershell
gh api repos/trustless-ai/recompute-kit/pulls/100 --jq '{head:.head.sha,base:.base.sha,state,draft,merged}'
gh api repos/trustless-ai/recompute-kit/pulls/89 --jq '{head:.head.sha,base:.base.sha,state,draft,merged}'
gh api repos/trustless-ai/recompute-kit/pulls/99 --jq '{head:.head.sha,base:.base.sha,state,draft,merged}'
```

Reviewed heads are `ebf2628044d2bdeb433865edf4bd65484a459445`, `d30de86ee5ce5c5d0eeb70921ae6640231d7e9bb`, and `d91bb75371c0a95af5346b3970a5a81efc414e61` respectively.

## PR #100

```powershell
$control = '<package-or-workspace>\controls\pr100_newline_controls.py'
python $control --repo '...\follow-up-20261207-v2\pr100-old-131bdba' --label old-windows
python $control --repo '...\follow-up-20261207-v2\pr100-ebf2628' --label new-windows
$env:PATH = '...\follow-up-20261207-v2\controls\windows-python3-shim;' + $env:PATH
python tools/test_documented_identifiers.py
```

For WSL, run the same control with `python3` against `linux-pr100-old` and `linux-pr100-new`, then run `python3 tools/test_documented_identifiers.py` in each checkout. The shim is disposable and is not an upstream change.

## PR #89

```powershell
docker image inspect recompute-kit-pr89-f4fe149-review:20261207
docker run --rm --entrypoint sh recompute-kit-pr89-f4fe149-review:20261207 -c 'id; forge --version; test "$(id -u)" = 10001'
wsl python3 controls/pr89_guard_replay.py
```

The guard control runs the exact old and new shell snippets over six disposable workflow fixtures: clean match/mismatch and unrelated versioned steps before/after the Foundry step. The Dockerfile is compared byte-for-byte between f4fe149 and d30de86.

## PR #99

```bash
python3 conformance/mutation-survival-v0/check.py
python3 controls/pr99_replay_tools.py --repo <pinned-worktree>
```

The complete 25-test run requires Bun and Forge. The recorded authoritative replay used the previously verified Docker image, copied the read-only worktree into `/tmp`, installed the pinned lockfile with Bun `1.4.4`, and ran the test driver with Forge `1.5.1`. The disposable copy used a local Git index only so `test_wired_tests.py` could enumerate tracked tests.

## ERC-8373 D5 record

The upstream record and manifest are at:

`https://github.com/CryptoGeekPT/independent-runs/tree/5407f7cdf93efc478ce521ede679e31f18c79853/runs/2026-12-07-erc-8373-genesis-boundary-derivation`

Do not freeze vectors or start the formal adversarial campaign from this preparation record alone.
