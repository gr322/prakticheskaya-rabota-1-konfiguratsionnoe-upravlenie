import os
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from src.shell import Shell
from src.vfs import VFS


class WindowTests(unittest.TestCase):
    def setUp(self):
        self.shell = Shell(VFS.load(Path("examples/deep.csv")))

    def test_dialog(self):
        from src.gui import Terminal

        with patch("src.gui.tk") as tk, patch("src.gui.ScrolledText"):
            root = Mock()
            ui = Terminal(root, self.shell, "deep.csv")
            root.title.assert_called_once_with("UNIX · deep.csv")
            ui.entry.get.side_effect = ['cd "docs/first year"', 'ls', 'bad',
                                        'exit']
            ui.submit()
            self.assertEqual(ui.prefix(), "/docs/first year $ ")
            ui.submit()
            ui.log.insert.assert_called_with("end", "lab\nplan.txt\n", "output")
            ui.submit()
            self.assertEqual(ui.log.insert.call_args.args[-1], "error")
            ui.submit()
            root.destroy.assert_called_once()

    @unittest.skipUnless(os.getenv("TEST_GUI"), "нужен графический сеанс")
    def test_tk(self):
        import tkinter as tk

        from src.gui import Terminal

        root = tk.Tk()
        self.addCleanup(root.destroy)
        root.withdraw()
        ui = Terminal(root, self.shell, "deep.csv")
        self.assertIn("deep.csv", root.title())
        ui.entry.insert(0, "ls")
        ui.submit()
        self.assertIn("docs", ui.log.get("1.0", "end"))
