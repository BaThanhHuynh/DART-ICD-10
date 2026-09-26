"""Generate governance/MANIFEST.csv for the current working tree.

WP1 requires a manifest carrying filename, version, creation date, SHA-256,
owner and description for every delivered file. Generating it from a script
rather than by hand means the manifest can be regenerated and diffed, so a
silent divergence between the manifest and the tree is detectable.

Usage:
    python governance/generate_manifest.py
    python governance/generate_manifest.py --check   # verify, do not rewrite
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "governance" / "MANIFEST.csv"
PROVENANCE = ROOT / "governance" / "MANIFEST_PROVENANCE.json"

EXCLUDE_DIRS = {".git", ".venv", "venv", "__pycache__", ".pytest_cache"}
EXCLUDE_SUFFIXES = {".pyc", ".pyo"}

# Directory-level ownership and description, longest prefix wins.
OWNERSHIP = [
    ("governance/", "research lead", "Version lock, manifest and deviation records"),
    ("docs/superpowers/specs/", "algorithm team", "Locked design and analysis protocol"),
    ("docs/", "algorithm team", "Technical documentation"),
    ("dart_icd_v2/", "algorithm team", "Simulation v2 library module"),
    ("experiments/", "algorithm team", "Experiment runner or analysis script"),
    ("configs/", "algorithm team", "Simulation configuration"),
    ("tests/", "algorithm team", "Automated test"),
    ("results/", "algorithm team", "Simulation output, immutable once written"),
    ("", "research lead", "Repository-level file"),
]


def _describe(relative: str) -> tuple[str, str]:
    for prefix, owner, description in OWNERSHIP:
        if relative.startswith(prefix):
            return owner, description
    return "research lead", "Repository-level file"


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _version() -> str:
    try:
        text = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    except OSError:
        return "unknown"
    for line in text.splitlines():
        if line.strip().startswith("version"):
            return line.split("=", 1)[1].strip().strip('"')
    return "unknown"


def _git_commit() -> str:
    try:
        output = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=ROOT,
            capture_output=True, text=True, check=True,
        )
        return output.stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return "unknown"


def _git_ignored(root: Path, relatives: list[str]) -> set[str]:
    """Return the subset of `relatives` (POSIX, relative to `root`) git ignores.

    Ignored files are not delivered: they exist on one machine only, so hashing
    them makes every other clone report them as removed (AGENTS.md,
    PHAN_CONG.md, *.egg-info). Fails loudly rather than silently hashing them.
    """
    result = subprocess.run(
        ["git", "check-ignore", "--stdin", "-z"], cwd=root,
        input="\0".join(relatives).encode("utf-8"), capture_output=True,
    )
    # check-ignore exits 1 when no path is ignored; only 128 is an error.
    if result.returncode not in (0, 1):
        raise RuntimeError(result.stderr.decode("utf-8", "replace"))
    return {item for item in result.stdout.decode("utf-8").split("\0") if item}


def _iter_files():
    candidates = []
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file():
            continue
        relative_parts = path.relative_to(ROOT).parts
        if any(part in EXCLUDE_DIRS for part in relative_parts):
            continue
        if path.suffix in EXCLUDE_SUFFIXES:
            continue
        if path in (MANIFEST, PROVENANCE):
            # A manifest cannot contain its own hash, and the provenance file
            # is written after the rows are built, so hashing it here would
            # make --check report a stale manifest on every clean run.
            continue
        candidates.append(path)
    ignored = _git_ignored(ROOT, [p.relative_to(ROOT).as_posix() for p in candidates])
    for path in candidates:
        if path.relative_to(ROOT).as_posix() not in ignored:
            yield path


def _build_rows(version: str) -> list[dict[str, str]]:
    rows = []
    for path in _iter_files():
        relative = path.relative_to(ROOT).as_posix()
        owner, description = _describe(relative)
        rows.append({
            "path": relative,
            "version": version,
            "size_bytes": str(path.stat().st_size),
            "sha256": _sha256(path),
            "owner": owner,
            "description": description,
        })
    return rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--check", action="store_true",
        help="Compare the tree against the existing manifest and exit non-zero "
             "on any difference, without rewriting it.",
    )
    args = parser.parse_args()

    version = _version()
    rows = _build_rows(version)

    if args.check:
        if not MANIFEST.exists():
            print("MANIFEST.csv is missing", file=sys.stderr)
            return 1
        with MANIFEST.open("r", encoding="utf-8") as handle:
            recorded = {row["path"]: row["sha256"] for row in csv.DictReader(handle)}
        current = {row["path"]: row["sha256"] for row in rows}
        added = sorted(set(current) - set(recorded))
        removed = sorted(set(recorded) - set(current))
        changed = sorted(
            path for path in set(current) & set(recorded)
            if current[path] != recorded[path]
        )
        for label, items in (("added", added), ("removed", removed), ("changed", changed)):
            for item in items:
                print(f"{label}: {item}")
        if added or removed or changed:
            print(
                f"\nManifest is stale: {len(added)} added, {len(removed)} removed, "
                f"{len(changed)} changed.", file=sys.stderr,
            )
            return 1
        print(f"Manifest matches the tree ({len(rows)} files).")
        return 0

    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    with MANIFEST.open("w", encoding="utf-8", newline="") as handle:
        # lineterminator is LF, not the csv default CRLF: the tree is pinned to
        # LF so the manifest verifies on any checkout. See DEV-007.
        writer = csv.DictWriter(
            handle,
            fieldnames=["path", "version", "size_bytes", "sha256", "owner", "description"],
            lineterminator=chr(10),
        )
        writer.writeheader()
        writer.writerows(rows)

    provenance = {
        "release_version": version,
        "git_commit": _git_commit(),
        "file_count": len(rows),
        "note": "MANIFEST.csv excludes itself; a manifest cannot contain its own hash.",
    }
    with (ROOT / "governance" / "MANIFEST_PROVENANCE.json").open(
        "w", encoding="utf-8", newline="\n"
    ) as handle:
        json.dump(provenance, handle, indent=2)
        handle.write("\n")

    print(f"Wrote {MANIFEST.relative_to(ROOT)} with {len(rows)} files (version {version}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
