---
name: codebase-design
description: "Design deep modules with testable interfaces. Shared vocabulary for depth, seams, adapters and AI-navigable code."
---

# Codebase Design

Use this vocabulary consistently for design and restructuring.

- **Module** — any scale from function to cross-tier slice, with one **Interface** and an **Implementation**. Call it a module, avoiding unit, component or service.
- **Interface** — everything callers and tests must know, including signature, invariants, order, failures, configuration and performance. API, public methods and TypeScript `interface` capture only part of this.
- **Implementation** — code behind the interface. It may contain small swappable parts and internal seams used by private tests.
- **Seam** (Michael Feathers) — the location of the interface where behaviour can vary without editing that location. Choose placement separately from what goes behind it. Reserve boundary for domain contexts.
- **Adapter** — concrete role satisfying the interface at a seam, independent of implementation size. A Postgres repository and an in-memory fake can fill the same role. One adapter suggests hypothetical variation, two demonstrate a real seam. Introduce seams for actual variation.
- **Depth** — behaviour a caller can exercise per unit of interface learned. A deep module hides substantial behaviour behind a small interface. A shallow one exposes nearly its implementation's complexity. Counting implementation lines rewards padding.
- **Leverage** — depth pays back across callers and tests. **Locality** — maintainers can concentrate changes, understanding, bug fixes and verification in one place.

## Design checks

- Delete the module mentally. If complexity disappears it was passing through. If complexity spreads across callers, the module earns its place.
- Let tests cross the same external seam as callers. Needing to test past it suggests reshaping the module.
- Reduce methods and simplify parameters. Accept dependencies (`processOrder(order, gateway)`) instead of constructing a concrete gateway internally. Return results like `calculateDiscount(cart)` where possible so tests need no mutation.

For a cluster of dependencies use [DEEPENING.md](DEEPENING.md) for seam placement and replacing tests. For alternative interfaces use [DESIGN-IT-TWICE.md](DESIGN-IT-TWICE.md) to compare parallel designs by depth, locality and seam placement.
