"""Read-only report for target files in a single project or nested Git worktrees."""

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

from workspace import root_argument, workspace


def git(folder, *args):
    env = os.environ.copy()
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR"):
        env.pop(key, None)
    result = subprocess.run(
        ["git", "--no-optional-locks", "-c", "core.quotepath=false", "-C", str(folder), *args],
        capture_output=True, text=True, encoding="utf-8", errors="replace", env=env,
    )
    if result.returncode:
        raise RuntimeError(f"{folder}  {result.stderr.strip() or 'Git failed'}")
    return result.stdout.rstrip("\r\n")


def groups(root, targets):
    owners = {}
    for raw in targets:
        if not raw.strip():
            raise ValueError("Empty target")
        path = root / raw
        if ".." in path.relative_to(root).parts:
            raise ValueError(f"Parent traversal in target {raw}")
        target = path.resolve()
        relative = target.relative_to(root)
        folder = target
        while not folder.exists():
            folder = folder.parent
        if not folder.is_dir():
            if target != folder:
                raise ValueError(f"Invalid parent file {folder}")
            folder = folder.parent
        owner = None
        while True:
            if (folder / ".git").exists():
                owner = folder
                break
            if folder == root:
                break
            folder = folder.parent
        owners.setdefault(owner, []).append(relative)
    return owners


def report(owner):
    if owner is None:
        print("No Git worktree found within the selected root")
        return
    print(f"Repository {owner}")
    if not shutil.which("git"):
        print("Git executable unavailable, branch, HEAD and status not verified")
        return
    if Path(git(owner, "rev-parse", "--show-toplevel")).resolve() != owner:
        raise ValueError(f"Git ownership mismatch for {owner}")
    status = git(owner, "status", "--porcelain=v2", "--branch")
    # Git reports '(initial)' on an unborn branch and '(detached)' for detached HEAD.
    for line in status.splitlines():
        if line.startswith("# branch.oid "):
            print("HEAD", line.removeprefix("# branch.oid "))
        elif line.startswith("# branch.head "):
            print("Branch", line.removeprefix("# branch.head "))
        elif not line.startswith("# "):
            print(line)


def tool_path(name):
    found = shutil.which(name)
    if not found and name == "dws" and os.name == "nt":
        candidate = (Path.home() / ".workbuddy/binaries/node/cli-connector-packages"
                     / "node_modules/dingtalk-workspace-cli/vendor/dws.exe")
        if candidate.is_file():
            return str(candidate.resolve())
    return found


def vault_paths():
    override = os.environ.get("OBSIDIAN_VAULT")
    if override:
        vault = Path(override).expanduser()
        return [vault] if vault.is_dir() else []
    config = Path(os.environ.get("APPDATA", Path.home() / ".config")) / "obsidian/obsidian.json"
    if not config.is_file():
        return []
    entries = json.loads(config.read_text(encoding="utf-8-sig")).get("vaults", {})
    return [Path(v["path"]) for v in entries.values() if v.get("path") and Path(v["path"]).is_dir()]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    root_argument(parser)
    parser.add_argument("paths", nargs="*", help="project-relative or absolute targets, including new files")
    parser.add_argument("--tools", action="store_true", help="report local executables and configured vaults")
    args = parser.parse_args(argv)
    try:
        root = workspace(args.root)
        print("Workspace", root)
        if args.tools:
            for name in ("git", "rg", "python", "node", "codex", "claude", "dws", "teambition-cli", "hindsight", "unity-cli"):
                print(name, tool_path(name) or "not found")
            try:
                print("Obsidian", *vault_paths() or ["no configured vault found"])
            except (OSError, ValueError, AttributeError, TypeError):
                print("Obsidian config unreadable")
        for owner, targets in groups(root, args.paths or ["."]).items():
            report(owner)
            for path in targets:
                print(f"Target {path.as_posix()}")
                if path.name.lower().startswith(".env") or path.suffix.lower() in (
                        ".pem", ".pfx", ".p12", ".jks", ".key", ".keystore"):
                    print("  Potential credential material. Avoid exposing secrets.")
    except (OSError, RuntimeError, ValueError) as exc:
        parser.exit(1, f"Preflight failed  {exc}\n")


if __name__ == "__main__":
    if os.name == "nt":
        sys.stdout.reconfigure(encoding="utf-8")
    main()
