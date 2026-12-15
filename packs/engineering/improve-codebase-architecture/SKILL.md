---
name: improve-codebase-architecture
description: Find deepening opportunities, visualize them in HTML and interview on the chosen refactor.
disable-model-invocation: true
---

# Architecture review

## Explore

Read `CONTEXT.md` and relevant `docs/adr/` records first. Use `/codebase-design` terminology throughout (module, interface, depth, seam, adapter, leverage, locality). The interface is the test surface. One adapter suggests a hypothetical seam, two demonstrate a real one. Name concepts from the glossary, e.g. “Order intake module”. Avoid substituting component, service, API or boundary for the design terms.

Use the Agent tool (`subagent_type=Explore`) where available to find friction in navigation and testing. Look for scattered concepts, interfaces almost as complex as the implementation, isolated pure functions whose callers hide bugs, leaking seams and untested or hard-to-test paths. Apply the deletion test. Favor changes that concentrate complexity. Check whether removing a shallow module eliminates complexity or just moves it across callers.

## Report

Use [HTML-REPORT.md](HTML-REPORT.md) to write one HTML file outside the repo at `<tmpdir>/architecture-review-<timestamp>.html`. Resolve `$TMPDIR` or fall back to `/tmp` (`%TEMP%` on Windows). Use Tailwind via CDN for layout. Mix Mermaid via CDN for dependency graphs, call flows or sequences with custom CSS/SVG for mass diagrams, cross-sections or collapses.

Each card needs files/modules, the problem, a plain-English solution, locality/leverage and test benefits, a custom side-by-side before/after diagram and a `Strong`, `Worth exploring` or `Speculative` badge. Only revisit conflicting ADRs when real friction warrants it. Flag the conflict and why, e.g. “contradicts ADR-0007 — but worth reopening because…”. End with **Top recommendation** and the reason to start there.

Open the file (`xdg-open <path>` on Linux, `open <path>` on macOS, `start <path>` on Windows), give its absolute path and ask “Which of these would you like to explore?” Defer interface proposals until selection.

## Explore the selected candidate

Use `/grilling` to resolve constraints, dependencies, module shape, what sits behind the seam and which tests survive. For alternative interfaces use `/codebase-design`'s parallel design-it-twice pattern.

Run `/domain-modeling` as decisions settle. Add or clarify terms immediately, creating `CONTEXT.md` only when needed. For a non-obvious, durable rejection that future reviews might repeat, ask “Want me to record this as an ADR so future architecture reviews don't re-suggest it?” Skip temporary reasons like “not worth it right now”.
