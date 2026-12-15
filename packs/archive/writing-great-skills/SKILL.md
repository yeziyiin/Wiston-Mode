---
name: writing-great-skills
description: Write and edit skills for predictable behaviour.
disable-model-invocation: true
---

Aim for **predictability** in the process while allowing outputs to vary. For definitions and failure modes, consult the relevant heading in [`GLOSSARY.md`](GLOSSARY.md).

## Invocation

Check how the target host handles discovery. Where it supports `disable-model-invocation`:

- **Model-invoked** skills omit the flag. Agents and other skills can reach them, and users can still type their names. Pay the recurring **context load** of a trigger-rich description only when automatic or cross-skill discovery is needed.
- **User-invoked** skills set `disable-model-invocation: true` and keep a one-line human summary. On hosts that hide them, only the user can invoke them. The **cognitive load** of remembering them grows with their number. A user-invoked **router skill** can list them and explain when to use each.

## Writing the description

Front-load the **leading word** the user, docs and code share. Say what the skill does and include one trigger per distinct **branch**, including any necessary “when another skill needs…” clause. Cut identity already clear from the body. “Build features using TDD” and “asks for test-first development” usually describe one branch.

## Information hierarchy

Use any mix of these tiers, including a flat set of peer rules for a review.

1. **In-skill steps** give ordered actions. End each with a checkable **completion criterion**. “Every modified model accounted for” makes the scope of the **legwork** clearer than “produce a change list”. Apply the same rigour to reference-only skills by checking every applicable rule.
2. **In-skill reference** keeps essential facts and rules available to every branch. Use **co-location** to group each definition, rule and caveat.
3. **External reference** supports **progressive disclosure**. Move branch-specific detail into a descriptively named sibling file or shared external source. A **context pointer** should say when to read it. If an agent misses essential material, sharpen the pointer first, then bring the material inline if necessary.

## When to split

Choose **granularity** by the problem a split would solve.

- **Invocation.** Give a distinct leading word its own model-invoked skill when independent or cross-skill reach justifies its description cost.
- **Sequence.** For **premature completion**, sharpen the current completion criterion first. If it remains irreducibly fuzzy and the agent demonstrably rushes toward **post-completion steps**, hide those steps across a real context boundary such as a fresh session or subagent.

## Leading words

Use familiar concepts such as _lesson_, _fog of war_ or _tracer bullets_ to anchor both invocation and behaviour. Repeat a useful term where it steers a decision. Replace repeated definitions with the term.

- “Fast, deterministic, low-overhead” can become a _tight_ loop.
- “A loop you believe in” can become a loop that goes _red_ on the bug, an observable test.

## Pruning and failure modes

- **Duplication** overweights a rule and multiplies maintenance. Give each meaning a **single source of truth**.
- **Sediment** accumulates when stale instructions survive. Check each line for **relevance**.
- **No-op** instructions leave default behaviour unchanged. Test each sentence in isolation and remove it entirely if it adds nothing. If “be thorough” has no effect, test whether a stronger leading word like “relentless” changes the result.
- **Sprawl** can persist even after pruning. Move live, unique detail down the hierarchy or split by branch or sequence.
