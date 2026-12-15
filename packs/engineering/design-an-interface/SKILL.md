---
name: design-an-interface
description: "Design it twice. Compare radically different API shapes for one module via parallel sub-agents."
---

Apply “Design It Twice” from *A Philosophy of Software Design*. Design only.

1. Establish the problem, callers (including tests), operations, performance and compatibility constraints, existing patterns and what should stay hidden. Ask what the module must do and who uses it if unclear.
2. Launch at least three parallel Task sub-agents with the same module brief and requirements. Give each a distinct constraint such as 1–3 methods, maximal flexibility, optimizing the common case, or borrowing a named paradigm. Require genuinely different designs. Each returns a typed signature, realistic caller example, hidden complexity and trade-offs.
3. Present each design in turn with signature, example and hidden behaviour. Then compare in prose, highlighting the sharpest differences in method/parameter simplicity, generality vs specialization, efficient internals, depth (behaviour behind a small interface), ease of correct use and risk of misuse. Exclude implementation effort.
4. Ask which design fits the primary use case and what to borrow from others. Synthesize the preferred interface without implementing it.
