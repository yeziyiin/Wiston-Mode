---
name: prototype
description: Build a throwaway prototype to check logic, state models or UI alternatives.
---

# Prototype

Resolve one design question from the prompt and code, asking if ambiguous.

- **Logic or state** → [LOGIC.md](LOGIC.md). Drive difficult cases through a tiny interactive terminal app.
- **UI** → [UI.md](UI.md). Show radically different variants on one route with a URL search parameter and floating bottom bar.

If the user is unavailable and the question remains unclear, infer from nearby code (backend → logic, page/component → UI). State this assumption atop the prototype.

1. Clearly mark throwaway code beside the target module or page. Follow existing route conventions.
2. Provide one run command using existing tools, e.g. `pnpm <name>`, `python <path>` or `bun <path>`.
3. Keep state in memory. Only for an explicit database question use a scratch DB or local file clearly named “PROTOTYPE — wipe me”.
4. Skip polish, tests, abstractions and error handling beyond what's needed to run.
5. Print or render full relevant state after every action or variant switch.
6. Capture the question and verdict with the user in a durable place (issue, ADR, authorized commit message or adjacent `NOTES.md`). If unavailable, leave a verdict placeholder to fill before removal. When answered, delete the prototype or absorb only the validated decision into real code.
