---
type: source
domain: web
status: active
learning_state: reference
created: 2026-08-17
updated: 2026-08-18
aliases:
  - 官方 Web 教学资料
  - Web Teaching Sources
tags: []
related:
  - "[[Web-MOC]]"
  - "[[Crawler Architecture]]"
  - "[[Chromium Architecture]]"
  - "[[Chrome Rendering Pipeline]]"
  - "[[Browser Automation]]"
  - "[[Scrapy]]"
source_quality: authoritative
---

# Official Web Teaching Sources

> 这里不是链接堆放区，而是按学习路径筛选后的教学入口。优先使用官方文档或维护主体明确的技术资料；具体知识仍写入对应 Concept，来源页只负责导航和版本线索。

## Stage-based reference index（不是第二条学习路径）

> 本页按 Stage 分组官方资料，用于查阅和回看，不替代 [[Learning-Path]]，也不产生第二条学习顺序。

- Stage 1：HTTP、Browser、DOM、Chrome Rendering 和 DevTools；
- Stage 2：API、Backend、Route 和 Database；
- Stage 3：Cookie、Session、Authentication、Authorization、SOP 和 CORS；
- Stage 4：Crawler、HTTP Client、HTML Parser、Scrapy 和 Data Pipeline；
- Stage 5：Browser Automation、Playwright、BrowserContext 和 Network Observation；
- Stage 6：Chrome Extension Architecture 与 Chrome Extensions。

## 1. HTTP、浏览器与渲染

- [MDN：Overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview)：客户端、服务器、请求、响应、Header 和 HTTP 流程。
- [MDN：HTTP messages](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Messages)：请求消息和响应消息的组成。
- [MDN：How browsers work](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/How_browsers_work)：浏览器从网络数据到 DOM、CSSOM 和渲染的整体过程。
- [MDN：Critical rendering path](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Critical_rendering_path)：DOM、CSSOM、Render Tree、Layout、Paint 的关键路径。

对应笔记：[[HTTP]]、[[HTTP Request]]、[[HTTP Response]]、[[Browser]]、[[Chrome Rendering Pipeline]]。

## 2. Chrome / Chromium

- [Chromium：Multi-process Architecture](https://www.chromium.org/developers/design-documents/multi-process-architecture/)：浏览器进程、Renderer 和服务拆分。
- [Chromium：Site Isolation](https://www.chromium.org/developers/design-documents/site-isolation/)：站点隔离与安全边界。
- [Chrome DevTools Protocol](https://chromedevtools.github.io/devtools-protocol/)：CDP 的 Domain、Command、Event 和版本信息。
- [Chrome for Developers：Protocol monitor](https://developer.chrome.com/docs/devtools/protocol-monitor)：在 DevTools 中观察和发送 CDP 消息。
- [Chrome for Developers：Extensions](https://developer.chrome.com/docs/extensions)：Chrome 扩展开发总入口。

对应笔记：[[Chromium Architecture]]、[[Chrome Site Isolation]]、[[Chrome DevTools Protocol]]、[[Chrome Extension Architecture]]。

## 3. 爬虫工程与 Scrapy

- [Scrapy：Architecture overview](https://docs.scrapy.org/en/latest/topics/architecture.html)：Engine、Scheduler、Downloader、Spider、Middleware、Item Pipeline 的数据流。
- [Scrapy：Scheduler](https://docs.scrapy.org/en/latest/topics/scheduler.html)：请求入队、优先级、持久化和去重过滤器。
- [Scrapy：Downloader Middleware](https://docs.scrapy.org/en/latest/topics/downloader-middleware.html)：请求发送前和响应返回后的可插入处理点。
- [Scrapy：Item Pipeline](https://docs.scrapy.org/en/latest/topics/item-pipeline.html)：清洗、校验、去重和持久化。

对应笔记：[[Crawler Architecture]]、[[URL Frontier]]、[[Request Scheduling]]、[[Scrapy]]、[[Data Pipeline]]。

## 4. Chrome 自动化与网络观测

- [Playwright：BrowserContext](https://playwright.dev/docs/api/class-browsercontext)：隔离 Context、页面生命周期和请求事件。
- [Playwright：Network](https://playwright.dev/docs/network)：请求监听、路由、修改、Mock 和 WebSocket 观测。

对应笔记：[[Browser Automation]]、[[Chrome DevTools Protocol]]、[[Chrome Storage]]、[[WebSocket]]。

## 使用来源的规则

- 先阅读来源中的结构图和数据流，再回到 Concept 用自己的话解释；
- 只把能支撑当前笔记机制的链接放入对应章节；
- 外部页面用于理解和追踪版本，不能代替本仓库的实验、代码和实际观察；
- 来源发生版本变化时，保留稳定入口并在笔记中注明具体版本或访问日期。
