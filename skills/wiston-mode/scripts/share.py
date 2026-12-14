"""Check shared skills, or attach missing skill directories to a named local agent."""

import argparse
import os
from pathlib import Path
import re
import sys

from workspace import linked

SOURCE = Path(__file__).resolve().parents[2]
NAMES = ("wiston-mode", "how", "why", "architect", "interrogate", "reflect",
         "automate-me", "show-me-your-work", "handoff")
AGENTS = ("claude", "codebuddy", "copilot", "workbuddy", "cursor", "gemini")


def check_files(base):
    """Check links from the logical host path, including sibling skill dependencies."""
    for name in NAMES:
        path = base / name / "SKILL.md"
        text = path.read_text(encoding="utf-8-sig")
        if not text.startswith(f"---\nname: {name}\n") or "\ndescription:" not in text:
            raise ValueError(f"Unexpected skill at {path}")
        for doc in (path, *(path.parent / "references").glob("*.md")):
            for target in re.findall(r"\]\(([^#)\s]+)", doc.read_text(encoding="utf-8-sig")):
                if "://" not in target and not (doc.parent / target).is_file():
                    raise ValueError(f"Broken reference in {doc}: {target}")


def attach(source, dest, install=False):
    """Only add absent destinations. Existing local skills take precedence."""
    check_files(source)
    missing, local = [], []
    for name in NAMES:
        target = dest / name
        if not os.path.lexists(target):
            missing.append(name)
        elif target.resolve(strict=True) != (source / name).resolve(strict=True):
            if linked(target) or not (target / "SKILL.md").is_file():
                raise ValueError(f"Conflict: {target}")
            local.append(name)
    if install and missing:
        dest.mkdir(exist_ok=True, parents=True)
        for name in missing:
            target, origin = dest / name, (source / name).resolve(strict=True)
            if os.name == "nt":
                import _winapi
                _winapi.CreateJunction(str(origin), str(target))
            else:
                target.symlink_to(origin, target_is_directory=True)
            if not target.samefile(origin):
                raise RuntimeError(f"Link check failed for {target}")
        missing.clear()
    if not missing:
        check_files(dest)
    return missing, local


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("agent", nargs="+", choices=AGENTS)
    parser.add_argument("--install", action="store_true", help="add missing links for these agents")
    args = parser.parse_args()
    errors = False
    for agent in args.agent:
        directory = Path.home() / ("." + agent) / "skills"
        try:
            missing, local = attach(SOURCE, directory, args.install)
            print(agent, "linked", len(NAMES) - len(local) - len(missing),
                  "kept local", local, "missing", missing)
            errors |= bool(missing)
        except (OSError, ValueError, RuntimeError) as exc:
            print(agent, exc, file=sys.stderr)
            errors = True
    return int(errors)


if __name__ == "__main__":
    sys.exit(main())
