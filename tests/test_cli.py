import subprocess
import sys
import unittest


def launch(*args):
    return subprocess.run(
        [sys.executable, "-m", "src", "--batch", *args],
        capture_output=True, text=True, timeout=10,
    )


class CliTests(unittest.TestCase):
    def test_examples(self):
        for name in ["storage", "basic", "full"]:
            result = launch("--script", f"examples/{name}.txt")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("deep.csv", result.stdout)

    def test_errors(self):
        for name in ["remove", "invalid", "commands"]:
            result = launch("--script", f"examples/{name}.txt")
            self.assertEqual(result.returncode, 1)
            self.assertIn("Скрипт остановлен", result.stdout)
            self.assertNotIn("$ exit", result.stdout)
        self.assertNotIn("$ whoami", launch(
            "--script", "examples/remove.txt"
        ).stdout)

    def test_missing(self):
        self.assertEqual(launch().returncode, 2)
        self.assertEqual(launch("--script", "absent.txt").returncode, 1)
        result = launch("--script", "examples/basic.txt", "--vfs", "absent")
        self.assertEqual(result.returncode, 1)
