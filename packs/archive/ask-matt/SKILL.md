---
name: ask-matt
description: Choose a skill or workflow for this project.
disable-model-invocation: true
---

# Ask Matt

Recommend the next skill and the relevant branch. Check which skills are available in this workspace. If an optional skill is missing, describe its next step. For initial tracker, triage or domain-doc configuration, suggest `/setup-matt-pocock-skills` if needed. Custom trackers work too.

## From idea to delivery

1. In a codebase, `/grill-with-docs` interviews via `/grilling` and records domain terms in `CONTEXT.md` and decisions in ADRs. Without a repo, use `/grilling` alone for a stateless interview.
2. If a state, business rule or UI needs a runnable answer, use `/handoff` for a new session. Use `/prototype` for one design question, keep the answer, discard the prototype and `/handoff` the result back to the original thread. Prototypes also work standalone.
3. For one session, `/implement` in place. For multiple sessions, `/to-prd` then `/to-issues` in the interview thread. Start each `/implement` fresh with the PRD and one independent issue.
4. `/implement` uses `/tdd` one red-green slice at a time, then `/code-review` against Standards and Spec. Commit only on explicit request. Use either directly for a test-first behavior or branch/PR review since a fixed point.

Keep the interview through `/to-issues` together without clearing or compacting. If nearing the model’s [smart zone](https://www.aihero.dev/ai-coding-dictionary/smart-zone) limit, use `/handoff` and carry its summary into a fresh thread. Use built-in `/compact` only between phases when staying in the same thread and losing verbatim history is acceptable.

## Other starting points

- Raw incoming bugs/requests → `/triage` → `/implement` when agent-ready. Skip triage for your own issues and approved `/to-issues` output.
- Hard failures, flakes or regressions → `/diagnosing-bugs`. Get one failing command before theorizing. Fix with a regression test or flag the missing test seam for `/improve-codebase-architecture` afterward.
- Codebase upkeep → `/improve-codebase-architecture` finds modules worth deepening. Take a candidate to `/grill-with-docs`.
- Vocabulary → `/domain-modeling` resolves ambiguous terms and records hard-to-reverse decisions. `/codebase-design` defines deep modules, interfaces, seams, adapters, leverage and locality for architecture work and TDD.
- Multi-session learning in this directory → `/teach`. Skill writing or editing → `/writing-great-skills`.
