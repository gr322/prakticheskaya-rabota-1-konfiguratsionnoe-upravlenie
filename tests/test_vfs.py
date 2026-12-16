import unittest
from pathlib import Path, PurePosixPath

from src.vfs import VFS


class StorageTests(unittest.TestCase):
    def test_binary(self):
        fs = VFS.load(Path("examples/files.csv"))
        self.assertEqual(fs.nodes[PurePosixPath("/raw.bin")], bytes([0, 255]))

    def test_invalid_rows(self):
        rows = [
            ["relative", "dir", ""], ["/a/b", "dir", ""],
            ["/a", "file", "!"], ["/", "dir", ""], ["/a", "dir", "x"],
            ["/a", "bad", ""], ["/../a", "dir", ""], ["x"],
        ]
        for row in rows:
            with self.subTest(row=row), self.assertRaises(ValueError):
                VFS().read(iter([["path", "type", "data"], row]))

    def test_minimal(self):
        fs = VFS.load(Path("examples/minimal.csv"))
        self.assertEqual(fs.children(PurePosixPath("/")), [])
