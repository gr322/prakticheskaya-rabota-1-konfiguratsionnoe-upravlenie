import getpass
import platform
import shlex
from pathlib import PurePosixPath as Path

from .vfs import VFS, resolve


def no_args(name, args):
    if args:
        raise ValueError(f"{name}: аргументы не поддерживаются")


def options(args, allowed):
    flags = set()
    for i, word in enumerate(args):
        if word == "--":
            return flags, args[i + 1:]
        if not word.startswith("-") or word == "-":
            return flags, args[i:]
        for flag in word[1:]:
            if flag not in allowed:
                raise ValueError(f"неизвестный параметр -{flag}")
            flags.add(flag)
    return flags, []


class Shell:
    def __init__(self, fs=None):
        self.fs = fs or VFS()
        self.cwd = Path("/")
        self.closed = False
        self.commands = {
            "ls": self.ls, "cd": self.cd, "exit": self.exit,
            "rmdir": self.rmdir,
            "whoami": self.whoami, "uname": self.uname,
        }

    def execute(self, line):
        try:
            words = shlex.split(line)
        except ValueError as error:
            raise ValueError("проверьте кавычки и экранирование") from error
        if not words:
            return ""
        name, *args = words
        if name not in self.commands:
            raise ValueError(f"{name}: неизвестная команда")
        return self.commands[name](args)

    def ls(self, args):
        flags, paths = options(args, "al")
        if len(paths) > 1:
            raise ValueError("ls: укажите один путь")
        path = resolve(self.fs, self.cwd, paths[0] if paths else ".")
        if self.fs.nodes[path] is not None:
            return self.describe(path, flags)
        names = []
        if "a" in flags:
            names.extend(self.describe(p, flags, name) for p, name in
                         [(path, "."), (path.parent, "..")])
        for child in self.fs.children(path):
            if "a" in flags or not child.name.startswith("."):
                names.append(self.describe(child, flags))
        return "\n".join(names)

    def describe(self, path, flags, name=None):
        label = name or path.name
        if "l" not in flags:
            return label
        data = self.fs.nodes[path]
        if data is None:
            return f"d     -  {label}"
        return f"- {len(data):5}  {label}"

    def cd(self, args):
        _, paths = options(args, "")
        if len(paths) > 1:
            raise ValueError("cd: слишком много аргументов")
        path = resolve(self.fs, self.cwd, paths[0] if paths else "/")
        self.fs.directory(path)
        self.cwd = path
        return ""

    def whoami(self, args):
        no_args("whoami", args)
        return getpass.getuser()

    def uname(self, args):
        flags, paths = options(args, "asnrmv")
        no_args("uname", paths)
        data = platform.uname()
        fields = dict(s=data.system, n=data.node, r=data.release,
                      v=data.version, m=data.machine)
        if "a" in flags:
            flags = set(fields)
        return " ".join(v for k, v in fields.items() if k in (flags or {"s"}))

    def exit(self, args):
        no_args("exit", args)
        self.closed = True
        return ""

    def rmdir(self, args):
        _, paths = options(args, "")
        if not paths:
            raise ValueError("rmdir: требуется путь")
        for raw in paths:
            path = resolve(self.fs, self.cwd, raw)
            if path == Path("/"):
                raise ValueError("rmdir: нельзя удалить корень")
            if raw.rstrip("/").split("/")[-1] in (".", ".."):
                raise ValueError("rmdir: запрещено удалять . или ..")
            if path == self.cwd or path in self.cwd.parents:
                raise ValueError("rmdir: каталог занят")
            if self.fs.children(path):
                raise ValueError(f"rmdir: {path}: каталог не пуст")
            del self.fs.nodes[path]
        return ""
