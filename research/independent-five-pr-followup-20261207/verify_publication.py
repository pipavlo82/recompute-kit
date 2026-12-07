from __future__ import annotations

import hashlib
import sys
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "SHA256SUMS"


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def read_manifest() -> dict[str, str]:
    rows: dict[str, str] = {}
    for raw in MANIFEST.read_text(encoding="utf-8").splitlines():
        if not raw.strip():
            continue
        expected, rel = raw.split("  ", 1)
        if rel in rows:
            raise SystemExit(f"duplicate manifest entry: {rel}")
        rows[rel] = expected
    return rows


def main() -> int:
    entries = read_manifest()
    actual_files = {
        p.relative_to(ROOT).as_posix()
        for p in ROOT.rglob("*")
        if p.is_file() and p.name != "SHA256SUMS"
    }
    manifest_files = set(entries)
    if actual_files != manifest_files:
        print("manifest coverage mismatch", file=sys.stderr)
        print("missing:", sorted(actual_files - manifest_files), file=sys.stderr)
        print("extra:", sorted(manifest_files - actual_files), file=sys.stderr)
        return 1

    for rel in sorted(entries):
        path = ROOT / Path(rel)
        observed = digest(path)
        if observed != entries[rel]:
            print(f"sha256 mismatch: {rel}: {observed} != {entries[rel]}", file=sys.stderr)
            return 1

    archives = [
        ROOT / "artifacts" / "RECOMPUTE_KIT_FIVE_PR_INDEPENDENT_REVIEW_EVIDENCE_20261207.zip",
        ROOT / "artifacts" / "RECOMPUTE_KIT_PR89_PR100_TARGETED_FOLLOWUP_EVIDENCE_20261207.zip",
        ROOT / "artifacts" / "RECOMPUTE_KIT_PR100_PR89_PR99_D5_TARGETED_FOLLOWUP_EVIDENCE_20261207.zip",
    ]
    for archive in archives:
        with zipfile.ZipFile(archive) as zf:
            bad = zf.testzip()
            if bad is not None:
                print(f"zip crc failure: {archive.name}: {bad}", file=sys.stderr)
                return 1
            print(f"ZIP_CRC_PASS {archive.name} entries={len(zf.infolist())} size={archive.stat().st_size}")

    print(f"MANIFEST_COVERAGE_PASS files={len(entries)}")
    print("SHA256_MANIFEST_PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
