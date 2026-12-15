---
name: setup-matt-pocock-skills
description: Configure the repo’s tracker, triage labels and domain docs before first engineering use.
disable-model-invocation: true
---

# Set up Matt Pocock’s skills

## Inspect before configuring

Check `git remote -v`, `.git/config`, root `AGENTS.md` and `CLAUDE.md` (including any `## Agent skills` block), `CONTEXT.md`, `CONTEXT-MAP.md`, `docs/adr/`, `src/*/docs/adr/`, `docs/agents/` and `.scratch/` for existing conventions.

## Confirm choices one at a time

Summarize what exists and what is missing. For each decision, explain its purpose, effects, choices and default in plain language. Wait for an answer before moving on.

1. `to-issues`, `triage`, `to-prd` and `qa` use the **issue tracker** to find and publish work. Default to GitHub (`gh issue create`) for GitHub remotes, GitLab ([`glab`](https://gitlab.com/gitlab-org/cli)) for gitlab.com or self-hosted GitLab. Offer both, local Markdown under `.scratch/<feature>/` or another tracker such as Jira or Linear. For custom workflows, ask for a paragraph describing the process.
   - Only for GitHub/GitLab, ask whether external PRs should enter `/triage` as issues with code, using the same labels and states while excluding collaborators' ongoing PRs. Default to no. Record the choice in `docs/agents/issue-tracker.md`.
2. For **triage labels**, ask about existing strings to avoid duplicates (e.g. `bug:triage`). Default to the role names themselves. Explain `needs-triage` (maintainer evaluation), `needs-info` (waiting for reporter), `ready-for-agent` (fully specified for autonomous work), `ready-for-human` (human implementation) and `wontfix` (no action).
3. `improve-codebase-architecture`, `diagnosing-bugs` and `tdd` read **domain docs** for glossary terms and prior decisions. Confirm single context (usual root `CONTEXT.md` and `docs/adr/`) or multiple contexts (root `CONTEXT-MAP.md` pointing to per-context glossaries).

## Preview, then write

Choose existing `CLAUDE.md` first, otherwise existing `AGENTS.md`. If neither exists, ask which to create. Never create a second entrypoint.

Show the block and all three proposed documents. Let the user edit and confirm before writing. Replace any existing block in place, preserving surrounding edits.

```markdown
## Agent skills

### Issue tracker

[one-line summary of where issues are tracked, plus whether external PRs are a triage surface]. See `docs/agents/issue-tracker.md`.

### Triage labels

[one-line summary of the label vocabulary]. See `docs/agents/triage-labels.md`.

### Domain docs

[one-line summary of layout — "single-context" or "multi-context"]. See `docs/agents/domain.md`.
```

Adapt the linked templates for `docs/agents/`.

- `issue-tracker.md` — [GitHub](./issue-tracker-github.md), [GitLab](./issue-tracker-gitlab.md) or [local](./issue-tracker-local.md). Write custom tracker instructions from the user's description.
- [triage-labels.md](./triage-labels.md) — map each role.
- [domain.md](./domain.md) — document layout and reading rules.

Confirm completion and name the consuming skills. Users can edit `docs/agents/*.md` directly. Rerun only to switch trackers or start over.
