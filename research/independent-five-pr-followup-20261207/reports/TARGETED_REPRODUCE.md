# Reproduction instructions

All commands are read-only with respect to upstream. Use the exact detached worktrees and disposable controls.

## PR #89 at f4fe149

```text
git rev-parse HEAD
docker build --no-cache --progress=plain -t recompute-kit-pr89-f4fe149-review:20261207 <worktree>
docker run --rm --entrypoint sh recompute-kit-pr89-f4fe149-review:20261207 -c 'id -u; id -un; forge --version; bun --version; python --version'
```

The exact f4fe149 pins are:

```text
Dockerfile:24  ARG FOUNDRY_VERSION=v1.5.1
Dockerfile:27  foundryup --install "${FOUNDRY_VERSION}"
workflow:144   foundry-rs/foundry-toolchain@dba66c27052e63476d886f22216e119ba7e615bf
workflow:146   version: v1.5.1
workflow:155   first-version guard under review
```

The disposable guard cases are under `controls/pr89_guard_cases/`. Run them in WSL/Linux:

```sh
cd controls/pr89_guard_cases
bash ./run_guard.sh ./false-rejection
bash ./run_guard.sh ./false-acceptance
```

The expected f4fe149 outputs are false rejection for the unrelated `v9.9.9` case and false acceptance for the unrelated `v1.5.1` / actual Foundry `v1.10.1` case.

## PR #100 at 131bdba

Native Windows:

```text
python controls/pr100_newline_controls.py --repo worktrees\pr100 --label native-windows
python worktrees\pr100\tools\test_documented_identifiers.py
```

Linux/WSL:

```sh
python3 controls/pr100_newline_controls.py --repo /mnt/d/PAVLO\ HQ/Workspaces/recompute-kit-five-pr-independent-review-20261207/linux-clone-pr100 --label linux-wsl
cd /mnt/d/PAVLO\ HQ/Workspaces/recompute-kit-five-pr-independent-review-20261207/linux-clone-pr100
python3 tools/test_documented_identifiers.py
```

`pr100_newline_controls.py` records source lines 241, 331, 340, 367 and 376, expected and actual bytes, LF/CRLF counts, SHA-256 values, the full checker result, and disposable `write_bytes` / `newline="\n"` controls. It does not edit the repository worktree.

## Preserved prior evidence

The original five-PR archive remains unchanged:

```text
RECOMPUTE_KIT_FIVE_PR_INDEPENDENT_REVIEW_EVIDENCE_20261207.zip
SHA-256 aae0468e624367ab1bf6ccd802139ec1676ab2abb3acc158658eaa1614beb6ea
```
