---
name: dingtalk-aicard
description: 钉钉 AI Card（A2UI）按需求或图片离线生成、编辑和校验 JSON，查组件与函数契约。仅按要求向本人发送预览。
metadata:
  cli_version: ">=0.2.14"
  category: product
  requires:
    bins:
      - dws
  cliHelp: "dws aicard --help"
  aicardVersion: "V0.8"
  protocolVersion: "1.0"
  catalogId: https://dingtalk.com/card/a2ui/catalogs/public/catalog.json
---

# Create and validate DingTalk AI Cards V0.8

> Wiston Mode condensed the dws v1.0.63 entry point and moved delivery details into a separate guide.

DingTalk **V0.8** follows A2UI **1.0**. Set message `version` to `"v1.0"` and API `protocolVersion` to `"1.0"`. Author and check the JSON offline. A file needs no recipient. Rendering needs a delivery tool and client.

## Content and interactions

Ask only about missing facts, required interactions, or delivery. Choose layout, grouping, and stable `surfaceId`. Preserve requested information, components, buttons, tags and behavior, including visual details from images. Use provided or verified data and business URLs. Label prototype data.

Do not invent actions or destinations. Standalone `Button.action` is required. Static `ButtonGroup` items may omit `action` where allowed. Report disconnected interactions and avoid unnecessary buttons.

## Surface and delivery scenarios

Follow the requested operation. For integrations check whether the host creates the Surface.

| Scenario | Required messages |
|---|---|
| New card or complete snapshot loaded from an empty state | Send `createSurface`, root `updateDataModel`, then `updateComponents`; set `catalogId` explicitly |
| Host has created an empty Surface | Initialize with `updateDataModel` and `updateComponents`; do not create it again |
| Existing-card update | Reuse the original `surfaceId` and identify the card as required by the host API; send only changes, without replaying `createSurface` or unrelated form defaults |

DingTalk requires data initialization even for a new static card. Replace `{}` with actual initial values as needed.

```json
{"version":"v1.0","createSurface":{"surfaceId":"same-as-following-messages","catalogId":"https://dingtalk.com/card/a2ui/catalogs/public/catalog.json"}}
```

```json
{"version":"v1.0","updateDataModel":{"surfaceId":"same-as-create-message","path":"/","value":{}}}
```

These examples show DingTalk creation. Other A2UI hosts may differ. Keep valid inline `createSurface.dataModel/components` initialization accepted by preflight. Incremental updates need the actual delta. Use the host’s `surfaceId` when it creates the Surface. Removing `createSurface` alone is insufficient.

## Query and validation environment

Use native DWS. First use or unknown command → `dws aicard --help` to check for `explain`, `lint`, `preview`. Lookup and lint need no Profile. Check batch/compact support with `dws aicard explain --help`. Fall back to individual names. Use `dws aicard explain`, never `dws aicard lint --explain`.

Inspect exit code, `ok` and `outcome`. Results are in `data`, failures in `error`, diagnostics in `error.details`. Missing commands require a DWS build with aicard. On embedded protocol failure preserve the error and check installation. Indexes can support a draft without DWS. Report that DWS validation did not run. Standalone scripts and manual checks cannot certify it.

## Read on demand

Choose components for the content. Prefer host background unless local treatment is needed. Short cards need no automatic title, metric or action. Consult [design guidance](references/design.md) only for relevant layout, color, density or progress state.

For [image reconstruction](references/design.md#image-reconstruction), inventory visible copy, controls, states and media. Keep interface text and controls structured, preserve complex art or photos as image regions, and use a real asset or reliable crop for a brand mark. Compare text, numbers, order and controls before delivery. Never infer business behavior from appearance.

Query known component, function, common type or Token names directly. For unknown names, open only the relevant [component](references/index/components.md), [function](references/index/functions.md) or [Token index](references/index/tokens.md).

```bash
dws aicard explain Tabs --format json
dws aicard explain Text Row Column --compact --format json
```

For batch output, resolve `$contractRef` in `definitions`. These are lookup metadata. Use a normal query for expanded fields, examples and event slots. Query missing function arguments by name. Follow `source` to the protocol file and JSON Pointer for omitted detail without loading the whole catalog.

Use at most one primary pattern and only needed sections of others. Editable inputs also require [form](references/patterns/form.md) for labels, binding and submission. Simple cards may use components directly.

| Current task | Reference |
|---|---|
| Short result, alert, or status reminder | [notification](references/patterns/notification.md) |
| Object facts and actions: approval, schedule, task, or order | [detail](references/patterns/detail.md) |
| Illustrated content, recommendations, media, or attachments | [content](references/patterns/content.md) |
| Metrics, records, charts, or analytical conclusions | [report](references/patterns/report.md) |
| Inputs, settings, ratings, or feedback submission | [form](references/patterns/form.md) |
| Agent generation, execution, and result updates | [progress](references/patterns/progress.md) |

Patterns are optional blocks. `+` combines items, `>` nests them, `/` gives alternatives. Write real JSON using confirmed fields. Read one matching [example](references/protocol/examples/README.md) for form, host action, agent progress or report and adapt the new-card messages to the host scenario.

## Construction constraints

- Use `references/protocol/` as the contract for A2UI messages, common types, and DingTalk components, expressions, operators, host actions, and visual Tokens. An identically named official component or function is not necessarily identical to this package's definition.
- Write an ordered JSON message array. A complete component tree has root `id` `root`; keep `surfaceId` stable within one card. Include `createSurface` according to the delivery scenario.
- Match a binding's initial-value type to its literal counterpart. For example, `DynamicNumber` uses a JSON number and `ChoicePicker.value` uses an array of strings. A dynamic list's `path` points to an array; templates may use relative paths and `@index`.
- Follow each function contract for placement, arguments, return type, and host `catalogId`. Select colors, font sizes, and icons from their Token definitions.
- Replace `REPLACE_*` markers in prototypes or existing files before delivery. Do not describe unconnected events, inaccessible resources, or unverified client behavior as implemented.

## Validate before delivery

Validate this file:

```bash
dws aicard lint --file card.a2ui.json --format json
```

Add `--preflight new-card` for a new card, or `--preflight resources` to check inline resources in a delta or host-created content. Confirm option support with `dws aicard lint --help`; an older binary cannot claim to have run preflight.

Read `data.valid` on success, plus `data.preflight.valid` and diagnostics when preflight is enabled. Warnings do not block. Structural or preflight errors cause a nonzero exit with details in `error.details`; `valid` still refers only to Schema checks. An environment or read failure is not a pass.

To produce `data.a2uiMessages` with `--emit`, read [delivery](references/delivery.md). It cannot be combined with `--fragment`. Check the embedded protocol separately with `dws aicard lint --self-check --format json`.

Schema lint checks JSON, message and component structure, functions and DingTalk extensions including fields, types and enums. `--fragment` accepts a component, component array or one message. Never use it to skip initialization. Generic lint accepts host-created content and cannot prove deliverability.

For `new-card`, preflight merges final snapshots per Surface and checks root, duplicate IDs within a message, reachable static child and template targets, and static cycles. Reused IDs across updates are valid. Keep useful unreachable components despite warnings. `resources` checks encoding without requiring a complete card. Template expansion, binding values, intermediate frames, image decoding and client support require runtime checks.

Use verified or user-provided media URLs. Programmatically encode source bytes into standard inline resource fields, exclude tool logs and run resource preflight. Leave unknown schemes and client SVG support unverified.

Bind changing values with first-frame defaults. Literal static copy is valid. `sendDataModel` includes model data with A2A messages, not a prerequisite for binding. If delivery fails, check initialization, current API and receipt.

Fix structural and selected preflight errors at the diagnostic `pointer`, rerun and recheck the field contract if needed. Keep user data and requested interactions intact. Design advice is optional. Verify initial values, resources and interactions separately.

## Delivery and rendering boundaries

Report file path, purpose (new, host initialization or delta), validation results and unresolved issues. `valid: true` covers syntax and protocol structure. `metrics` is reserved and empty. Local checks, request acceptance and readback cannot establish actual rendering, callbacks, host actions, function results, layout or resource availability. `renderingVerified: false` means no evidence of client rendering.

For client confirmation use available preview and delivery tools. Before sending, previewing, updating or interpreting receipts, read [delivery](references/delivery.md). `dws aicard preview` sends a real card to the current user only on request. Use `--dry-run` for local checks. Verify uncertain results before retrying.
