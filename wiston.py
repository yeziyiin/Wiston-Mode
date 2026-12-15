"""Install portable Wiston skills from this checkout. No network or package manager."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parent
LOCK = ROOT / "packs.lock.json"
PACKS = ("core", "engineering", "integrations", "dingtalk", "archive")
AGENTS = ("claude", "codebuddy", "copilot", "workbuddy", "cursor", "gemini")
GROUPS = ("core", "dingtalk")  # sibling Markdown links must stay valid
DESKTOP_FILES = (".DS_Store", "Thumbs.db")
REQUIRES = {
    "implement": ("tdd", "code-review"),
    "tdd": ("code-review",),
    "grill-with-docs": ("grilling", "domain-modeling"),
    "improve-codebase-architecture": ("codebase-design", "domain-modeling", "grilling"),
    "triage": ("domain-modeling", "grilling"),
    "loop-me": ("grilling",),
    "wayfinder": ("domain-modeling", "grilling", "prototype"),
}
MATT = "mattpocock-MIT.txt"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def linked(path):
    info = path.lstat()
    return stat.S_ISLNK(info.st_mode) or bool(
        getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT)


def files(directory):
    """Materialize only ordinary files. Never copy through a link."""
    require(not linked(directory) and directory.is_dir(), f"Expected a directory: {directory}")
    result = {}
    for path in directory.iterdir():
        require(not linked(path), f"Unexpected link: {path}")
        if path.name in DESKTOP_FILES and path.is_file():
            continue
        if path.is_dir():
            if path.name != "__pycache__":
                for name, data in files(path).items():
                    result[f"{path.name}/{name}"] = data
        elif path.is_file() and path.suffix not in (".pyc", ".pyo"):
            result[path.name] = path.read_bytes()
        elif not path.is_file():
            raise ValueError(f"Unsupported file: {path}")
    return result


def fingerprint(content):
    digest = hashlib.sha256()
    for name, data in sorted(content.items()):
        digest.update(name.encode() + b"\0" + hashlib.sha256(data).digest())
    return digest.hexdigest()


def notices(pack, name):
    if pack in ("engineering", "archive") or name == "obsidian-vault":
        return (MATT,)
    if pack == "dingtalk":
        return ("dingtalk-Apache-2.0.txt", "dingtalk-NOTICE.txt")
    if name == "hindsight-coding-agent":
        return ("hindsight-MIT.txt",)
    return ()


def catalog():
    """Build the installation payloads, including notices for standalone copies."""
    licenses = files(ROOT / "licenses")
    require(not linked(ROOT / "packs"), "Linked pack root")
    packages, payloads = {}, {}
    for pack in PACKS:
        folder = ROOT / "skills" if pack == "core" else ROOT / "packs" / pack
        require(not linked(folder), f"Linked pack: {folder}")
        packages[pack] = []
        for path in sorted(folder.iterdir()):
            name = path.name
            if name in DESKTOP_FILES and not linked(path) and path.is_file():
                continue
            require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name)
                    and name not in payloads and name not in PACKS, f"Invalid or duplicate skill: {path}")
            content = files(path)
            text = content["SKILL.md"].decode("utf-8-sig").replace("\r\n", "\n")
            require(text.startswith(f"---\nname: {name}\n") and "\ndescription: " in text.split("---", 2)[1],
                    f"Invalid SKILL.md: {path}")
            for notice in notices(pack, name):
                target = "licenses/" + notice
                require(target not in content, f"License collision in {name}")
                content[target] = licenses[notice]
            packages[pack].append(name)
            payloads[name] = content
    for name, deps in REQUIRES.items():
        require(name in payloads and set(deps) <= payloads.keys(), f"Unknown dependency for {name}")
    return packages, payloads


def lock_data(packages, payloads):
    return {pack: {n: fingerprint(payloads[n]) for n in names} for pack, names in packages.items()}


def select(packages, choices):
    owners = {name: pack for pack, names in packages.items() for name in names}
    todo = list(choices or ["core"])
    selected = set()
    while todo:
        name = todo.pop()
        if name in packages:
            todo.extend(packages[name])
            continue
        require(name in owners, f"Unknown pack or skill: {name}")
        if name in selected:
            continue
        selected.add(name)
        if owners[name] in GROUPS:
            todo.extend(packages[owners[name]])
        todo.extend(REQUIRES.get(name, ()))
    return sorted(selected)


def destination(folder):
    folder = folder.expanduser()
    require(folder.is_absolute(), f"Use an absolute target: {folder}")
    require(".." not in folder.parts, f"Use a path without '..': {folder}")
    for parent in (folder, *folder.parents):
        if os.path.lexists(parent):
            require(parent.is_dir() and not linked(parent), f"Unsafe installation path: {parent}")
            require(not os.path.lexists(parent / "SKILL.md"), f"Inside a skill directory: {parent}")
    directory = folder.resolve()
    require(directory != directory.parent and directory != Path.home().resolve()
            and not directory.is_relative_to(ROOT) and directory not in ROOT.parents,
            f"Use a separate skills directory: {directory}")
    return directory


def plan(names, payloads, target, agents):
    base = destination(target or Path.home() / ".agents/skills")
    # Some hosts place their entire profile on a different drive via a junction.
    agent_dirs = [(Path.home() / ("." + host)).resolve() / "skills" for host in dict.fromkeys(agents)]
    folders = [base, *(destination(d) for d in agent_dirs)]
    for i, folder in enumerate(folders):
        for other in folders[:i]:
            require(not folder.is_relative_to(other) and not other.is_relative_to(folder),
                    f"Overlapping destinations: {folder} and {other}")
    pending, conflicts = [], []
    for folder in folders:
        for name in names:
            path = folder / name
            source = base / name if folder != base else None
            if not os.path.lexists(path):
                pending.append((path, source))
                print("LINK" if source else "ADD ", path)
            elif source and linked(path) and path.resolve() == source and source.is_dir():
                print("OK  ", path)
            elif not source and not linked(path) and path.is_dir() and files(path) == payloads[name]:
                print("OK  ", path)
            else:
                print("KEEP", path)
                conflicts.append(path)
    require(not conflicts, f"{len(conflicts)} conflict(s). Kept existing files. No installation started.")
    return pending


def install(steps, payloads):
    for path, source in steps:
        path.parent.mkdir(parents=True, exist_ok=True)
        require(not os.path.lexists(path), f"Target appeared: {path}")
        if source:
            if os.name == "nt":
                import _winapi
                _winapi.CreateJunction(str(source), str(path))
            else:
                path.symlink_to(source, target_is_directory=True)
            require(path.samefile(source), f"Link verification failed: {path}")
        else:
            with TemporaryDirectory(dir=path.parent, prefix=".wiston-") as tmp:
                staging = Path(tmp) / "payload"
                for name, data in payloads[path.name].items():
                    dest = staging / name
                    dest.parent.mkdir(exist_ok=True, parents=True)
                    dest.write_bytes(data)
                require(files(staging) == payloads[path.name], f"Copy verification failed: {path}")
                require(not os.path.lexists(path), f"Target appeared: {path}")
                staging.rename(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("list", help="list all packs and skills")
    sub.add_parser("verify", help="verify the source bundle and license hashes")
    for action in ("plan", "install", "check"):
        command = sub.add_parser(action)
        command.add_argument("selection", nargs="*", help="pack or skill names (default: core)")
        group = command.add_mutually_exclusive_group()
        group.add_argument("--target", type=Path, help="standalone skills directory")
        group.add_argument("--agent", choices=AGENTS, action="append", default=[],
                           help="also link selected skills to this agent (repeatable)")
    args = parser.parse_args()
    packages, payloads = catalog()
    actual = lock_data(packages, payloads)
    expected = json.loads(LOCK.read_text(encoding="utf-8"))
    require(isinstance(expected, dict) and all(isinstance(v, dict) for v in expected.values()),
            "Invalid bundle manifest")
    for pack, items in actual.items():
        if expected.get(pack) != items:
            old = expected.get(pack, {})
            changed = sorted(n for n in old.keys() | items.keys() if old.get(n) != items.get(n))
            raise ValueError(f"Bundle mismatch in {pack}: {', '.join(changed)}")
    require(actual == expected, "Bundle manifest mismatch")
    if args.action == "verify":
        print(f"Verified {len(packages)} packs, {len(payloads)} skills")
        return 0
    if args.action == "list":
        for group, names in packages.items():
            print(f"{group} ({len(names)})  {' '.join(names)}")
        return 0

    names = select(packages, args.selection)
    pending = plan(names, payloads, args.target, args.agent)
    if args.action == "install":
        try:
            install(pending, payloads)
        except (OSError, ValueError, RuntimeError):
            print("Installation interrupted. Completed entries were kept. "
                  "Run check, correct the error and repeat install.", file=sys.stderr)
            raise
        print(f"Installed {len(pending)} new directories or links")
    elif args.action == "check" and pending:
        print(f"Missing {len(pending)} directories or links", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, RuntimeError) as exc:
        sys.exit(f"Error: {exc}")
