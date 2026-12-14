"""为当前仓库的本地任务追加一条决策及其验证依据。"""

import argparse
from datetime import datetime
import os
from pathlib import Path, PureWindowsPath
import re
import stat
import sys

from workspace import root_argument, workspace

try:
    from ntpath import isreserved
except ImportError:  # Python 3.10–3.12
    def isreserved(name):
        return PureWindowsPath(name).is_reserved()


FIELDS = ("phase", "decision", "why", "evidence", "result")
HEADER = "ts\t" + "\t".join(FIELDS) + "\n"


def cell(value):
    value = re.sub(r"[\x00-\x1f\x7f\u0085\u2028\u2029\ufeff]+", " ", value).strip()
    if not value:
        raise ValueError("记录字段不能为空")
    return "'" + value if value[0] in "=+-@＝＋－＠" else value


def checked(path, directory=False):
    info = path.lstat()
    # Windows 目录联接也能跳出工作区，不能只检查符号链接。
    if getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        raise ValueError(f"拒绝重解析点 {path}")
    if directory:
        if not stat.S_ISDIR(info.st_mode):
            raise ValueError(f"需要普通目录 {path}")
    elif not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
        raise ValueError(f"需要无链接的普通文件 {path}")
    return info


def append_decision(task, *, root=".", **values):
    root = workspace(root)
    if not re.fullmatch(r"[\w-]+", task) or isreserved(task):
        raise ValueError("任务名只允许字母、汉字、数字、下划线和短横线，排除系统保留名")
    stamp = datetime.now().astimezone().isoformat(timespec="seconds")
    row = "\t".join([stamp] + [cell(values[key]) for key in FIELDS]) + "\n"
    scratch = root / ".scratch"
    folder = scratch / task
    for directory in (scratch, folder):
        directory.mkdir(exist_ok=True)
        checked(directory, directory=True)
    path = folder / "decisions.tsv"
    try:
        checked(path)
    except FileNotFoundError:
        pass
    with path.open("ab") as stream:
        checked(scratch, directory=True)
        checked(folder, directory=True)
        info = checked(path)
        if not os.path.samestat(info, os.fstat(stream.fileno())):
            raise ValueError("打开时日志文件已改变")
        stream.write(((HEADER if not info.st_size else "") + row).encode("utf-8"))
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    root_argument(parser)
    for key in ("task", *FIELDS):
        parser.add_argument("--" + key, required=True)
    try:
        print(append_decision(**vars(parser.parse_args())))
    except (OSError, ValueError, RuntimeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    if os.name == "nt":
        sys.stdout.reconfigure(encoding="utf-8")
    main()
