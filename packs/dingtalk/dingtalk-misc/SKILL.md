---
name: dingtalk-misc
description: 钉钉 OA 审批、合同、考勤打卡排班、直播、DING、开放平台应用与机器人 Stream、MCP 开发调用、OpenAPI/Swagger 转 MCP、API 文档与 dws api、Agoal 目标/OKR、日志日报周月报及迟交跟催、电子表格单元格、白板、招聘 JD、技能市场、Hrbrain 人才档案绩效、原生 Markdown/HTML、PAT 与跨组织 profile。审批监听走 event。
metadata:
  cli_version: ">=1.0.61"
  category: product
  requires:
    bins:
      - dws
---

# 长尾产品集合 Skill（dingtalk-misc）

> Wiston Mode 根据 dws v1.0.63 精简了本入口。

## 执行前路由

按产品索引选择唯一入口。单一明确的 Attendance、Report、Sheet、Dev、DevDoc 直接读对应说明。其它产品先读 [dingtalk-shared](../dingtalk-shared/SKILL.md)，再读该产品说明。跨产品或说明明确要求时补读 shared。遇认证、profile、确认、错误才增读一份对应规则。

同一请求同时出现日报、周报或简报名称与审批人、抄送人、审批路径、审批单等审批意图时，审批意图优先，统一路由 OA 并读取 `oa.md`；本次任务不得执行 `dws report`。OA 中没有同名模板也不能降级提交 Report，只能交付 OA 搜索结果或请求消歧。只有用户明确要求提交钉钉日志，且没有审批流语义时，才路由 Report。

## 产品索引表

| 触发意图 | 命令前缀 | 详细参考 |
|---|---|---|
| OA 审批，待办、已发起、同意、拒绝、转交、撤销、发起、附件及模板创建更新 | `dws oa` | 先读核心 [oa.md](references/oa.md)；发起审批再读 [oa-create.md](references/oa-create.md)；附件操作再读 [oa-attachments.md](references/oa-attachments.md)；创建/更新模板再读 [oa-template-write.md](references/oa-template-write.md) |
| 法务智能合同，台账、批量导入、按听记起草、归档、合同项目、相对方和账款 | `dws contract` | [contract.md](references/contract.md) |
| 考勤，打卡、班次、考勤组、排班、报表、规则、假期余额 | `dws attendance` | 日常查询/规则/设置：[attendance.md](references/attendance.md)；排班导入或排班表导出：[attendance-schedule.md](references/attendance-schedule.md)；考勤 Excel/报表导出：[attendance-report.md](references/attendance-report.md)；假期/余额：[attendance-vacation.md](references/attendance-vacation.md) |
| 直播列表、我的直播与直播记录 | `dws live` | [live.md](references/live.md) |
| DING 必达或紧急通知，个人、应用内、短信、电话 | `dws ding` | [ding.md](references/ding.md) |
| 开放平台企业应用管理、状态、删除条件、权限、成员角色、版本、agentId/clientId、机器人模式或在线状态、连接器 Stream、MCP 服务工具开发/发布/调用、协作者与鉴权、OpenAPI/Swagger/Postman/curl/HTTP 接口转 MCP 给 Agent 使用 | `dws dev` / `dws dev mcp` / `dws mcp published` | 按下方「Dev 直达规则」读取一个 `references/dev/*.md`；意图不明时才读 [dev-index.md](references/dev/dev-index.md) |
| DEAP 数字员工、人设、群感知或 DSH 接入 | `dws dingtalk-tag` | 切换 [`dingtalk-tag`](../dingtalk-tag/SKILL.md) |
| Agoal 目标管理、战略解码、经营合约字段、计分卡、OKR、规则周期、个人目标、模板、周月报提交统计、迟交、未交与跟催 | `dws agoal` | [agoal.md](references/agoal.md) |
| 日志日报、周报、月报，按模板填报及收发件查询 | `dws report`（别名 `dws log`） | [report.md](references/report.md) |
| 电子表格、工作表、单元格、批注、公式、超链接、浮动图片及导出 | `dws sheet` | [sheet.md](references/sheet.md) |
| 开放平台文档、API 接口文档与报错搜索 | `dws devdoc` | [devdoc.md](references/devdoc.md) |
| 未封装 OpenAPI、llms.txt 分层发现、Raw API，仅支持企业内部应用 App Token 服务端 API 的生成及确认调用 | `dws api` | [openapi-explorer.md](references/openapi-explorer.md) |
| 独立和内嵌白板、画布、OpenNodes 节点、SVG 预渲染、创建、读写与 diff。无 `partId` 默认独立白板 | `dws whiteboard` | [whiteboard.md](references/whiteboard.md) |
| 招聘 JD，在招职位查询、详情与创建 | `dws recruit` | [recruit.md](references/recruit.md) |
| DWS 技能市场搜索、下载、安装、内置 mono/multi skill 部署 | `dws skill` | [skill.md](references/skill.md) |
| 组织大脑 Hrbrain，人才搜索、人才池、储备干部、员工档案、职业历程、绩效与标签 | `dws hrbrain` | [hrbrain.md](references/hrbrain.md) |
| 原生 Markdown `.md` 创建、读写、版本比较、本地草稿 diff、覆盖、局部替换与评论列表 | `dws markdown` | [markdown.md](references/markdown.md) |
| 钉盘或文档空间原生 HTML `.html`/`.htm` 新建、上传、读取、覆盖与局部替换 | `dws html` | [html.md](references/html.md) |
| PAT 行为 scope 授权，一次性、会话、永久与授权浏览器策略 | `dws pat` | [pat.md](references/pat.md) |
| 组织登录列表、切换组织、多组织 profile 管理与跨组织取数 | `dws profile` / `dws auth` / `--profile` | [profile.md](references/profile.md) |
| 宜搭、AI 应用脚本与财务辅助脚本，仅仓库辅助，无稳定命令 | （非默认路由） | [unsupported-scripts.md](references/unsupported-scripts.md) |

## 说明

- 命中数字员工时立即切换独立 [`dingtalk-tag`](../dingtalk-tag/SKILL.md)；本 skill 不保留重复参考文档。
- 命中产品后必须读取其 `references/<product>.md`，不要只凭索引推测命令。Report 只读 [report.md](references/report.md)；Sheet 常见闭环只读 [sheet.md](references/sheet.md)，复杂任务按进入阶段顺序加载子 reference，每阶段最多一份、常规任务最多三份，禁止批量预读或重复读取。
- **Agoal / Report 边界**：填写、提交或查询普通日报/周报/月报正文走 Report；规则级提交统计、按时/迟交/未提交人数、人员清单和跟催走 Agoal。出现“月报”不能单独判给 Report，必须结合“规则/统计/迟交/未提交/跟催”等业务词判断。
- **考勤例外**：按索引表直接读取一份最匹配的 `attendance*.md`；不要先读 `attendance.md` 再读排班、报表或假期专项 Reference。只有一个任务确实跨两个独立考勤域时，才加载第二份。
- 考勤性能优化只允许减少重复的 shared/Reference/Help/Schema 加载和重复远程查询；禁止为节省 token 省略用户要求的记录、业务字段、分页、失败项、warning 或写后验证。需要“全部/完整”结论时必须保留并检查 endpoint exhaustion/总数等完整性证据。
- 考勤命令路径、flag、约束和返回声明以当前 live Cobra/Contract/精确 leaf Schema 为权威；attendance Reference 只维护业务路由、能力边界和工作流。已知命令直接执行，确有不确定性时最多读取一次精确 compact leaf，避免复制命令全集造成信息漂移。
- 产品自己的局部意图消歧文档命名为 `references/<product>-intent-guide.md`，不是共享的 `references/intent-guide.md`。
- 各产品之间跨产品协作若指向本包内的其它产品，已在对应 `references/<product>.md` 里写成"见本包 references/X.md"，无需切换 skill；若指向 top10 独立产品（如 `chat`/`aisearch`/`doc`），仍按 `dingtalk-<product>` 切换 skill。
- `scripts/` 下 yida / finance / `aiapp_create_and_poll.py` 等见 [unsupported-scripts.md](references/unsupported-scripts.md)；默认不要当正式能力调用。
- **Dev 直达规则**：应用状态、增删改查、能否删除→[app.md](references/dev/app.md)；凭证→[credentials.md](references/dev/credentials.md)；开放平台应用的管理成员/角色汇总→[member.md](references/dev/member.md)，不是 Chat 群成员；权限→[permission.md](references/dev/permission.md)；安全配置→[security.md](references/dev/security.md)；网页应用→[webapp.md](references/dev/webapp.md)；机器人线上配置→[robot.md](references/dev/robot.md)；版本历史/待发布版本/发布→[version.md](references/dev/version.md)；事件订阅→[event.md](references/dev/event.md)；本机机器人连接器/Stream连接→[connect.md](references/dev/connect.md)；MCP→先读[mcp.md](references/dev/mcp.md)，仅在进入对应阶段时再增量读取其 API 转换、映射、鉴权、表达式或故障定位子 reference，禁止一次性预读全集；明确跨两个以上 Dev 域→只先读[recipes.md](references/dev/recipes.md)。单域任务只读一份；跨域也不要预读各专题，仅当真实响应出现本页未覆盖的特殊状态或字段时补读一份。无需先读 `dingtalk-shared`、`devapp.md` 或索引，禁止重复读取 Reference。
- **Dev 命令纪律**：默认使用可审计的 `dws dev ...` 原子路径，不为发现 shortcut 调用 `dws dev help`、子组 help 或 `dws devapp +...`。应用按名称定位只有 `dws dev app list --name`，没有 `dws dev app search`；现有应用的机器人名称、模式、状态用 `dws dev app robot get`，不走 `dws chat bot`；连接器是 `dws dev connect ...`，不在 `dws dev app` 下。已知 leaf 直接执行；只有当前参数确有不确定性时才读取一次该 leaf 的 compact Schema，Schema 不可用时才调用一次精确 leaf `--help`。不要用 group help 探路。
- **Dev JSON 与分页**：所有命令带 `--format json`；`connect list/status` 还必须带它们自己的 `--json`，否则实际输出是表格。`app list`、`permission list`、`event list`、`version list` 只接受游标分页：读取返回的 `meta.pagination.endpoint_exhausted/next_token`，续页传 `--cursor <next_token>`；禁止猜 `--page`、`--page-num`，也不要从 `data` 中找旧版 `hasMore/nextCursor`。
- **Dev 完成纪律**：执行前记下用户要求的每个交付项；按依赖顺序执行，删除/停用等清理放到最后。用户最初请求写操作只授权 dry-run，不是看过预检后的正式确认。必须先展示 dry-run 的准确对象、动作、业务参数和影响，再取得用户对该预览的明确确认；随后只把同一命令的 `--dry-run` 换成 `--yes`，目标或业务参数有任何变化都重新 dry-run、展示并确认。确认前不得发出非 dry-run 写调用；`--dry-run` 不是完成。写后只做一次必要回读。相同业务错误且参数、状态均未改变时不要重试；仅在新证据实际改变命令、参数或状态后重试一次。最终逐项回答，空列表也明确写“暂无”，不要用大段原始 JSON 挤掉其它结果。
- **Devapp 跨域快路径**：创建/清理应用加机器人、网页、成员等能力，首读 `dev/recipes.md` 即可，不再预读 app 或各专题。缺参才补精确段落；新建失败不能借用其它应用。确认后的续轮直接执行已确认且未变化的命令，完成必要回读后，同轮继续下一项 dry-run 并询问该项确认，不另问“是否继续”。复用 ID、回执和已读 reference；目标/参数变化仍重新预检确认。明确 STREAM 要传 `--mode STREAM`，不建连接就不读 connect；明确不发布就不进入发布链。
- **DevDoc 搜索预算**：明确的开发文档任务直接读 [devdoc.md](references/devdoc.md)，无需冷启动预读 shared 或 Devapp。每个主题先原短语搜索；无结果或全不相关时，普通查找至多一次有依据的改写，再报告未命中。指定查询词和页数时不擅自替换或缩减；有返回不等于找到相关资料，禁止连续近义词或跨产品搜索碰运气。
- OA 先读核心 [oa.md](references/oa.md)，仅实际进入索引对应阶段时加载创建、附件或模板说明，普通查询不预读控件、节点或写入资料。监听未来审批任务或实例变化走 [dingtalk-event](../dingtalk-event/SKILL.md)。应用事件配置仍走 [DevApp](references/dev/event.md)。
- 原生 `.md` 与在线富文本 `adoc`、通用文件存储的边界见 [markdown.md](references/markdown.md)；原生 `.html`/`.htm` 文件读写见 [html.md](references/html.md)；跨组织 / profile 规则见 [profile.md](references/profile.md)。
- PAT 行为授权不是开放平台应用权限；后者见 [dev/permission.md](references/dev/permission.md)。

- OpenNodes 带内容创建白板先 `whiteboard render`，展示 SVG 和渲染提示，停止并等待用户确认当前版本。修改后重渲染、重确认。初始请求或回读不能代替确认。空白创建和直接套模板除外。
- 已有白板追加、修改、删除、清空先 `whiteboard +diff`，展示差异与风险后等用户明确确认该差异，再用同一 sourceDigest 执行 `+update`。diff 失败或有 blocker 禁写。禁原子 update 绕过，render、dry-run 和回读不能代替 diff。
