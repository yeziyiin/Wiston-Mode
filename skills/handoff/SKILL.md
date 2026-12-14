---
name: handoff
description: "跨会话或跨 Agent 交接任务、验证和下一步。Session handoff."
---

Tailor the handoff to the user's next goal. Reply inline for read-only work, no workspace, or no explicit or implied file request. When writing a file, prefer the specified destination, then the project convention (including `.agents/skills/client-handoff/SKILL.md` if present), then a unique file in this project's `.scratch/handoff/`.

Summarize status, changes per repo (separate pre-existing edits), checks, blockers and remaining work. Include suggested skills. Link existing PRDs, plans, ADRs, issues, commits and diffs instead of copying them. Redact secrets and personal data. Recheck the live workspace on resumption.
