---
name: qa
description: Interactive QA sessions and bug reports. File reproducible local issues from user feedback.
---

# QA session

Handle one report at a time until the user finishes.

1. Listen first. If unclear, ask at most 2–3 short questions about expected versus actual behavior, reproduction steps and frequency. Reproduction steps are mandatory. Ask for missing steps before filing.
2. Read the relevant code and `CONTEXT.md` if present to identify intended behavior and domain terms. Keep investigation read-only.
3. Keep symptoms of one underlying behavior together. Split distinct failure modes or independently fixable areas into thin, separately verifiable issues. File blockers first so you can cite actual local filenames. Mark only genuine dependencies to allow parallel work.
4. Use the current project’s tracker conventions, including `docs/agents/issue-tracker.md` at the project root if present. For local Markdown issues, start with `Status: needs-triage` or the project’s equivalent. Without a configured tracker, return drafts in chat. Only publish externally on explicit request.

Write from the user's perspective in project terms. Omit source paths, line numbers and implementation details. Aim for a 30-second read.

## Single issue

```
## What happened

[Describe the actual behavior the user experienced, in plain language]

## What I expected

[Describe the expected behavior]

## Steps to reproduce

1. [Concrete, numbered steps a developer can follow]
2. [Use domain terms from the codebase, not internal module names]
3. [Include relevant inputs, flags, or configuration]

## Additional context

[Any extra observations from the user or from codebase exploration that help frame the issue — e.g. "this only happens when using the Docker layer, not the filesystem layer" — use domain language but don't cite files]
```

## Each sub-issue

```
## Parent issue

<parent-issue-filename> (if you created a tracking issue) or "Reported during QA session"

## What's wrong

[Describe this specific behavior problem — just this slice, not the whole report]

## What I expected

[Expected behavior for this specific slice]

## Steps to reproduce

1. [Steps specific to THIS issue]

## Blocked by

- <issue-filename> (if this issue can't be fixed until another is resolved)

Or "None — can start immediately" if no blockers.

## Additional context

[Any extra observations relevant to this slice]
```

Share local paths and summarize dependencies after each report. Continue without batching reports.
