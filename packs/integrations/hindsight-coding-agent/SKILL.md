---
name: hindsight-coding-agent
description: Hindsight 项目记忆与 🧠 提示。检索、记住、纠错、Pages、按仓配置 bank、Git 深度与排障。
---

# Hindsight 项目记忆

先确认当前仓库、bank 与插件状态。工具缺失或停用时说明限制。仅在授权范围内写入或改配置，排除凭据。检索结论须核实。重置会不可逆地删除整个 bank，说明关联仓库和影响，由所有者在控制台处理。

- 查历史先用 `hindsight_search_pages(query)`，再按需 `hindsight_list_pages`、`hindsight_read_page(page_id)`。追问理由或精确决策值用 `hindsight_reflect(query)`。仅在确有贡献的段落前标 `🧠 From Hindsight memory (<page>): …`。
- 默认启用会话留存时，结束自动回写，opencode 逐轮写入，无需重复保存。外部资料或持久结论用 `hindsight_ingest_document(title, content)`。确认旧记忆有误时用同一工具，以 `Correction: <topic>` 为标题，逐字引用关键值，记录原说法、当前事实及文件或提交证据。只读时报告差异。
- 计划认可后、编码前用 `hindsight_capture_initiative(title, summary)`。目标、范围或理由实质变化时用 `relates_to_page_id` 指向原页更新当前意图。

## 按需查询

- [自动行为、记忆工具与纠错](references/usage.md) · [安装、更新、卸载与 daemon](references/setup.md)
- [配置优先级、生效时间、optInOnly 与停用](references/config.md) · [路径、worktree、跨仓共用与 bank 改名](references/banks.md)
- [自动注入、检索限额与超时](references/retrieval.md) · [Git 深度、代码调查、会话留存与限流](references/ingestion.md)
- [内置与自定义 Pages](references/pages.md) · [刷新周期、成本与 cron](references/schedule.md)
- [bank 默认值、提取策略](references/bank-config.md) · [来源标签、元数据与 observationScopes](references/provenance.md)
- [记忆缺失、日志、同步进度、重置](references/diagnostics.md)。用 `hindsight_diagnose` 比较配置与运行状态，`hindsight_sync_status` 核对同步。
