# Wiston Mode

本仓库保存 9 个可跨项目使用的 Agent 技能、配套脚本和测试。主入口为 [wiston-mode](skills/wiston-mode/SKILL.md)。

在任意项目里可以直接说“使用 wiston-mode，定位这个回归，修复并跑相关测试”。仅需了解代码时可说“用 how 追到实际调用点，只读”。Codex 可用 `$wiston-mode` 点名，其他 Agent 按各自的技能选择方式调用。项目权限、测试命令和文件位置以当前工作区为准。

## 在新机器上安装

脚本使用 Python 3.10+ 标准库，Windows 上创建目录联接用 CPython，已用 CPython 3.12 验证。Git 用于检查仓库状态。

1. 已配置 GitHub SSH 时，在 PowerShell 中克隆仓库。也可以下载 ZIP 并解压，进入包含 README.md 和 `skills` 的目录。

```powershell
git clone git@github.com:yeziyiin/Wiston-Mode.git
Set-Location -LiteralPath ./Wiston-Mode
```

2. 将 `skills` 下面的 9 个目录放入用户的 `~/.agents/skills/`。以下脚本遇到同名目录先停止。已有同名技能时先比较内容并备份，按需合并。避免多套同名入口。

```powershell
$dest = Join-Path $HOME '.agents/skills'
$items = Get-ChildItem -LiteralPath './skills' -Directory
$conflicts = $items | Where-Object { Test-Path -LiteralPath (Join-Path $dest $_.Name) }
if ($conflicts) { throw "请先核对同名技能 $($conflicts.Name -join ', ')" }
New-Item -ItemType Directory -Force -Path $dest | Out-Null
foreach ($item in $items) { Copy-Item -LiteralPath $item.FullName -Destination $dest -Recurse }
```

3. Codex 与默认读取 `~/.agents/skills` 的 Agent 可直接使用。希望 Codex 自动分流时，可在现有 `~/.codex/AGENTS.md` 中追加一行，保留原有规则。

> 多步骤开发、跨仓排查或多工具协作按需使用用户级 `wiston-mode`。先遵循当前项目规范和用户指定的技能，简单任务直接处理。工作目录、检查命令和交接文件以本次项目为准。

4. 其他 Agent 只选择已安装并希望接入的名称。带 `--install` 的命令创建缺少的目录联接，下一行只检查。Windows 用 Junction，其他系统用符号链接。保留该 Agent 自己的同名技能，出现冲突时检查提示。可选名称还有 `cursor` 和 `gemini`。

```powershell
$s = "$HOME/.agents/skills/wiston-mode/scripts"
python -B -X utf8 "$s/share.py" --install claude codebuddy copilot workbuddy
python -B -X utf8 "$s/share.py" claude codebuddy copilot workbuddy
python -B -X utf8 -m unittest discover -s $s
```

5. 新开会话或刷新技能列表。若工具没有技能发现机制，可明确让它读取当前用户的 `~/.agents/skills/wiston-mode/SKILL.md`。目录可读与实际对话加载是两项检查。联接会同步共享目录的修改，移动共享目录会使联接失效。

## 在项目中使用

- `wiston-mode` 选择 Quick、Standard、Deep 或 Autonomous。简单任务直接处理。发现项目特有的 `.agents/skills/client-mode/SKILL.md` 时，按需进入该项目的客户端流程。
- `how` 跟踪执行路径，`why` 追溯决策，`architect` 设计接口，`interrogate` 复核高风险改动。
- `handoff` 交接，`show-me-your-work` 按需留痕，`reflect` 复盘实际问题，`automate-me` 提炼个人习惯。
- 从项目根运行以下只读命令。需要指定其他项目时加 `--root` 和该项目路径。盘点结果记录候选文件和字节数，规则是否有效需要对照任务验证。

```powershell
$s = "$HOME/.agents/skills/wiston-mode/scripts"
python -B -X utf8 "$s/preflight.py" --tools
python -B -X utf8 "$s/inventory.py" --json
```

仓库包含通用技能、参考资料、测试及 [pstack 的 MIT 许可](skills/wiston-mode/LICENSE)。项目适配、账号配置、外部工具及其他可选技能由使用环境提供。
