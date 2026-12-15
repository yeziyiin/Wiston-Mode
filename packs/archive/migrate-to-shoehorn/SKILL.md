---
name: migrate-to-shoehorn
description: "Replace TypeScript test assertions with @total-typescript/shoehorn for partial or deliberately invalid fixtures."
---

Use in tests only. Establish affected files and whether callers need a few properties, full objects or intentionally invalid input. If needed install with `npm i @total-typescript/shoehorn`. Locate candidates with `grep -r " as [A-Z]" --include="*.test.ts" --include="*.spec.ts"` and inspect their usage.

- Replace `as Type` or large dummy objects with `fromPartial()` to check the relevant nested fields without stubbing headers, cookies or unrelated properties.
- Replace deliberate `as unknown as Type` with `fromAny()` to exercise errors while retaining autocomplete.
- Use `fromExact()` when a complete object is required.

```ts
import { fromPartial, fromAny } from "@total-typescript/shoehorn";

getUser(fromPartial({ body: { id: "123" } }));
getUser(fromAny({ body: { id: 123 } })); // Deliberately invalid ID
```

Import the helpers used in each test and run the type checker.
