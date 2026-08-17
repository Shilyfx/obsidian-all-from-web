# Vault Audit — 2026-08-18

> **治理状态：partially fixed / manual review**

已完成基线审计、控制规范、学习可见性迁移、Stage 1 教学视图、未来阶段 Canvas 和 Reference 入口治理。旧模板自链、历史占位链接、系统图节点数和课程缺口按安全边界保留在 Manual Review，未批量猜测修复。

> 维护报告，不是学习入口。本报告基于 baseline `a4224b58fb2fbd425ab82617705590265f84e5e3` 的只读审计；本阶段只记录问题，不提前治理正文。

**治理状态：** `audit completed / governance pending / manual review`

## Baseline Inventory

- Branch at audit start: `codex/overnight-vault-audit-20260818`
- Baseline SHA: `a4224b58fb2fbd425ab82617705590265f84e5e3`
- Tracked files: 71
- Markdown: 68
- Concept: 60
- Canvas: 2
- Domain counts: automation 1, backend 10, browser 8, crawler 16, database 4, extension 1, frontend 3, network 10, security 6, web 1
- Working tree at audit start: clean

## Systemic Findings

1. 当前状态机保持正确：`Browser = current / seed`，`URL = next / seed`；没有 Concept 被标记为 `completed`、`verified` 或其他掌握提升状态。
2. 除 Browser、URL、DOM、HTTP、HTTP Request、HTTP Response、Fetch API 外，大多数 Concept 缺少 `learning_state` 和/或 `stage`；这会让 Home 层无法可靠隐藏复杂度。
3. 多数 `seed` Concept 默认展开进阶机制，且没有统一的 Core/Later/Reference 分层；Browser、DOM、Fetch API 和 Crawler Architecture 的教学负担尤其高。
4. 大量 Concept 使用重复的“当前 Concept 自定义义 / Request / Response / 工程约束”术语表模板；部分文件还有同一术语重复行。
5. 多个 `关系链` 是机械生成的三段式链条，部分方向与正文职责不一致；HTTP Request/Response、Backend、Route、Database 等需要人工确认后再清理。
6. 部分 `status: seed` 的证据文字描述“已建立”或“用户已有基础”，不能作为用户掌握证据；本轮不提升状态，相关措辞列入后续治理。
7. 路线存在课程缺口：CSS 独立 Concept、JavaScript 与 JavaScript Runtime 的命名边界、JSON 是否仅作术语、Stage 4/5/6 的若干节点均未形成独立文件。
8. Wiki link 审计发现占位链接和缺失目标，包括 `[[Concept]]`、`[[Server]]`、`[[HTTP Header]]`、`[[EXP-001-实验标题]]`、`[[P1-项目名]]`、`[[双链]]`、`[[已有 Concept]]`、`[[问题标题]]`；这些不自动创建文件。

## Risk Codes

- `L1`：学习可见性元数据缺失或未迁移。
- `H1`：`seed` 正文包含 level 3、浏览器内部、分布式爬虫或复杂工程内容，默认展开负担过高。
- `T1`：通用术语表模板存在低信息量“工程约束”或机械 Request/Response 行。
- `T2`：术语表中出现自定义义或明显重复行。
- `R1`：关系链方向、粒度或与正文的对应关系需要人工复核。
- `E1`：掌握状态证据是 Agent 生成的总结或用户基础声明，不是本仓库中的用户实验反馈。
- `G1`：课程路线引用了尚未建档的节点或存在命名边界缺口。
- `M1`：无法在无用户反馈下安全决定是否清理、重命名、删除或改变课程语义，转 Manual Review。

## File-by-File Audit

| Path | Type | Domain | Status | Level | Learning State | Size | Role | Risk | Problems | Proposed Action |
|---|---|---|---|---:|---|---:|---|---|---|---|
| `.gitignore` | config | — | — | — | — | 29 | 忽略 Obsidian 本地状态 | none | 无 | keep |
| `00-Home/Current-Stage.md` | home | — | active | — | current | 1906 | 当前阶段仪表盘 | low | 当前焦点正确；关联 Fetch API 需随状态治理复核 | keep |
| `00-Home/Learning-Path.md` | home | — | active | — | current | 2227 | 六阶段线性路线 | medium | G1：路线包含未建档节点 | keep + manual-review |
| `00-Home/Maps/Stage-01-Web-Foundation.canvas` | canvas | — | — | — | — | 1090 | Stage 1 最小主线图 | low | JSON 可读；需由 QA 复核边和焦点 | keep |
| `00-Home/Maps/Web-System.canvas` | canvas | — | — | — | — | 1603 | Web 系统地图 | low | 复杂度可接受；不表达学习顺序 | keep |
| `00-Home/Start-Here.md` | home | — | active | — | current | 1927 | 唯一默认入口 | low | 当前 Browser/URL 状态正确 | keep |
| `00-Home/Web-MOC.md` | moc | web | active | — | reference | 2398 | 系统地图入口 | low | 当前入口与状态基本一致 | keep |
| `00-Home/Web-Terms.md` | moc | web | active | — | — | 14103 | Glossary / Reference | medium | L1；type 仍为 moc；关系图较大；含占位链接 | reference + manual-review |
| `07-Sources/Official Web Teaching Sources.md` | source | web | active | — | — | 4431 | 官方资料索引 | medium | L1；推荐阅读路径容易被误读为课程路线 | reference + manual-review |
| `Obsidian_Web_Application_Learning_Agent_Spec_v2.md` | spec | — | active | — | — | 68086 | 历史规范 | low | 历史文件，不应作为当前执行规范 | keep historical |
| `Obsidian_Web_Application_Learning_Agent_Spec_v3.md` | spec | — | active | — | — | 11814 | 当前执行规范 | medium | 需补 completed 枚举和更短 Agent 控制面 | metadata/manual-review |
| `02-Concepts/automation/Browser Automation.md` | concept | automation | seed | 2 | — | 7940 | 浏览器自动化总览 | medium | L1；H1；T1；E1；默认展开工具与 CDP | metadata-only + fold |
| `02-Concepts/backend/API.md` | concept | backend | seed | 2 | — | 3642 | API 契约入口 | medium | L1；T1；R1；E1 | metadata-only + clean |
| `02-Concepts/backend/Authentication.md` | concept | backend | seed | 3 | — | 3294 | 认证机制 | medium | L1；H1；T1；R1 | metadata-only + fold |
| `02-Concepts/backend/Authorization.md` | concept | backend | seed | 3 | — | 2997 | 授权机制 | medium | L1；H1；T1；R1 | metadata-only + fold |
| `02-Concepts/backend/Backend.md` | concept | backend | seed | 2 | — | 3860 | 后端系统入口 | medium | L1；T1；R1；E1 | metadata-only + clean |
| `02-Concepts/backend/Middleware.md` | concept | backend | seed | 2 | — | 3026 | 请求横切处理层 | medium | L1；T1；R1 | metadata-only + clean |
| `02-Concepts/backend/Observability.md` | concept | backend | seed | 3 | — | 2955 | 后端可观测性 | medium | L1；H1；T1 | metadata-only + fold |
| `02-Concepts/backend/OpenAPI.md` | concept | backend | seed | 3 | — | 2901 | API 机器契约 | medium | L1；H1；T1 | metadata-only + fold |
| `02-Concepts/backend/Queue.md` | concept | backend | seed | 3 | — | 2831 | 异步任务协调 | medium | L1；H1；T1；R1 | metadata-only + parked |
| `02-Concepts/backend/REST API.md` | concept | backend | seed | 2 | — | 3017 | API 设计风格 | medium | L1；T1；G1（GraphQL 仅为正文术语） | metadata-only + manual-review |
| `02-Concepts/backend/Route.md` | concept | backend | seed | 2 | — | 3439 | 路由分发入口 | medium | L1；T1；T2；R1；E1 | metadata-only + clean |
| `02-Concepts/browser/Browser.md` | concept | browser | seed | 2 | current | 9444 | 当前 Stage 1 主概念 | high | H1；默认展开 Chromium/渲染/爬虫边界；需 Core/Later/Reference | fold |
| `02-Concepts/browser/Chrome DevTools Protocol.md` | concept | browser | seed | 3 | — | 4899 | CDP 协议 | high | L1；H1；当前主线外；E1 | metadata-only + parked |
| `02-Concepts/browser/Chrome DevTools.md` | concept | browser | seed | 2 | — | 4707 | DevTools 证据工具 | medium | L1；H1；T1；R1 | metadata-only + reference |
| `02-Concepts/browser/Chrome Rendering Pipeline.md` | concept | browser | seed | 3 | — | 4831 | Chrome 渲染机制 | high | L1；H1；复杂 Mermaid；默认展开 Layout/Paint | metadata-only + parked |
| `02-Concepts/browser/Chrome Storage.md` | concept | browser | seed | 3 | — | 3597 | 浏览器状态总览 | medium | L1；H1；T1 | metadata-only + parked |
| `02-Concepts/browser/Chromium Architecture.md` | concept | browser | seed | 3 | — | 4507 | Chromium 进程架构 | high | L1；H1；当前主线外 | metadata-only + parked |
| `02-Concepts/browser/IndexedDB.md` | concept | browser | seed | 3 | — | 2658 | 浏览器结构化存储 | medium | L1；H1；T1 | metadata-only + parked |
| `02-Concepts/browser/Local Storage.md` | concept | browser | seed | 3 | — | 2716 | 页面键值存储 | medium | L1；H1；T1 | metadata-only + parked |
| `02-Concepts/crawler/Async Crawler.md` | concept | crawler | seed | 3 | — | 3252 | 异步采集 | high | L1；H1；T1；R1 | metadata-only + parked |
| `02-Concepts/crawler/Crawl Observability.md` | concept | crawler | seed | 3 | — | 3561 | 爬虫观测证据 | high | L1；H1；T1 | metadata-only + parked |
| `02-Concepts/crawler/Crawl Policy.md` | concept | crawler | seed | 3 | — | 2812 | 合规与范围策略 | medium | L1；H1；T1 | metadata-only + parked |
| `02-Concepts/crawler/Crawler Architecture.md` | concept | crawler | seed | 3 | — | 6954 | 爬虫系统架构 | high | L1；H1；复杂 Mermaid；G1（API Crawling） | metadata-only + parked |
| `02-Concepts/crawler/Crawler.md` | concept | crawler | seed | 2 | — | 5845 | 爬虫总览 | high | L1；H1；E1；默认引入多条工程支线 | metadata-only + later |
| `02-Concepts/crawler/Data Pipeline.md` | concept | crawler | seed | 3 | — | 3442 | 数据处理管道 | high | L1；H1；T1 | metadata-only + parked |
| `02-Concepts/crawler/Deduplication.md` | concept | crawler | seed | 2 | — | 2919 | URL/实体去重 | medium | L1；T1；R1 | metadata-only + parked |
| `02-Concepts/crawler/Distributed Crawler.md` | concept | crawler | seed | 3 | — | 3390 | 分布式爬虫 | high | L1；H1；当前明确后置 | metadata-only + parked |
| `02-Concepts/crawler/HTML Parser.md` | concept | crawler | seed | 2 | — | 3323 | HTML 解析 | medium | L1；T1；T2；R1 | metadata-only + later |
| `02-Concepts/crawler/HTTP Client.md` | concept | crawler | seed | 3 | — | 5917 | 可复现 HTTP 请求 | high | L1；H1；复杂 Request Profile；T1 | metadata-only + later |
| `02-Concepts/crawler/Incremental Crawling.md` | concept | crawler | seed | 3 | — | 2690 | 增量抓取 | high | L1；H1；T1 | metadata-only + parked |
| `02-Concepts/crawler/Rate Limiting.md` | concept | crawler | seed | 2 | — | 2866 | 采集限速 | medium | L1；T1 | metadata-only + parked |
| `02-Concepts/crawler/Request Scheduling.md` | concept | crawler | seed | 3 | — | 3286 | 请求调度 | high | L1；H1；T1；R1 | metadata-only + parked |
| `02-Concepts/crawler/Retry and Backoff.md` | concept | crawler | seed | 3 | — | 3235 | 失败重试 | high | L1；H1；T1 | metadata-only + parked |
| `02-Concepts/crawler/Scrapy.md` | concept | crawler | seed | 3 | — | 4192 | Scrapy 框架映射 | high | L1；H1；框架先于完整阶段 Gate | metadata-only + parked |
| `02-Concepts/crawler/URL Frontier.md` | concept | crawler | seed | 3 | — | 3604 | URL 任务集合 | high | L1；H1；T1 | metadata-only + parked |
| `02-Concepts/database/Database.md` | concept | database | seed | 2 | — | 3346 | 数据库入口 | medium | L1；T1；E1 | metadata-only + later |
| `02-Concepts/database/Index.md` | concept | database | seed | 2 | — | 2822 | 查询索引 | medium | L1；T1 | metadata-only + parked |
| `02-Concepts/database/SQL.md` | concept | database | seed | 2 | — | 2707 | 关系数据库语言 | medium | L1；T1 | metadata-only + parked |
| `02-Concepts/database/Transaction.md` | concept | database | seed | 2 | — | 2746 | 数据库事务 | medium | L1；T1；T2 | metadata-only + parked |
| `02-Concepts/extension/Chrome Extension Architecture.md` | concept | extension | seed | 3 | — | 4247 | 扩展架构 | high | L1；H1；当前明确后置 | metadata-only + parked |
| `02-Concepts/frontend/DOM.md` | concept | frontend | seed | 2 | later | 10502 | DOM 机制 | high | H1；正文过长；缺少统一 Core/Later/Reference | fold |
| `02-Concepts/frontend/HTML.md` | concept | frontend | seed | 2 | — | 2900 | HTML 结构入口 | medium | L1；T1；T2 | metadata-only + later |
| `02-Concepts/frontend/JavaScript Runtime.md` | concept | frontend | seed | 2 | — | 3305 | 浏览器 JS 运行时 | medium | L1；T1；T2；G1（路线写 JavaScript） | metadata-only + later |
| `02-Concepts/network/DNS.md` | concept | network | seed | 2 | — | 2774 | 域名解析 | medium | L1；T1；R1 | metadata-only + parked |
| `02-Concepts/network/Fetch API.md` | concept | network | seed | 3 | later | 14955 | Fetch API 机制 | high | H1；正文过长；进阶内容已部分折叠但需 QA | fold |
| `02-Concepts/network/HTTP Caching.md` | concept | network | seed | 2 | — | 2976 | HTTP 缓存 | medium | L1；T1；R1 | metadata-only + parked |
| `02-Concepts/network/HTTP Headers.md` | concept | network | seed | 2 | — | 3247 | Header 元信息 | medium | L1；T1；R1 | metadata-only + parked |
| `02-Concepts/network/HTTP Request.md` | concept | network | seed | 2 | later | 4968 | 请求消息 | medium | T1；当前正文仍含 Fetch/XHR 后置内容 | fold |
| `02-Concepts/network/HTTP Response.md` | concept | network | seed | 2 | later | 4124 | 响应消息 | medium | T1；需与 Request 对齐 Core | fold |
| `02-Concepts/network/HTTP.md` | concept | network | seed | 2 | later | 5165 | HTTP 协议入口 | medium | T1；R1；需压缩默认展开 | fold |
| `02-Concepts/network/HTTPS.md` | concept | network | seed | 2 | — | 2818 | TLS 保护下的 HTTP | medium | L1；T1 | metadata-only + parked |
| `02-Concepts/network/Server-Sent Events.md` | concept | network | seed | 3 | — | 2654 | SSE 实时推送 | high | L1；H1；当前明确后置 | metadata-only + parked |
| `02-Concepts/network/WebSocket.md` | concept | network | seed | 3 | — | 2747 | 双向实时通信 | high | L1；H1；当前明确后置 | metadata-only + parked |
| `02-Concepts/security/CORS.md` | concept | security | seed | 2 | — | 3200 | 跨源读取控制 | medium | L1；T1 | metadata-only + parked |
| `02-Concepts/security/CSRF.md` | concept | security | seed | 3 | — | 3014 | 跨站请求伪造 | high | L1；H1；T1 | metadata-only + parked |
| `02-Concepts/security/Chrome Site Isolation.md` | concept | security | seed | 3 | — | 3511 | Chrome 站点隔离 | high | L1；H1；当前明确后置 | metadata-only + parked |
| `02-Concepts/security/Cookie.md` | concept | security | seed | 2 | — | 3054 | 浏览器状态传递 | medium | L1；T1；T2 | metadata-only + later |
| `02-Concepts/security/Same-Origin Policy.md` | concept | security | seed | 2 | — | 2963 | 浏览器同源边界 | medium | L1；T1；R1 | metadata-only + parked |
| `02-Concepts/security/Session.md` | concept | security | seed | 2 | — | 2995 | 服务端会话状态 | medium | L1；T1；T2 | metadata-only + later |
| `02-Concepts/web/URL.md` | concept | web | seed | 2 | next | 3664 | URL 资源地址 | medium | Stage 1 后续；正文尚未统一 Core/Later/Reference | fold |

## Curriculum Gaps — 只报告，不自动补

- `CSS`：Browser、DOM、Rendering Pipeline 多次引用，但没有独立 Concept；是否独立建档留待人工决策。
- `JavaScript` / `JavaScript Runtime`：路线写 `JavaScript`，实际文件为 `JavaScript Runtime.md`；不自动重命名或创建别名文件。
- `JSON`：当前作为 Fetch/API 数据格式出现，没有独立 Concept；本轮不创建。
- Stage 4：`API Crawling`、`Browser vs HTTP` 没有独立 Concept；由 Crawler/Crawler Architecture 现有正文承载，是否拆分留待人工决策。
- Stage 5：`Playwright`、`Locator`、`BrowserContext` 没有独立 Concept；目前只是正文术语/未来工具节点。
- Stage 6：`Manifest`、`Content Script`、`Messaging`、`Service Worker` 没有独立 Concept；目前由 Chrome Extension Architecture 承载。
- 其他路线缺口：`Frontend`、`Server`、`API Crawling` 的课程入口边界需后续决定。

## Link Audit Summary

### Resolved or intentionally path-based

现有主线双链大多能解析到当前文件名；Canvas 文件使用路径型链接，需由 Obsidian 实际解析确认。

### Missing / placeholder / manual review

以下链接没有对应 baseline 文件，且不应在本轮自动创建：

- `[[Concept]]`
- `[[Server]]`
- `[[HTTP Header]]`（仓库实际文件为 `HTTP Headers.md`）
- `[[EXP-001-实验标题]]`
- `[[P1-项目名]]`
- `[[双链]]`
- `[[已有 Concept]]`
- `[[问题标题]]`

### Relationship review queue

- HTTP Request / HTTP Response 的关系链已在上一轮小修中处理，但全仓仍有多处模板式三段链。
- Backend、Route、Database、Crawler 与各自 `关键术语` 表的方向需要逐篇人工确认。
- `Web-Terms` 的 `[[Concept]]` 是模板/说明性链接，不应自动生成文件。

## Manual Review

以下项目没有在无用户反馈时安全自动决策，后续阶段只做不依赖它们的治理：

1. 是否为 CSS、Server、Frontend、API Crawling、Playwright、Manifest 等课程缺口创建 Concept。
2. 是否重命名 `JavaScript Runtime.md` 或仅在路线中保留显示别名。
3. 是否清理所有历史“用户已有基础”措辞；不能把它们当掌握证据，但是否保留为学习背景需人工决定。
4. 是否重写 Web-Terms 的大关系图；当前只允许把它标为 Reference，不因 Graph 外观删除链接。
5. 是否修正所有机械 `关系链`；先保留真实正文链接，避免批量误删用户知识关系。
6. 是否将 level 3 Concept 的默认内容进一步拆分；本轮只报告，不删除高级知识。

## Phase 1 Decision

- `Vault-Audit-2026-08-18.md`：创建本报告并在本阶段提交。
- Concept 正文：本阶段不修改。
- Concept `status`：本阶段不修改。
- 新 Concept / Experiment / Project：不创建。
- 下一阶段可执行：Agent 控制面、Validator、learning visibility 分类和 Stage 1 教学视图治理。
