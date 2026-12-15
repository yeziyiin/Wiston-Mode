---
name: setup-pre-commit
description: "Configure Husky pre-commit hooks with lint-staged, Prettier, type checks and tests."
---

Detect npm (package-lock.json), pnpm (pnpm-lock.yaml), yarn (yarn.lock) or bun (bun.lockb). Default to npm if unclear. Add husky, lint-staged and prettier as devDependencies, then run `npx husky init`.

Use this order in `.husky/pre-commit` (Husky v9+ needs no shebang). Adapt npm to the chosen package manager. Omit absent scripts and report them.

```bash
npx lint-staged
npm run typecheck
npm run test
```

Configure `.lintstagedrc` to format supported staged files.

```json
{"*": "prettier --ignore-unknown --write"}
```

Only if no Prettier config exists, create `.prettierrc`.

```json
{
  "useTabs": false, "tabWidth": 2, "printWidth": 80, "singleQuote": false,
  "trailingComma": "es5", "semi": true, "arrowParens": "always"
}
```

Verify the hook is executable, both configs exist and package.json has `"prepare": "husky"`. Run `npx lint-staged`. Only when explicitly authorized, stage the setup changes and smoke-test by committing with `Add pre-commit hooks (husky + lint-staged + prettier)`.
