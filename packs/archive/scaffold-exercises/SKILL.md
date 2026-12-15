---
name: scaffold-exercises
description: "Scaffold or renumber lintable course sections, exercise stubs, problems, solutions and explainers."
---

Extract sections, exercises and variants from the plan. Use lowercase dash-case names with numeric prefixes in `exercises/XX-section-name/XX.YY-exercise-name/`.

- Include at least one of `problem/` (student TODOs), `explainer/` (concepts without TODOs, default for stubs) or `explainer.1/`. Add `solution/` for a reference implementation when requested.
- Every variant needs a nonempty `readme.md` with a title and, for stubs, a short description. Readme-only stubs are valid. Code variants also need `main.ts` with more than one line.
- No broken links, `pnpm run exercise` in readmes, `.gitkeep` or `speaker-notes.md`.

For example, create a default explainer and a three-variant exercise, then add each readme.

```bash
mkdir -p exercises/05-memory-skill-building/05.01-introduction-to-memory/explainer
mkdir -p exercises/05-memory-skill-building/05.02-short-term-memory/{explainer,problem,solution}
```

When moving, update numeric prefixes with `git mv` to preserve history.

```bash
git mv exercises/01-retrieval/01.03-embeddings exercises/01-retrieval/01.04-embeddings
```

Run `pnpm ai-hero-cli internal lint` after creation or moves, fix errors and rerun until clean. Commit only on explicit request.
