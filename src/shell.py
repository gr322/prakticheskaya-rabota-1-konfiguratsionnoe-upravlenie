import shlex


class Shell:
    def __init__(self, fs=None):
        self.fs = fs
        self.cwd = "/"
        self.closed = False
        self.commands = {"ls": self.ls, "cd": self.cd, "exit": self.exit}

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
        return f"ls {args}"

    def cd(self, args):
        if len(args) > 1:
            raise ValueError("cd: слишком много аргументов")
        return f"cd {args}"

    def exit(self, args):
        if args:
            raise ValueError("exit: аргументы не поддерживаются")
        self.closed = True
        return ""
