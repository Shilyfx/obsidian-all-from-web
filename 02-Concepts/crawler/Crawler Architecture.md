---
type: concept
domain: crawler
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - 爬虫架构
tags: []
related:
  - "[[Crawler]]"
  - "[[URL Frontier]]"
  - "[[HTTP Client]]"
  - "[[Data Pipeline]]"
  - "[[Browser Automation]]"
  - "[[Scrapy]]"
source_quality: mixed
---

# Crawler Architecture

## 一句话解释

爬虫架构是把 URL 发现、请求调度、下载、解析、数据处理、持久化和监控组织成可恢复流水线的系统设计。

## 它解决什么问题

单脚本适合验证一个页面，但无法清晰处理海量 URL、并发、失败重试、断点恢复、数据质量和重复执行。架构化后，每个阶段有明确输入、输出和失败边界。

## 系统位置

```text
Seed
→ [[URL Frontier]]
→ [[Request Scheduling]]
→ [[HTTP Client]] / [[Browser Automation]]
→ [[HTML Parser]] / API Decoder
→ [[Data Pipeline]]
→ Database / Export
```

## 架构图

```mermaid
flowchart LR
  A["Seed / Link Discovery"] --> B["URL Frontier"]
  B --> C["Request Scheduling"]
  C --> D["HTTP Client"]
  C --> E["Chrome / Browser Automation"]
  D --> F["HTTP Response"]
  E --> G["Rendered DOM / Network Evidence"]
  F --> H["HTML Parser / API Decoder"]
  G --> H
  H --> I["Data Pipeline"]
  I --> J["Database / Export"]
  K["Policy / Rate Limit / Retry"] -.-> B
  K -.-> C
  K -.-> D
  L["Observability"] -.-> C
  L -.-> D
  L -.-> I
```

图中实线表示主数据流，虚线表示贯穿多个阶段的约束与证据。这样可以把“抓不到”继续拆成发现、调度、下载、渲染、解析或保存问题。

## 核心机制

至少拆出四类状态：

- Request State：待抓、运行中、成功、失败、放弃；
- Page State：原始响应、解析结果、结构版本；
- Entity State：新建、更新、删除、未知；
- Crawl State：队列、检查点、指标、错误。

## 工程判断

HTTP 客户端、浏览器自动化和解析器不是互斥的“框架选择”，而是同一架构中不同下载/执行适配器。先判断数据来源，再选择成本最低的路径。

## 动态页面的采集决策

不要先问“应该用 Selenium、Playwright 还是 requests”，而要先识别 **Data Path**：数据从服务器到最终实体，究竟经过了哪一条路径。

| 观测证据 | 数据路径 | 首选适配器 | 交给哪个 Concept |
| --- | --- | --- | --- |
| Document 响应正文已经包含目标字段 | HTML → Parser | [[HTTP Client]] | [[HTML Parser]] |
| HTML 中没有字段，但有内嵌 JSON 或初始状态 | HTML → Script State → Decoder | [[HTTP Client]]，必要时先取原始响应 | [[Data Pipeline]] |
| Fetch/XHR/GraphQL 响应包含结构化数据 | Browser → Network API | 复现接口的 [[HTTP Client]] | [[HTTP Request]] / [[HTTP Response]] |
| 必须执行脚本、点击、滚动、登录或等待业务状态 | Browser → JavaScript → DOM/Network | [[Browser Automation]] | [[DOM]] / [[Chrome Rendering Pipeline]] |
| 浏览器只负责登录、签名或拿到短期状态，数据接口可复现 | Browser Bootstrap → API | 混合采集 | [[HTTP Client]] + [[Browser Automation]] |

```mermaid
flowchart TD
  A["需要采集页面数据"] --> B{"数据在哪条路径出现?"}
  B -->|"Document HTML"| C["HTTP Client → HTML Parser"]
  B -->|"内嵌 JSON / 初始状态"| D["HTTP Client → State Decoder"]
  B -->|"Fetch / XHR / GraphQL"| E["Network 取证 → Request Profile → HTTP Client"]
  B -->|"脚本 / 交互 / DOM 状态"| F["Browser Automation → DOM 或 Network"]
  B -->|"登录 / 签名 / 短期状态"| G["Browser Bootstrap → Session/Token → HTTP Client"]
  C --> H["Data Pipeline"]
  D --> H
  E --> H
  F --> H
  G --> H
```

判断边界如下：[[Chrome Rendering Pipeline]] 解释页面为什么在某个阶段才出现内容；本笔记决定采用哪条获取路径；[[HTTP Client]] 解释如何复现 Network 请求；[[Browser Automation]] 解释如何控制浏览器和等待运行时条件。四者通过 Data Path 连接，但不互相复制正文。

## 关键术语

| 术语 | 定义 | 在本架构中的位置 |
| --- | --- | --- |
| [[URL Frontier]] | 保存待处理 URL、请求状态和调度元数据的动态集合。 | 连接发现和调度。 |
| [[Request Scheduling]] | 根据优先级、Host、时间窗和预算选择下一个请求。 | 决定何时执行 Frontier 中的任务。 |
| `Adapter` | 对同一上层接口提供不同获取实现的组件。 | HTTP Client 和 Browser Automation 都是获取适配器。 |
| `Checkpoint` | 用于中断后恢复的队列、状态或数据保存点。 | 连接持久化、恢复和增量抓取。 |
| `Entity State` | 实体在新建、更新、删除或未知等阶段的状态。 | 让数据管道不只保存一次性结果。 |
| `Data Path` | 数据从响应、脚本状态或浏览器运行时到最终实体的实际流转路径。 | 决定采用 HTML Parser、API Decoder、HTTP Client 还是 Browser Automation。 |
| `Hybrid Acquisition` | 用浏览器完成登录/初始化，再用 HTTP Client 承担可复现的批量请求。 | 在浏览器能力和请求吞吐之间取得平衡。 |

## 关系链

- 输入：[[Crawler]] 接收 Seed 和发现到的链接；
- 调度：[[URL Frontier]] 保存候选任务，[[Request Scheduling]] 决定执行顺序；
- 获取：[[HTTP Client]] 适合直接请求，[[Browser Automation]] 适合需要 Chrome 执行的页面；
- 决策：先识别 Data Path，再选择最低成本的 Adapter；
- 产物：Response 进入 [[HTML Parser]] 或 API Decoder，再进入 [[Data Pipeline]]；
- 约束：[[Crawl Policy]]、[[Rate Limiting]]、[[Retry and Backoff]] 和 [[Crawl Observability]] 横跨多个阶段。

## 关键失败边界

```text
发现失败 ≠ 请求失败
请求失败 ≠ 解析失败
解析成功 ≠ 数据质量正确
保存成功 ≠ 下次可增量恢复
```

## 与已有知识的关系

- [[URL Frontier]] 管理待处理空间；
- [[HTTP Client]] 和 [[Browser Automation]] 承担获取；
- [[Data Pipeline]] 负责清洗、校验、去重和保存；
- [[Scrapy]] 是一个把这些组件组合起来的工程框架。

## 进阶入口

- 分布式队列与租约；
- 优先级和预算调度；
- 增量抓取与数据版本；
- 失败分类与可观测性；
- 数据血缘和可重放原始响应。

## 学习资料

- [Scrapy Architecture overview](https://docs.scrapy.org/en/latest/topics/architecture.html)：用一个成熟框架对照 Engine、Scheduler、Downloader、Spider 和 Item Pipeline 的职责。
- [MDN Overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview)：理解浏览器和爬虫都共同使用的请求—响应基础。

## 当前掌握状态

- 状态：seed
- 证据：建立了完整爬虫流水线和失败边界，尚未映射到用户已有项目。
- 下一步：选一个已有爬虫，画出组件、状态和数据流。
