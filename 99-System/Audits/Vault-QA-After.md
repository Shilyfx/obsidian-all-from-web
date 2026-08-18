---
title: "Structural QA After"
type: audit
status: completed
created: 2026-08-18
updated: 2026-08-18
branch: codex/overnight-vault-audit-20260818
baseline: a4224b58fb2fbd425ab82617705590265f84e5e3
---

# Structural QA After

本报告只验证仓库结构不变量、状态一致性、Canvas JSON 和导航语义，不代表教学语义已经通过最终人工审查。无法安全判断的语义问题保留在 Manual Review；没有为追求全绿而猜测性修复旧关系。

## 1. Baseline 与范围

- 基线提交：`a4224b58fb2fbd425ab82617705590265f84e5e3`
- 工作分支：`codex/overnight-vault-audit-20260818`
- 主分支：`main` 未修改，未推送
- audited content HEAD before report-only commit: `ac5820549947376238eb1bfb06002f93afb6db6d`
- Concept：60 个
- 最终 Markdown：72 个（包含本 After 报告）
- Canvas：7 个，另有 `.gitignore` 和只读 QA 工具

## 2. 学习状态检查

| 检查项 | 结果 |
| --- | --- |
| Concept status | `seed: 60` |
| `understood` / `verified` / `applied` / `solid` | 0；未自动制造掌握证据 |
| learning_state | `current: 1`，`next: 1`，`later: 22`，`parked: 35`，`reference: 1` |
| 缺失 learning_state | 0 |
| 非法 status | none |
| 非法 learning_state | none |
| current | `02-Concepts/browser/Browser.md` |
| next | `02-Concepts/web/URL.md` |
| Stage 1 九篇 | 全部保留 `seed`，状态证据为 neutral |

唯一主线仍是 Browser → URL；没有把 HTTP、DOM、Fetch API 或后续阶段错误提升为当前学习焦点。

## 3. Validator 结果（结构检查）

运行：`python3 99-System/Tools/vault_check.py`

- 退出状态：0；
- 本轮正常运行的 WARNING 数：75；WARNING 不改变结构检查的成功结论；
- Frontmatter 状态枚举检查：通过；
- 当前/下一步唯一性：通过；
- Browser/URL 约束：通过；
- Concept learning_state 完整性：通过；
- 非 seed 证据警告：无；
- 大体量 seed 缺少 Core/Later/Reference：无；
- Validator 仍报告部分未解析链接和旧模板自链，作为发现项，不自动修复。

## 4. Canvas 与边目标

| Canvas | 节点 | 边 | 结果 |
| --- | ---: | ---: | --- |
| `Stage-01-Web-Foundation.canvas` | 6 | 5 | 既有主线有效，未重写 |
| `Stage-02-Full-Stack.canvas` | 7 | 6 | 新增，边目标有效 |
| `Stage-03-State-Auth.canvas` | 7 | 6 | 新增，边目标有效 |
| `Stage-04-Crawler.canvas` | 5 | 6 | 新增，边目标有效 |
| `Stage-05-Automation.canvas` | 7 | 6 | 新增，边目标有效 |
| `Stage-06-Extension.canvas` | 6 | 9 | 新增，边目标有效 |
| `Web-System.canvas` | 9 | 8 | 既有系统地图有效；超过七节点规则但不属于 Stage 教学图 |

所有 Canvas JSON 均可解析，所有 edge 的 `fromNode` 和 `toNode` 均指向现有节点。未来地图中的 Playwright、Manifest 等未建文件概念保持为文本节点。

## 5. Broken / unresolved links

主动教学九篇未发现新的缺失目标。全库发现项主要是：

- 历史 v2 规范的 `[[Server]]`、`[[HTTP Header]]`、`[[EXP-001-实验标题]]`、`[[P1-项目名]]`、`[[双链]]`、`[[已有 Concept]]`、`[[问题标题]]` 等模板占位；
- 审计报告中的示例占位链接；它们是审计证据文本，不是学习导航；
- `HTTP Header` 与现有文件 `HTTP Headers.md` 的单复数命名差异；
- `Server`、`JSON` 等未来或系统层概念没有被擅自创建 Markdown。

这些项均已在基线审计或本报告中说明，涉及历史文本、命名决策或未来课程边界，留在 Manual Review。

## 6. Self-links

Stage 1 九篇已清理同名自链。其余 Backend、Browser advanced、Crawler、Database、Extension、Network parked 和 Security parked 文件仍有旧模板同名自链；它们需要逐篇语义判断，未进行批量删除。

## 7. Curriculum gaps / Manual Review

以下缺口不通过自动创建 Concept 解决：

1. CSS 的独立教学位置以及它与 DOM、CSSOM、Rendering 的关系；
2. `JavaScript` 与现有 `JavaScript Runtime` 的命名边界；
3. JSON 是数据格式还是是否需要独立 Concept；
4. Stage 4 的 API Crawling、Browser vs HTTP 和 HTTP Client 的粒度；
5. Stage 5 是否实际引入 Playwright、Locator、BrowserContext；
6. Stage 6 的 Manifest、Content Script、Messaging、Service Worker、Storage 的拆分；
7. Backend、Frontend、API、Crawler 的跨域关系和进入学习路径的前置条件；
8. 历史模板占位符和旧自链是否应保留为历史证据或逐篇清理。

处理决定：记录、跳过，不新增 Concept，不改变当前学习状态。

## 8. Earlier audit scope

- Phase 1：`99-System/Audits/Vault-Audit-2026-08-18.md`
- Phase 2：`AGENTS.md`、v2/v3 规范、`99-System/Tools/vault_check.py`、`Vault-QA-Before.md`
- Phase 3：53 个 Concept 仅补充 `learning_state` 和 `updated`
- Phase 4：指定的 Stage 1 九篇教学笔记，分三次提交
- Phase 5：五张未来阶段 Canvas
- Phase 6：`Web-Terms.md`、`Official Web Teaching Sources.md`
- Earlier audit：本报告及基线审计记录

没有新建 EXP、项目结果、Playwright/扩展 API Concept，也没有删除或移动专业笔记。

## 9. Remaining risks

- 旧知识库仍包含大量进阶内容，但已通过 learning_state、Core/Later/Reference 和 Home 入口隐藏；
- Web-System 是系统关系图，不是七节点教学图；
- Validator 是标准库、只读、宽容解析器，不替代 Obsidian 对实际解析和渲染的检查；
- 所有 Concept 仍是 seed，后续必须依靠用户解释、实验或项目证据推进 status；
- 未解析占位符和旧模板自链仍会影响全局 Graph 的美观，但不影响当前线性入口。

## 10. Completion boundary

本报告只定义结构 QA 的完成边界，不替代外部语义审查。下一步不自动推进课程；默认仍从 `[[Start-Here]]` → `[[Current-Stage]]` → `[[Browser]]` 开始。
