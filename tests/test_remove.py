import unittest
from pathlib import Path

from src.shell import Shell
from src.vfs import VFS


SOURCE = Path("examples/deep.csv")


class Removal(unittest.TestCase):
    def setUp(self):
        self.cmd = Shell(VFS.load(SOURCE)).execute

    def test_only_memory(self):
        original = SOURCE.read_bytes()
        self.cmd('rmdir tmp "docs/first year/lab/empty"')
        self.assertNotIn("tmp", self.cmd("ls"))
        self.assertEqual(original, SOURCE.read_bytes())
        self.assertIn("tmp", Shell(VFS.load(SOURCE)).execute("ls"))

    def test_protected(self):
        self.cmd("cd /tmp")
        for arg in ["", "/", ".", "..", "/tmp", "/docs", "/readme.txt",
                    "/missing", "-x", "/tmp/.", "/tmp/../docs"]:
            with self.subTest(arg=arg), self.assertRaises(ValueError):
                self.cmd("rmdir " + arg)
        self.assertIn("tmp", self.cmd("ls /"))

    def test_error_after_success(self):
        with self.assertRaises(ValueError):
            self.cmd("rmdir tmp docs")
        self.assertNotIn("tmp", self.cmd("ls"))
