---
name: to-issues
description: Split a plan, spec or PRD into independent, end-to-end tracker issues.
disable-model-invocation: true
---

# To issues

Follow the current project’s tracker and label conventions. Check `docs/agents/issue-tracker.md` and `docs/agents/triage-labels.md` at the project root if present. Without a configured tracker or authorization to publish, return drafts in chat. Use `/setup-matt-pocock-skills` when setup is requested.

1. Start from the conversation. For a supplied issue number, URL or path, read the entire issue and comments. Explore the relevant code if needed. Use glossary terms in titles and bodies and respect relevant ADRs.
2. Draft thin vertical slices (tracer bullets).

<vertical-slice-rules>

- Put any enabling prefactoring first.
- Each slice delivers a complete path across all relevant layers (schema, API, UI, tests).
- Each can be demonstrated or verified independently.

</vertical-slice-rules>

3. Number the proposals. For each, show **Title**, **Blocked by** and **User stories covered** if available. Check granularity, dependencies and any merges or splits with the user. Iterate until approved.
4. Prepare one issue per approved slice. When authorized, publish blockers first so dependencies use real identifiers. Default to `Status: ready-for-agent` or its project equivalent unless directed otherwise. Never close or modify the parent.

<issue-template>
## Parent

Reference the source issue. Omit this section if none.

## What to build

Describe the end-to-end behavior. Omit file paths and code, except a minimal, attributed prototype excerpt that captures a decision (state machine, reducer, schema, type shape) more precisely than prose.

## Acceptance criteria

- [ ] Criterion 1
- [ ] Criterion 2
- [ ] Criterion 3

## Blocked by

- A reference to the blocking ticket (if any)

Or "None - can start immediately" if no blockers.

</issue-template>
