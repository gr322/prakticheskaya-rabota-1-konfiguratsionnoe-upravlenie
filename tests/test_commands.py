import getpass
import platform
import unittest
from pathlib import Path

from src.shell import Shell
from src.vfs import VFS


class Commands(unittest.TestCase):
    def setUp(self):
        self.shell = Shell(VFS.load(Path("examples/deep.csv")))
        self.cmd = self.shell.execute

    def test_list(self):
        self.assertEqual(self.cmd("ls"), "docs\nreadme.txt\ntmp")
        self.assertIn(".hidden", self.cmd("ls -a"))
        self.assertIn("    4  readme.txt", self.cmd("ls -l"))
        self.assertEqual(self.cmd("ls -- /readme.txt"), "readme.txt")

    def test_paths(self):
        self.cmd('cd "docs/first year"')
        self.assertEqual(self.cmd("ls 'lab'"), "empty\nresult.txt")
        self.cmd("cd ./lab/../../../../..")
        self.assertEqual(str(self.shell.cwd), "/")
        self.cmd(r"cd docs/first\ year")
        self.cmd("cd")
        self.assertEqual(str(self.shell.cwd), "/")

    def test_system(self):
        self.assertEqual(self.cmd("whoami"), getpass.getuser())
        self.assertEqual(self.cmd("uname"), platform.system())
        self.assertEqual(self.cmd("uname -a"), self.cmd("uname -snrvm"))

    def test_invalid(self):
        for line in ["ls -z", "uname -x", "whoami x", "ls a b", "ls ''",
                     "cd readme.txt", "ls readme.txt/", "cd /bad/.."]:
            with self.subTest(line=line), self.assertRaises(ValueError):
                self.cmd(line)
            self.assertEqual(str(self.shell.cwd), "/")
