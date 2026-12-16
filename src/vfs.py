import base64
import csv
from pathlib import PurePosixPath as Path


class VFS:
    def __init__(self):
        self.nodes = {Path("/"): None}

    @classmethod
    def load(cls, filename):
        fs = cls()
        with filename.open(encoding="utf-8-sig", newline="") as stream:
            rows = csv.reader(stream, strict=True)
            try:
                fs.read(rows)
            except (ValueError, csv.Error) as error:
                msg = f"CSV, строка {rows.line_num}: {error}"
                raise ValueError(msg) from error
        return fs

    def read(self, rows):
        if next(rows, None) != ["path", "type", "data"]:
            raise ValueError("ожидается заголовок path,type,data")
        for raw, kind, data in rows:
            path = Path(raw)
            if not raw.startswith("/") or raw.startswith("//"):
                raise ValueError(f"нужен абсолютный путь {raw!r}")
            if str(path) != raw or ".." in path.parts or "\0" in raw:
                raise ValueError(f"некорректный путь {raw!r}")
            if path in self.nodes:
                raise ValueError(f"повтор пути {raw}")
            self.nodes[path] = decode(kind, data)
        for path in self.nodes:
            self.directory(path.parent)

    def directory(self, path):
        if path not in self.nodes:
            raise ValueError(f"{path}: нет такого каталога")
        if self.nodes[path] is not None:
            raise ValueError(f"{path}: не каталог")

    def children(self, path):
        self.directory(path)
        return sorted(p for p in self.nodes if p != path and p.parent == path)


def decode(kind, data):
    if kind == "dir" and not data:
        return None
    if kind == "file":
        try:
            return base64.b64decode(data, validate=True)
        except ValueError as error:
            raise ValueError("некорректный Base64") from error
    raise ValueError("ожидается file или dir без данных")


def resolve(fs, cwd, raw):
    if not raw:
        raise ValueError("пустой путь")
    path = Path("/") if raw.startswith("/") else cwd
    for part in raw.split("/"):
        fs.directory(path)
        if part == "..":
            path = path.parent
        elif part not in ("", "."):
            path = path / part
        if path not in fs.nodes:
            raise ValueError(f"{path}: нет такого файла или каталога")
    return path
