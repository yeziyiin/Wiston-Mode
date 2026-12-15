# Wiston Mode

用 [wiston-mode](skills/wiston-mode/SKILL.md) 在多步骤开发、跨仓排查和长任务中选择工作流程。简单查询直接处理。项目已有的规则、测试命令和用户明确指定的技能优先。

**新机器建议先装 core。** 当项目自带开发技能时，沿用项目版本。需要额外能力时再选包或单个技能。

| 安装名 | 入口数 | 包含的能力 |
|---|---:|---|
| [core](skills/) | 9 | wiston-mode、how、why、architect、interrogate、reflect、automate-me、show-me-your-work、handoff |
| [engineering](packs/engineering/) | 19 | 需求访谈、PRD、任务拆分、实现、TDD、诊断、QA、评审和架构 |
| [integrations](packs/integrations/) | 3 | Teambition 轻量适配、Hindsight、Obsidian |
| [dingtalk](packs/dingtalk/) | 16 | 钉钉分产品技能、共享规则、脚本和参考文件 |
| [archive](packs/archive/) | 14 | 低频写作、教学、工程初始化、迁移和工作流设计，按需选用 |

共 61 个独立技能。归档是仓库中的可选集合，安装工具不会移动、卸载或禁用现有技能。Unity 客户端规则、项目脚本、个人配置与登录状态留在各自环境。

## 安装与恢复

使用 Python 3.10+ 标准库。Windows 创建联接需要 CPython。下例为 PowerShell。若已下载源码 ZIP，解压后进入包含 `wiston.py` 的目录，从第三行开始运行。

```powershell
git clone git@github.com:yeziyiin/Wiston-Mode.git
Set-Location -LiteralPath ./Wiston-Mode
python -B -X utf8 wiston.py list
python -B -X utf8 wiston.py verify
python -B -X utf8 wiston.py plan
python -B -X utf8 wiston.py install
python -B -X utf8 wiston.py check
```

`list` 列出所有技能名。`verify` 使用 [packs.lock.json](packs.lock.json) 核对每个技能的文件路径、内容和随包许可。所有操作先校验来源。请从可信仓库取得清单，哈希用于检查完整性。

`plan` 预览，`install` 写入，`check` 核对已安装内容。未指定选择时仅处理 core，默认目标为 `~/.agents/skills/`。下列示例可以单独使用。

```powershell
# 通用开发机，可在同一命令混用包和技能名
python -B -X utf8 wiston.py plan core engineering teambition
python -B -X utf8 wiston.py install core engineering teambition

# 按需安装，implement 同时带上 tdd 与 code-review
python -B -X utf8 wiston.py install implement
python -B -X utf8 wiston.py install teach

# 把整套钉钉技能写入独立目录，适合恢复前比较
$dest = Join-Path $HOME 'wiston-restore/skills'
python -B -X utf8 wiston.py install dingtalk --target "$dest"
python -B -X utf8 wiston.py check dingtalk --target "$dest"
```

- `core` 和 `dingtalk` 各自存在跨技能引用，选择组内任一名称会带上整组。其余按依赖补齐，如 `wayfinder` 还会带入 3 个工程技能。`plan` 可查看实际范围。
- `ADD` / `LINK` 表示待添加，`OK` 表示已一致。遇到 `KEEP` 表示同名内容有差异或链接指向不同位置，整批在写入前停止。检查目录只比较选中的技能。校验失败、冲突或 `check` 发现缺失时返回非零退出码。
- 保留本机修改时，先用 `--target` 安装到其他空目录再比较。该参数使用绝对路径，指向最终技能目录。安装器不会覆盖旧版。权限、磁盘或联接异常可能中断安装，已完成的目录会保留。修复后可重复运行同一命令。
- 克隆与安装目录相互独立，更新仓库不会改变已安装的技能。仓库和用户目录之间没有定时同步。

## 接入 Agent

Codex 和读取 `~/.agents/skills` 的宿主可直接使用。其他宿主可用 `--agent` 选择共享目录联接，只填写要接入的名称。支持 claude、codebuddy、copilot、workbuddy、cursor、gemini。Windows 使用 Junction，其他平台使用目录符号链接。与 `--target` 互斥。

```powershell
python -B -X utf8 wiston.py plan core --agent claude --agent copilot
python -B -X utf8 wiston.py install core --agent claude --agent copilot
python -B -X utf8 wiston.py check core --agent claude --agent copilot
```

若要保留某个 Agent 自己的同名技能，例如 WorkBuddy 的 handoff，可以从安装目录运行旧版 [share.py](skills/wiston-mode/scripts/share.py)。它仅共享核心包，以脚本所在位置确定链接来源。请使用 `$HOME/.agents/skills/wiston-mode/scripts/share.py`，直接运行仓库里的副本会让链接依赖克隆目录。新版安装器遇到同名内容差异会返回 KEEP。

刷新技能列表或新开会话。Codex 可以用 `$wiston-mode 定位这个回归，修复并跑相关测试`，也可以单独指定 `$how` 只读追踪调用链。若希望 Codex 在多步骤任务中优先考虑本入口，可在已有的 `~/.codex/AGENTS.md` 追加下面一行。

> 多步骤开发、跨仓排查或多工具协作按需使用用户级 `wiston-mode`。先遵循当前项目规范和用户指定的技能，简单任务直接处理。工作目录、检查命令和交接文件以本次项目为准。

若项目提供 `.agents/skills/client-mode/SKILL.md`，客户端工作按项目分流。安装器只检查指定目标目录，跨层级同名可能造成重复选择。已有项目适配时，请避免再全局安装同名版本。宿主对自动调用和手动调用的支持可能不同。

## 工具和授权

安装过程离线运行，不执行包内业务脚本、不登录、不调度任务。使用时按需提供 dws、Teambition CLI 或已连接工具、Hindsight 插件、Obsidian 笔记库等。选用的具体脚本可能需要独立依赖。账户权限以所连接的服务为准。安装技能不会授权提交、发送消息或发布。

从项目根执行只读预检或盘点，可用 `--root` 指定另一个工作区。字节数只反映文件大小，评估规则效果见[对照方法](skills/wiston-mode/references/evidence.md)。

```powershell
$s = "$HOME/.agents/skills/wiston-mode/scripts"
python -B -X utf8 "$s/preflight.py" --tools
python -B -X utf8 "$s/inventory.py" --json
```

## 开发与验证

在仓库根运行。测试在隔离目录模拟安装，覆盖重复安装、依赖、同名冲突、损坏文件、路径和联接。

```powershell
python -B -X utf8 -m unittest discover -s tests
python -B -X utf8 -m unittest discover -s skills/wiston-mode/scripts
```

维护者审查来源、许可和文件差异后才能更新清单。下列命令在仓库根重新计算每项 SHA-256。更新后检查 Git 差异并复跑上述验证。

```powershell
python -B -c "import json,wiston as w; w.LOCK.write_bytes((json.dumps(w.lock_data(*w.catalog()), indent=2) + '\n').encode())"
```

## 来源与许可

- 核心工作流沿用 [pstack 的 MIT 许可与来源说明](skills/wiston-mode/LICENSE)。
- 工程、归档与 Obsidian 技能改编自 [Matt Pocock Skills](https://github.com/mattpocock/skills)，见 [MIT](licenses/mattpocock-MIT.txt)。已压缩说明并从当前工作区读取任务与验证约定。
- 记忆技能按主题整理自 [Hindsight coding-agents](https://github.com/vectorize-io/hindsight/tree/main/hindsight-integrations/coding-agents)，见 [MIT](licenses/hindsight-MIT.txt)。Teambition 为独立编写的轻量适配，不附带 CLI 和第三方原版技能。
- 钉钉技能基于 [DWS v1.0.63](https://github.com/DingTalk-Real-AI/dingtalk-workspace-cli/tree/4cd5d05393a8748e89d9265eb9f7ec85745a0331/skills/multi)。保留 [Apache 2.0](licenses/dingtalk-Apache-2.0.txt)、[NOTICE](licenses/dingtalk-NOTICE.txt) 及 [AI Card 和 A2UI 署名](packs/dingtalk/dingtalk-aicard/NOTICE)。本地变更已在对应文件标明。
