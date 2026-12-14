"""Inventory local guidance candidates by path. Bytes measure storage, not active tokens."""

import argparse
from collections import defaultdict
import hashlib
import json
import os
from pathlib import Path
import re
import sys

from workspace import linked, root_argument, workspace


SKIP = {".git", ".hg", ".svn", ".vs", ".venv", "__pycache__", "node_modules", ".cache"}
DOC_NAME = re.compile(r"^(?:gdd|prd|spec|requirements|context)[_. -]")
MARKUP = (".md", ".mdc", ".mdx", ".markdown", ".rst", ".adoc")
RULE_FILES = {".cursorrules", ".clinerules", ".windsurfrules", ".github-copilot-instructions"}
DOC_DIRS = {"document", "docs", "doc", "gdd", "requirements", "specs", "handbooks"}
VENDOR = {"vendor", "thirdparty", "third_party", "external"}


def category(path):
    parts = path.lower().split("/")
    dirs, name = set(parts[:-1]), parts[-1]
    if name in {"agents.md", "agents.override.md"}:
        return "codex-root" if not dirs else "codex-nested"
    if name == "skill.md":
        return "skill"
    if name in RULE_FILES or name in {"claude.md", "claude.local.md", "gemini.md",
                                     "copilot-instructions.md"} or name.endswith((".instructions.md", ".mdc")):
        return "tool-rule"
    if "skills" in dirs:
        return "skill-reference"
    if dirs & {".cursor", ".claude", ".clinerules", ".windsurf"} and "rules" in dirs:
        return "tool-rule"
    if dirs & {"prompts", "agents", "commands"} and "docs" not in dirs:
        return "agent-prompt"
    if dirs & DOC_DIRS or DOC_NAME.match(name):
        return "project-doc"
    if dirs & {".workbuddy", ".scratch", "handoff", "memory"}:
        return "history"
    return "vendor-doc" if dirs & VENDOR else "other-doc"


def skill_name(data, path):
    text = data.decode("utf-8-sig", errors="replace")
    header = re.match(r"\A---[ \t]*\r?\n(.*?)^---[ \t]*\r?$", text, re.M | re.S)
    name = re.search(r"^name:[ \t]*['\"]?([\w.-]+)", header[1], re.M) if header else None
    return name[1] if name else Path(path).parent.name


def documents(root, errors):
    def on_error(exc):
        errors.append(str(exc))

    for folder, dirs, files in os.walk(root, onerror=on_error):
        parent = Path(folder)
        rel = parent.relative_to(root)
        for name in dirs[:]:
            try:
                if name.lower() in SKIP or linked(parent / name):
                    dirs.remove(name)
            except OSError as exc:
                dirs.remove(name)
                on_error(exc)
        extra = bool({p.lower() for p in rel.parts} & (DOC_DIRS | {"skills", "rules", "prompts", ".clinerules"}))
        for filename in files:
            name = filename.lower()
            if name.endswith(".lua.txt") or not (name.endswith(MARKUP) or name in RULE_FILES or
                                                 (name.endswith(".txt") and (extra or DOC_NAME.match(name)))):
                continue
            path = parent / filename
            try:
                if linked(path) or not path.is_file():
                    continue
                yield (rel / filename).as_posix(), path.read_bytes()
            except OSError as exc:
                on_error(exc)


def inventory(root=".", user_skills=False):
    root = workspace(root)
    files, errors = [], []
    hashes, skills = defaultdict(list), defaultdict(list)
    totals = defaultdict(lambda: {"files": 0, "bytes": 0})
    sources = [("", root)]
    if user_skills:
        for prefix in ("~/.agents/skills", "~/.codex/skills"):
            folder = Path(prefix).expanduser()
            if folder.is_dir():
                sources.append((prefix + "/", folder))
    for prefix, folder in sources:
        for relative, data in documents(folder, errors):
            path = prefix + relative
            kind = category(path)
            group = "user-" + kind if prefix else kind
            item = {"path": path, "category": group, "bytes": len(data)}
            totals[group]["files"] += 1
            totals[group]["bytes"] += len(data)
            if kind == "skill":
                item["skill"] = skill_name(data, path)
                skills[item["skill"]].append(path)
            hashes[hashlib.sha256(data).hexdigest()].append(path)
            files.append(item)
    return {
        "summary": dict(sorted(totals.items())),
        "duplicates": sorted(sorted(paths) for paths in hashes.values() if len(paths) > 1),
        "skill_collisions": {k: sorted(v) for k, v in sorted(skills.items()) if len(v) > 1},
        "files": sorted(files, key=lambda x: x["path"]),
        "errors": sorted(errors),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    root_argument(parser)
    parser.add_argument("--user-skills", action="store_true", help="Include ~/.agents/skills and ~/.codex/skills")
    parser.add_argument("--json", action="store_true", help="Show every path and exact duplicate group")
    args = parser.parse_args()
    try:
        result = inventory(args.root, args.user_skills)
    except (OSError, ValueError, RuntimeError) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"{'Candidate group':24} {'Files':>6} {'Bytes':>12}")
        for kind, stats in result["summary"].items():
            print(f"{kind:24} {stats['files']:6} {stats['bytes']:12}")
        print(f"Total files {len(result['files'])}, byte-identical groups {len(result['duplicates'])}")
        for name, paths in result["skill_collisions"].items():
            print(f"Shared skill name {name}  {', '.join(paths)}")
        for error in result["errors"]:
            print(error, file=sys.stderr)
    return int(bool(result["errors"]))


if __name__ == "__main__":
    if os.name == "nt":
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
