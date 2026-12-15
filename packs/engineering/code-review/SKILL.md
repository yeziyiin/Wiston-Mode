---
name: code-review
description: Review a branch, PR or work in progress since a fixed point against repo standards and the issue or PRD.
---

# Review since a fixed point

1. Use the requested commit, branch, tag or merge-base. Ask if missing. Check `git rev-parse <fixed-point>`, capture `git diff <fixed-point>...HEAD` and `git log <fixed-point>..HEAD --oneline`. For explicitly requested uncommitted work, also include staged, unstaged and relevant untracked changes. Stop before delegating on invalid refs or an empty combined scope.
2. Find the spec in order. Resolve commit references (`#123`, `Closes #45`, `!67`) via the current project’s tracker if available. Check `docs/agents/issue-tracker.md` at the project root for its conventions. Then try the supplied path, then matching branch/feature documents in `docs/`, `specs/` or `.scratch/`. Otherwise ask where the spec is. If none exists, skip its reviewer and report “no spec available”.
3. Locate documented standards, including applicable project instructions, `CODING_STANDARDS.md` and `CONTRIBUTING.md`.

## Independent reviews

Launch the applicable `general-purpose` reviewers in parallel in one message where available. Give each the same complete diff command, scope and commit list. Each reports under 400 words.

- Give the **Standards** reviewer the standards files and paste the entire baseline below. For each affected file/hunk, cite the file and rule for documented violations. Name possible smells and quote the hunk. Separate hard violations from judgment calls.
- Give the **Spec** reviewer the spec path or contents. Identify missing, partial or incorrectly implemented requirements and unrequested behavior. Quote the relevant spec line for each finding.

Present each report intact or lightly edited under `## Standards` and `## Spec`. Keep rankings separate. End with one line giving counts and worst issue, if any, per axis.

## Smell baseline (Fowler, *Refactoring*, ch. 3)

Use even without documented standards. Repo rules override the baseline. Skip anything tooling enforces. Smells are always judgment calls.

- Mysterious Name — unclear purpose → rename or revisit design.
- Duplicated Code — repeated logic across hunks/files → extract it.
- Feature Envy — mostly reads another object's data → move behavior there.
- Data Clumps — fields always travel together → group into a type.
- Primitive Obsession — primitive hides a domain concept → introduce its type.
- Repeated Switches — same type branches recur → share a map or use polymorphism.
- Shotgun Surgery — one change scattered across files → colocate related code.
- Divergent Change — one module changes for unrelated reasons → split it.
- Speculative Generality — unneeded abstraction, parameter or hook → inline or remove.
- Message Chains — caller traverses object graph → hide traversal behind a method.
- Middle Man — wrapper delegates almost everything → call target directly.
- Refused Bequest — subclass ignores inherited behavior → favor composition.
