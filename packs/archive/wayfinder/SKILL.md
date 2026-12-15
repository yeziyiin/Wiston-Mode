---
name: wayfinder
description: Map and investigate a foggy goal one ticket at a time.
disable-model-invocation: true
---

Use one compact Markdown map per effort, from software to course content. Keep it alongside the project for version control. Each session reads the whole map, so link ticket assets and keep only decisions and dependencies inline.

## Structure

Give each ticket a unique short dash-case slug such as `relational-db`, `auth-strategy` or `cache-layer`. Use the slug in prose and every dependency. The title after the colon is optional. Size each ticket for one 100K-token agent session.

```markdown
## relational-db: Relational Or Non-Relational Database?

Blocked by: <slug>, <slug>
Status: open | in-progress | resolved
Type: Research | Prototype | Grilling | Task

### Question

<question-here>

### Answer

<answer-here>
```

A ticket is **unblocked** once every `Blocked by` dependency is resolved. Keep the **fog of war** beyond this frontier. Chart only what current evidence reveals.

An optional `## Notes` block can specify the domain, skills to `consult` each session and standing preferences.

## Ticket types

- **Grilling** is the default. Use `/grilling` and `/domain-modeling` and ask one question at a time.
- **Research** draws on knowledge beyond the working directory, such as documentation, third-party APIs or local knowledge bases. Save a Markdown summary as an asset.
- **Prototype** answers how something should look or behave. Save a cheap, concrete asset such as an outline, rough take, stub or UI/logic code via `/prototype`.
- **Task** covers necessary work with no open decision, such as moving data, registering for a service or provisioning access. Automate within scope or supply a precise manual checklist. Resolve only once done. Record the action and facts needed later, such as credential locations, new URLs or row counts. Omit secrets.

## Invocation

Always end with a [handoff](#handoff).

### Chart the map

For a loose idea, use `/grilling` and `/domain-modeling` to surface decisions. Map the frontier and record trivial answers inline. Stop after charting. If no unknowns emerge, skip creating a map.

### Work through the map

1. Given a map path, load the whole map including Notes. Use the requested ticket slug if supplied. Otherwise choose the first [unblocked](#structure) `open` ticket in document order.
2. [Claim it](#structure) by saving `Status: in-progress` before work. Parallel sessions skip claimed tickets. Re-read before writes to preserve concurrent edits.
3. Work only this ticket. Consult skills listed in Notes and those for its type.
4. Record the answer and set `Status: resolved` when complete. Add discovered tickets with correct dependency edges. Update or remove invalidated tickets.

## Handoff

Close with a copyable **Next steps** block for fresh sessions after clearing context.

**Open tickets remain.** List unblocked open tickets, one command for automatic selection and one pinned command per available ticket. Paste one line per fresh window.

> **Next steps** — 3 tickets unblocked: `auth-strategy`, `cache-layer`, `rate-limits`.
> Clear the context, then open fresh sessions.
>
> **One session** — resolves the next unblocked ticket:
> ```
> Invoke /wayfinder with the map at <path>.
> ```
>
> **Parallel** — paste one line per window, up to all 3:
> ```
> Invoke /wayfinder with the map at <path>, ticket auth-strategy.
> Invoke /wayfinder with the map at <path>, ticket cache-layer.
> Invoke /wayfinder with the map at <path>, ticket rate-limits.
> ```

**No tickets remain.** Once the route is clear, including after an initial conversation with no unknowns, recommend implementing directly or using `/to-prd` for a multi-session implementation.
