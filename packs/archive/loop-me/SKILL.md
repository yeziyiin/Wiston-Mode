---
name: loop-me
description: Interview me to design recurring workflows in this workspace.
disable-model-invocation: true
argument-hint: "A workflow to design, or nothing to go find one"
---

# Workflow interview

Use `/grilling` one question at a time with a recommended answer. If `NOTES.md` is thin or empty, first interview the user about their tools, channels and terminology. Record raw notes and resolve fuzzy terms there.

Look for nested recurring patterns (career, week, morning, repeated task), including unnoticed ones worth delegating. A **workflow** specifies a pattern. A **loop** is that pattern in action. Create, update or remove specs as decisions resolve, following workspace permissions. `workflows/*.md` is authoritative, one spec per workflow. Deliver specs only.

Use these concepts as needed. AI, checkpoints and schedules are optional.

- **Trigger** — an event (email, issue) or schedule (every morning). Events are usually more efficient.
- **Checkpoint** — a human verifies or decides. Autonomous workflows may have none.
- **Push right** — do as much as possible before asking, aiming for one late decision.
- **Brief** — give the reviewer a concise account of what was produced, why and a link to the asset. Keep raw output out of the brief.

Continue until an implementer could build each workflow without asking another question.
