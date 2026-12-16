import argparse
from pathlib import Path

from .session import run_script
from .shell import Shell
from .vfs import VFS


def arguments():
    parser = argparse.ArgumentParser(description="Эмулятор UNIX")
    parser.add_argument("--vfs", type=Path, default=Path("examples/deep.csv"),
                        help="путь к CSV с файловой системой")
    parser.add_argument("--script", type=Path, help="стартовый сценарий")
    parser.add_argument("--batch", action="store_true", help="без окна")
    args = parser.parse_args()
    if args.batch and not args.script:
        parser.error("--batch требует --script")
    return args


def window(shell, name, info, lines):
    import tkinter as tk

    from .gui import Terminal

    root = tk.Tk()
    ui = Terminal(root, shell, name)
    ui.write(info)
    success = run_script(shell, lines, ui.write)
    ui.refresh()
    if not shell.closed:
        root.mainloop()
    return int(not success)


def main():
    args = arguments()
    info = (f"VFS: {args.vfs}\nСкрипт: {args.script or 'нет'}\n"
            f"Пакетный режим: {args.batch}")
    print(info, flush=True)
    try:
        shell = Shell(VFS.load(args.vfs))
        lines = []
        if args.script:
            lines = args.script.read_text(encoding="utf-8-sig").splitlines()
    except (OSError, ValueError) as error:
        print(f"Ошибка запуска: {error}")
        return 1
    if args.batch:
        return int(not run_script(shell, lines, lambda text, tag: print(text)))
    return window(shell, args.vfs.name, info, lines)


if __name__ == "__main__":
    raise SystemExit(main())
