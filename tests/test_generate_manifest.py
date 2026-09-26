"""Tests for governance/generate_manifest.py.

The manifest must list delivered files only. A file git ignores (AGENTS.md,
PHAN_CONG.md, *.egg-info) exists on one machine, so hashing it makes every
other clone report it as removed and leaks its size and hash into git.
"""

from __future__ import annotations

import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

spec = importlib.util.spec_from_file_location("generate_manifest", ROOT / "governance" / "generate_manifest.py")
gm = importlib.util.module_from_spec(spec)
sys.modules["generate_manifest"] = gm
spec.loader.exec_module(gm)


class GitIgnoredTest(unittest.TestCase):
    def test_reports_only_ignored_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            (root / ".gitignore").write_bytes(b"AGENTS.md\n*.egg-info/\n")
            names = ["AGENTS.md", "pkg.egg-info/PKG-INFO", "keep.md", "tệp_tiếng_việt.md"]
            for name in names:
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                (root / name).write_bytes(b"x\n")
            self.assertEqual(gm._git_ignored(root, names), {"AGENTS.md", "pkg.egg-info/PKG-INFO"})
            # git check-ignore exits 1 when nothing matches; that is not an error.
            self.assertEqual(gm._git_ignored(root, ["keep.md", "tệp_tiếng_việt.md"]), set())

    def test_tree_walk_skips_ignored_files(self):
        paths = {p.relative_to(ROOT).as_posix() for p in gm._iter_files()}
        self.assertTrue(paths)
        self.assertEqual(gm._git_ignored(ROOT, sorted(paths)), set())


if __name__ == "__main__":
    unittest.main()
