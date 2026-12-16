import unittest

from src.shell import Shell


class ShellTests(unittest.TestCase):
    def test_errors(self):
        for line in ['ls "', 'cd a b', 'unknown', 'exit now']:
            with self.subTest(line=line), self.assertRaises(ValueError):
                Shell().execute(line)

    def test_exit(self):
        shell = Shell()
        shell.execute("exit")
        self.assertTrue(shell.closed)

    def test_quotes(self):
        self.assertEqual(Shell().execute('cd "a b"'), "cd ['a b']")
