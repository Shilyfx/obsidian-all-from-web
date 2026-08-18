---
type: concept
domain: crawler
status: seed
level: 2
created: 2026-08-17
updated: 2026-08-18
track: web-application
stage: 4
learning_state: later
aliases:
  - 爬虫
  - Web Scraping
tags: []
related:
  - "[[HTTP]]"
  - "[[HTTP Request]]"
  - "[[HTTP Response]]"
  - "[[Browser]]"
  - "[[Database]]"
  - "[[Crawler Architecture]]"
  - "[[URL Frontier]]"
  - "[[HTTP Client]]"
  - "[[Data Pipeline]]"
  - "[[Crawl Policy]]"
  - "[[Scrapy]]"
source_quality: mixed
---

# Crawler

## 一句话解释

Crawler（爬虫）是自动发现、请求、解析和保存 Web 数据的程序或流程。

## 它解决什么问题

手工打开大量页面、复制数据既慢又容易出错。爬虫把数据采集过程变成可重复的流水线，但必须遵守目标站点的权限、条款、速率和隐私边界。

## 它在系统中的位置

```text
Seed URLs
→ [[HTTP Request]] / Browser
→ [[HTTP Response]]
→ Parse / Normalize / Deduplicate
→ [[Database]] 或文件
```

## 核心机制

一个可解释的爬虫流程通常包括：

```text
发现 URL
→ 判断抓 HTML、API 还是需要浏览器
→ 发起请求
→ 检查状态码和响应类型
→ 解析内容
→ 清洗、规范化、去重
→ 保存数据
→ 记录失败和重试
```

爬虫不等于某个框架。requests、httpx、BeautifulSoup、Scrapy、Playwright 等只是流程中的工具选择。

## 架构扩展

把“爬虫”拆开后，最重要的不是工具名，而是职责边界：

```text
Seed / Link Discovery
→ [[URL Frontier]]
→ [[Request Scheduling]]
→ [[HTTP Client]] 或 [[Browser Automation]]
→ [[HTML Parser]] / API Decoder
→ [[Data Pipeline]]
→ [[Database]]
```

旁路约束包括 [[Crawl Policy]]、[[Rate Limiting]]、[[Retry and Backoff]]、[[Deduplication]] 和 [[Crawl Observability]]。这样可以判断一个问题到底属于发现、调度、请求、解析、质量还是保存，而不是笼统地说“爬虫不稳定”。

## 关键术语

| 术语 | 定义 | 在爬虫中的位置 |
| --- | --- | --- |
| `Seed URL` | 爬虫启动时已知的初始地址。 | 进入 [[URL Frontier]] 的起点。 |
| `HTML Path` | 直接请求并解析初始 HTML 的采集路径。 | 适合数据已经在 Response Body 中的页面。 |
| `API Path` | 复现页面实际调用的 JSON、GraphQL 或其他接口。 | 适合 Network 中存在结构化数据响应的页面。 |
| `Browser Path` | 使用 Chrome 执行 JavaScript、交互和状态管理后再读取数据。 | 适合运行时生成或依赖页面交互的数据。 |
| `Normalize` | 将 URL、日期、文本、金额和编码转换成统一表示。 | 位于 Parser 和 Data Pipeline 之间。 |
| `Entity` | 采集系统希望保存的业务对象，例如文章、商品或评论。 | 与请求级去重不同，需要独立的实体身份。 |
| `Idempotent Write` | 同一实体重复写入不会产生不可控重复或错误状态。 | 支撑重试、增量和分布式执行。 |

## 关系链

- [[Browser]] 和 DevTools 帮助判断数据属于 HTML、API 还是运行时 DOM；
- [[HTTP Client]] 负责低成本获取，[[Browser Automation]] 负责必要的 Chrome 执行；
- [[HTML Parser]] 或 API Decoder 产生字段，[[Data Pipeline]] 负责质量、去重和保存；
- [[Rate Limiting]]、[[Retry and Backoff]] 和 [[Crawl Policy]] 约束请求行为；
- [[Crawl Observability]] 把每次任务连接回 Request、Response、解析和实体结果。

## 一个最小例子

面对一个列表页，先在 DevTools 判断：

1. 初始 HTML 是否已经包含目标数据；
2. 页面是否通过 Fetch/XHR 请求 JSON；
3. 是否必须执行 JavaScript 才能得到数据。

然后根据证据选择 HTTP 客户端、解析器或真实浏览器。

## 怎么观察到它

- 在 DevTools Network 中观察页面请求；
- 用一个请求复现同样的 URL、Method 和必要 Headers；
- 对比原始 Response 与浏览器最终显示结果；
- 为解析结果保留原始 URL、抓取时间和失败原因。

## 常见误区

- 能在浏览器看到数据，不代表初始 HTML 中就有数据。
- 直接复制浏览器全部 Headers 可能掩盖真正的必要条件。
- 爬虫的难点不只有请求，还包括解析、去重、增量更新、失败恢复和数据质量。
- 反爬绕过不是默认学习目标，必须先确认授权和合规边界。

## 进阶入口

- [[Crawler Architecture]]：把采集流程拆成可替换组件；
- [[URL Frontier]]：管理待抓取 URL 和任务状态；
- [[HTTP Client]]：处理直接请求、连接和响应；
- [[Data Pipeline]]：把响应转为可校验、可保存的数据；
- [[Crawl Policy]]：定义范围、合规和停止条件；
- [[Scrapy]]：观察框架如何组合调度器、下载器和 Item Pipeline；
- Cookie、Session 和登录态；
- 限速、退避、重试和并发控制；
- robots.txt、服务条款和隐私数据边界；
- 动态渲染与 Browser Automation；
- 增量抓取、断点恢复和数据血缘；
- 解析器容错与结构变化监控。

## 与已有知识的关系

- [[HTTP]]：爬虫的基础通信协议；
- [[HTTP Request]]：爬虫发送的请求；
- [[HTTP Response]]：爬虫需要检查和解析的结果；
- [[Browser]]：判断页面实际数据流和动态渲染；
- [[Database]]：保存规范化后的数据。

## 我的实验

- 待完成“抓 HTML、抓 API、使用浏览器”三种路径的选择实验。

## 我的实际使用

- 待接入 Web-Lab Crawler Stage。

## 我的未解决问题

- [ ] 如何从 Network 证据判断一个页面最适合哪种采集方式？
- [ ] 如何设计失败重试而不重复写入数据？

## 当前掌握状态

- 状态：seed
- 证据：用户声明已有爬虫基础，本笔记先统一采集流水线和选择依据。
- 下一步：用一个真实页面画出请求、解析和保存的数据流。
