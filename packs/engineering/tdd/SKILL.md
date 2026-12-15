---
name: tdd
description: Test-first features, bug fixes and integration tests (red-green-refactor).
---

# Test-driven development

Read `CONTEXT.md` if present and respect relevant ADRs. Name tests and interfaces in the project's language.

Before writing tests, list the **seams** (public interfaces exposing observable behavior) and confirm them with the user. Ask “What's the public interface, and which seams should we test?” Prioritize critical paths and complex logic. Test only agreed seams.

Work in vertical slices (tracer bullets).

1. For **red**, write one test of one capability at one seam. Run it and see it fail.
2. For **green**, implement only enough to pass it and verify. Let this result inform the next test. Avoid batches of speculative tests or features.
3. Repeat. Defer refactoring to the review stage (`/code-review`).

Each [test](tests.md) should read like a behavioral spec and survive internal refactoring. Use the public interface for both action and verification. Avoid private methods, internal [mocks](mocking.md), call-order checks and database side channels. Derive expected values independently from the spec, a worked example or a known literal. Repeating the implementation's formula or comparing a constant to itself cannot catch the error.
