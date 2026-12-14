---
name: show-me-your-work
description: "为长任务记录关键决策、依据和验证结果。"
---

# 记录可审阅的决定

先看项目是否已有约定格式。有则复用。没有且用户要求留痕时，从项目根用 Python 运行[决策日志工具](../wiston-mode/scripts/decision_log.py)。示例中的目录和证据按实际工作替换。

```powershell
python -B "$HOME/.agents/skills/wiston-mode/scripts/decision_log.py" --root . --task import-data --phase 验证 --decision 保持旧格式 --why 兼容现有调用方 --evidence "tests/test_import.py:17" --result 通过
```

主执行者串行追加到当前项目的 `.scratch/<task>/decisions.tsv`。只记关键结论与可公开的证据，不记录内部思考、原始对话或凭据。只读任务直接在答复中列出，不写文件。
