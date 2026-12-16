import unittest

from src.session import run_script
from src.shell import Shell


class ScriptTests(unittest.TestCase):
    def test_stop(self):
        log = []
        shell = Shell()
        lines = ["", "ls", "unknown", "exit"]
        ok = run_script(shell, lines, lambda s, tag: log.append(s))
        self.assertFalse(ok)
        self.assertIn("/ $ ls", log)
        self.assertIn("строке 3", log[-1])
        self.assertFalse(shell.closed)

    def test_exit(self):
        self.assertTrue(run_script(Shell(), ["exit", "bad"], lambda *_: None))
