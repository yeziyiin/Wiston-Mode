---
name: domain-modeling
description: Refine domain terms and ubiquitous language. Maintain CONTEXT.md and architectural decision records.
---

# Domain modeling

Use when changing the model. Reading existing terms alone needs no modeling session.

## Locate the context

By default use root `CONTEXT.md` and `docs/adr/`.

```
/
├── CONTEXT.md
├── docs/
│   └── adr/
│       ├── 0001-event-sourced-orders.md
│       └── 0002-postgres-for-write-model.md
└── src/
```

If `CONTEXT-MAP.md` exists, follow it to the relevant glossary and local ADRs. Root ADRs then cover system-wide decisions.

```
/
├── CONTEXT-MAP.md
├── docs/
│   └── adr/                          ← system-wide decisions
├── src/
│   ├── ordering/
│   │   ├── CONTEXT.md
│   │   └── docs/adr/                 ← context-specific decisions
│   └── billing/
│       ├── CONTEXT.md
│       └── docs/adr/
```

Create files and directories only when the first term or decision needs recording.

## During design

- Challenge glossary conflicts immediately. “Cancellation means X in the glossary. Do you mean Y here?” Propose precise terms for vague or overloaded ones. “Does account mean Customer or User?”
- Test relationships with invented edge cases and check claims against code. “The code cancels whole Orders. Should partial cancellation be possible?”
- As each term resolves, update `CONTEXT.md` using [CONTEXT-FORMAT.md](./CONTEXT-FORMAT.md). Keep it strictly a glossary. Exclude specs, scratch notes and implementation details.
- Offer an [ADR](./ADR-FORMAT.md) only when a choice is costly to reverse, surprising without context **and** the result of a real trade-off between alternatives.
