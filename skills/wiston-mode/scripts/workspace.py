"""Shared working-directory boundary for portable wiston-mode helpers."""

from pathlib import Path
import stat


INSTALL = Path(__file__).resolve().parents[1]


def linked(path):
    info = path.lstat()
    return bool(stat.S_ISLNK(info.st_mode)
                or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT)


def workspace(path="."):
    candidate = Path(path).expanduser()
    root = candidate.resolve(strict=True)
    home = Path.home().resolve()
    if not root.is_dir() or linked(candidate):
        raise ValueError("Use an existing project directory, not a link")
    if (root == root.parent or root == home or root in home.parents
            or root.is_relative_to(INSTALL) or root in INSTALL.parents):
        raise ValueError("Run from a project directory or supply --root PROJECT")
    return root


def root_argument(parser):
    parser.add_argument("--root", default=".", metavar="PROJECT",
                        help="project directory, defaults to the working directory")
