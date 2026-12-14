---
name: wiston-mode
description: "多步骤开发、跨仓排查、长任务和多工具协作的跨项目入口。"
---

遵循用户指定技能和当前项目规则。简单查询直接答，分析请求保持只读。若本项目有 `.agents/skills/client-mode/SKILL.md`，客户端任务按它分流。只读相关步骤，路径以各技能目录为基准。

- **Quick** 单点查询或小改，定位后做最小验证。
- **Standard** 功能或缺陷，对照同类实现，复现或确认预期，修改并回归。
- **Deep** 公共接口、跨仓或复杂回归，按[复杂任务](references/complex.md)比较方案、分段验证。
- **Autonomous** 用户要求连续推进清单，按[长任务](references/complex.md)处理依赖、留证，到约定条件停止。

按目的选入口，缺少可选技能时沿用对应方法与项目工具。

- 运行路径用 [how](../how/SKILL.md)，历史原因用 [why](../why/SKILL.md)。
- 访谈、拆分、实现、调试、测试、QA 和审查见[开发步骤](references/engineering.md)。公共接口设计用 [architect](../architect/SKILL.md)，高风险复核用 [interrogate](../interrogate/SKILL.md)。
- 任务链接、钉钉、Teambition、文档、笔记、记忆见[来源](references/sources.md)。交付物用相应专项技能。
- [交接](../handoff/SKILL.md)、[决策记录](../show-me-your-work/SKILL.md)、[复盘](../reflect/SKILL.md)、[个人工作流](../automate-me/SKILL.md)按需调用。精简规则或转为自动检查先做[对照](references/evidence.md)。

仅需核实仓库归属或工具时，才从工作区直接运行[预检](scripts/preflight.py)（Python 3.10+，跨项目分别传 `--root`）。简单只读查询跳过。保留无关改动。子任务和自动化沿用原授权，提交、发布、外部写入和破坏性操作须明确授权。交付结果、文件、验证依据及未验证项。
