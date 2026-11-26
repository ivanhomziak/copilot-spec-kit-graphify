import tempfile
import unittest
from pathlib import Path
from install import Entry, GLOBAL, InstallError, apply_new, collect, destination, plan

class InstallerTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def test_new_and_identical(self):
        entries = {Path("a/b.md"): Entry(b"hello")}
        new, same, conflicts, manual = plan(self.root, entries)
        self.assertEqual(new, [Path("a/b.md")])
        self.assertFalse(same or conflicts or manual)
        apply_new(self.root, entries, new)
        self.assertEqual(plan(self.root, entries), ([], [Path("a/b.md")], [], []))

    def test_conflicts_and_global_preservation(self):
        (self.root / ".github").mkdir()
        (self.root / GLOBAL).write_bytes(b"existing")
        (self.root / "a").write_bytes(b"old")
        entries = {GLOBAL: Entry(b"new"), Path("a"): Entry(b"new")}
        self.assertEqual(plan(self.root, entries), ([], [], [Path("a")], [GLOBAL]))
        self.assertEqual((self.root / GLOBAL).read_bytes(), b"existing")

    def test_symlinks(self):
        (self.root / "link").symlink_to(self.root)
        with self.assertRaises(InstallError):
            destination(self.root, Path("link/file"))
        with self.assertRaises(InstallError):
            collect(self.root)

    def test_traversal(self):
        with self.assertRaises(InstallError):
            destination(self.root, Path("../outside"))

    def test_rollback_on_collision(self):
        entries = {Path("a"): Entry(b"new"), Path("b"): Entry(b"new")}
        (self.root / "b").write_bytes(b"keep")
        with self.assertRaises(FileExistsError):
            apply_new(self.root, entries, [Path("a"), Path("b")])
        self.assertFalse((self.root / "a").exists())
        self.assertEqual((self.root / "b").read_bytes(), b"keep")
