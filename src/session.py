def run_line(shell, line, write):
    write(f"{shell.cwd} $ {line}", "input")
    try:
        result = shell.execute(line)
    except ValueError as error:
        write(str(error), "error")
        return False
    if result:
        write(result, "output")
    return True


def run_script(shell, lines, write):
    for number, line in enumerate(lines, 1):
        if line.strip() and not run_line(shell, line, write):
            write(f"Скрипт остановлен на строке {number}", "error")
            return False
        if shell.closed:
            break
    return True
