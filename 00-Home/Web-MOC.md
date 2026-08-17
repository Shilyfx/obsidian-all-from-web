---
type: moc
domain: web
status: active
created: 2026-08-17
updated: 2026-08-17
---

# Web-MOC

> 这是一张分层技术地图，不是所有笔记的目录。它展示基础节点、派生机制和工程应用之间的主要连接。

```mermaid
flowchart TD
  A["Browser / Chrome"] --> B["HTTP / Network"]
  B --> C["Backend / API"]
  C --> D["Database"]
  B --> E["Crawler Architecture"]
  E --> F["HTTP Client"]
  E --> G["Chrome Automation"]
  F --> H["HTML Parser / Data Pipeline"]
  G --> H
  H --> D
  I["Security / State"] -.-> A
  I -.-> B
  I -.-> C
  J["DevTools / CDP / Observability"] -.-> A
  J -.-> E
  J -.-> H
```

## 当前学习入口

- 运行规范：[[Obsidian_Web_Application_Learning_Agent_Spec_v2]]
- 教学资料索引：[[Official Web Teaching Sources]]
- 术语索引：[[Web-Terms]]
- 当前起点：已有 Web、Backend、Crawler 基础；状态通过解释和实验继续确认。
- 当前主线：[[Browser]] → [[URL]] → [[HTTP]] → [[HTTP Request]] / [[HTTP Response]]

## 自动概念索引

下面的表格由 Dataview 根据笔记的 Frontmatter 自动生成。它不是替代 MOC 的目录，而是用于检查概念是否已经归类、是否仍处于 seed 状态，以及下一步应优先补哪一层。

```dataview
TABLE domain AS "领域", level AS "层级", status AS "掌握状态", file.mtime AS "最近更新"
FROM "02-Concepts"
WHERE type = "concept"
SORT domain ASC, level ASC, file.name ASC
```

## 待解释或待验证节点

```dataview
TABLE domain AS "领域", level AS "层级", status AS "状态"
FROM "02-Concepts"
WHERE type = "concept" AND status != "verified"
SORT level DESC, domain ASC, file.name ASC
```

> Dataview 只负责从已有 Frontmatter 生成索引，不负责替代正文解释。每个概念仍必须包含术语表、上下游关系、边界条件和至少一个可追溯资料来源。

## 1. Browser / Frontend 执行层

- [[Browser]]
- [[URL]]
- [[HTML]]
- [[DOM]]
- [[JavaScript Runtime]]
- [[Chrome DevTools]]
- [[Chromium Architecture]]
- [[Chrome Rendering Pipeline]]
- [[Chrome DevTools Protocol]]
- [[Chrome Storage]]
- [[Local Storage]]
- [[IndexedDB]]
- [[Fetch API]]

核心执行链：

```text
HTML
→ DOM
→ JavaScript Runtime
→ Fetch API / DOM Update
→ Browser Display
```

## 2. Network / Protocol

- [[HTTP]]
- [[HTTP Request]]
- [[HTTP Response]]
- [[DNS]]
- [[HTTPS]]
- [[HTTP Headers]]
- [[HTTP Caching]]
- [[WebSocket]]
- [[Server-Sent Events]]

核心数据流：

```text
URL
→ DNS
→ HTTPS
→ HTTP Request
→ HTTP Response
```

## 3. State / Security

- [[Same-Origin Policy]]
- [[CORS]]
- [[Cookie]]
- [[Session]]
- [[Chrome Site Isolation]]
- [[CSRF]]

核心关系：

```text
Same-Origin Policy
→ CORS
→ Fetch API 是否能读取响应

Set-Cookie
→ Cookie
→ Session
→ Backend 识别请求
```

## 4. Backend / API

- [[API]]
- [[REST API]]
- [[Route]]
- [[Middleware]]
- [[Backend]]
- [[Authentication]]
- [[Authorization]]
- [[OpenAPI]]
- [[Queue]]
- [[Observability]]

核心数据流：

```text
HTTP Request
→ Middleware
→ Route
→ Backend
→ API Response
```

## 5. Database

- [[Database]]
- [[SQL]]
- [[Transaction]]
- [[Index]]

核心关系：

```text
Backend
→ SQL
→ Index / Query Plan
→ Transaction
→ Database
```

## 6. Crawler / Automation

- [[Crawler]]
- [[HTML Parser]]
- [[Rate Limiting]]
- [[Deduplication]]
- [[Browser Automation]]
- [[Crawler Architecture]]
- [[URL Frontier]]
- [[HTTP Client]]
- [[Request Scheduling]]
- [[Retry and Backoff]]
- [[Crawl Policy]]
- [[Async Crawler]]
- [[Data Pipeline]]
- [[Incremental Crawling]]
- [[Scrapy]]
- [[Crawl Observability]]
- [[Distributed Crawler]]

采集决策主线：

```text
页面数据在哪里？
→ [[HTML]] / [[HTML Parser]]
→ Fetch/XHR API
→ [[Browser Automation]]
→ [[Rate Limiting]] / [[Deduplication]]
```

完整采集架构：

```text
Seed / Link Discovery
→ URL Frontier
→ Request Scheduling
→ HTTP Client 或 Chrome
→ HTML Parser / API Decoder
→ Data Pipeline
→ Database
```

其中 Crawl Policy、Rate Limiting、Retry and Backoff、Deduplication 和 Crawl Observability 是贯穿各阶段的约束与证据层。

Chrome 动态采集分支：

```text
Chromium Architecture
→ Rendering Pipeline
→ Chrome DevTools / CDP
→ Browser Automation
→ Chrome Storage / Extension Architecture
```

## 7. Extension

- [[Chrome Extension Architecture]]
- [[Chrome Storage]]
- [[Chrome DevTools Protocol]]

核心数据流：

```text
Content Script
→ Message
→ Extension Service Worker
→ Chrome Storage / Backend
```

## 8. 实验与证据

- 当前没有已执行的实验记录；实验开始并经用户确认后，才在 `03-Experiments/` 创建文件。
- 新实验统一存放在 `03-Experiments/`。
- Concept 未经用户解释或亲自验证，不提升为 `verified`。
- 每个派生节点必须能回到一个父节点，并能继续连接到实验、项目或排错问题。

## 9. 外部教学资料

- [[Official Web Teaching Sources]]：按 HTTP、浏览器渲染、Chrome/CDP、Scrapy 和 Playwright 分组的官方资料入口。

## 下一批待补节点

这些是后续方向，不是空白占位文件。下一轮优先从已有主线继续向真实项目和协议边界扩展：

- Sitemap / Robots / Crawl Budget：把发现范围、站点声明和采集成本连接起来；
- GraphQL / Webhooks：补充非典型 REST 和事件驱动接口；
- Schema Evolution / Data Quality：处理字段漂移、版本和结果可信度；
- Browser Context / Network Interception：把 Chrome 自动化推进到可复现工程；
- Crawler Project / Chrome Extension Project：用真实项目和已确认实验承接技术节点。

## MOC 维护规则

- 加入主干节点、派生技术簇、阶段节点、重要 Project 和能复用的 Experiment；
- 新术语先进入已有 Concept、Daily 或 Inbox；
- 派生节点必须有独立问题、机制、边界和至少两个真实连接；
- 不因为出现一个新词就新增一级分类；
- 文件夹负责分类，双链负责表达关系。
