---
type: concept
domain: automation
status: seed
level: 2
created: 2026-08-17
updated: 2026-08-18
track: web-application
stage: 5
learning_state: later
aliases:
  - 浏览器自动化
tags: []
related:
  - "[[Browser]]"
  - "[[DOM]]"
  - "[[Chrome DevTools]]"
  - "[[Chrome DevTools Protocol]]"
  - "[[Chromium Architecture]]"
  - "[[Chrome Storage]]"
  - "[[Crawler]]"
  - "[[Crawler Architecture]]"
  - "[[HTTP Client]]"
  - "[[Fetch API]]"
source_quality: mixed
---

# Browser Automation

## 一句话解释

Browser Automation 是由程序驱动真实或接近真实的浏览器完成导航、点击、输入、等待、读取 DOM 和保存结果的技术。

## 它解决什么问题

当数据依赖 JavaScript 执行、用户交互、复杂登录态或浏览器环境时，单纯 HTTP 客户端无法复现完整页面行为。

## 它在系统中的位置

```text
Automation Script
→ Browser Context / Page
→ Navigation / DOM / Network
→ Extracted Result
→ [[Crawler]] or Test System
```

## 核心机制

自动化必须处理页面生命周期、等待条件、上下文隔离、Cookies、网络拦截和失败截图。可靠等待应依赖可观察条件，而不是无理由长时间 sleep。

```mermaid
sequenceDiagram
  participant T as Task
  participant C as BrowserContext
  participant P as Page
  participant N as Network / DOM
  T->>C: Create isolated context
  C->>P: Open page
  P->>N: Request resources / API
  N-->>P: Response / DOM update
  T->>P: Wait for business condition
  P-->>T: Data + screenshot + trace
```

## Chrome 作为执行核心

在本仓库中，Browser Automation 默认以 Chrome/Chromium 为主要执行对象。理解 [[Chromium Architecture]] 有助于解释页面崩溃、进程资源和上下文隔离；理解 [[Chrome DevTools Protocol]] 有助于监听 Network、DOM、Runtime 和 Page 事件；理解 [[Chrome Storage]] 有助于复现登录态和页面状态。

典型选择不是“HTTP 客户端或浏览器永远二选一”，而是分层：先用 [[HTTP Client]] 或接口请求完成低成本采集，只有当 [[Chrome Rendering Pipeline]]、身份状态或交互成为必要条件时，才升级到 Chrome。

## 工具层次与选择

这些工具解决的不是同一个层次的问题。先确定需要“高层页面自动化”“跨浏览器标准化控制”还是“Chrome 底层事件”，再选择工具。

| 工具或协议 | 层次 | 适合场景 | 主要代价或边界 |
| --- | --- | --- | --- |
| `Playwright` | 高层自动化框架 | Chromium、Firefox、WebKit，多上下文、Locator、等待、请求监听和 Trace。 | 需要维护浏览器生命周期、等待条件和并发资源。 |
| `Puppeteer` | 以 Chrome/Chromium 为核心的高层自动化框架 | Chrome 主线流程、页面操作、截图、PDF 和 CDP 取证。 | 跨浏览器与标准化能力不是它的主要优势。 |
| `Selenium WebDriver` | 跨浏览器标准化自动化 API | 已有 Selenium/Grid 体系、浏览器兼容测试和多语言工程。 | 复杂网络事件和浏览器内部诊断通常需要进一步使用 BiDi 或 CDP。 |
| `WebDriver BiDi` | W3C 双向浏览器控制协议 | 通过 WebSocket 持续接收 Network、Console、Script 等事件，同时发送浏览器命令。 | 浏览器和客户端的协议支持仍需按版本验证。 |
| `Chrome DevTools Protocol` | Chrome/Blink 的底层协议 | 精确观察 Page、DOM、Runtime、Network 等 Domain，做低层调试和取证。 | Chrome 专属、抽象层低，版本兼容和资源管理责任更重。 |

### 选择规则

1. **能从响应直接得到数据**：优先 [[HTTP Client]]，不要为了“看起来像真人”而启动浏览器。
2. **只需要找到请求、参数或响应**：先用 [[Chrome DevTools]] / [[Chrome DevTools Protocol]] 取证，再判断能否复现。
3. **需要稳定执行点击、输入、滚动、登录和页面条件等待**：优先高层框架；本仓库以 Chrome/Chromium 为核心时，默认从 `Playwright` 开始。
4. **需要跨浏览器标准化或已有 Grid 资产**：选择 `Selenium WebDriver`，需要事件流时补充 `WebDriver BiDi`。
5. **需要 Chrome 内部事件、精确时间线或低层调试**：使用 `Chrome DevTools Protocol`。

浏览器自动化产生的是“运行时证据”：最终 DOM、请求/响应、Cookie、页面状态和截图。它解决浏览器才能解决的执行问题，但不默认承载全部数据量；浏览器引导后由 HTTP Client 批量复现请求的混合路径，统一放在 [[HTTP Client]] 和 [[Crawler Architecture]]。

## 关键术语

| 术语 | 定义 | 自动化中的作用 |
| --- | --- | --- |
| `BrowserContext` | 隔离页面、Cookie 和部分存储状态的浏览器上下文。 | 防止不同任务的登录态和数据串扰。 |
| `Page` | 一个可导航、可交互和可监听网络事件的页面对象。 | 承载动作、DOM 读取和页面级证据。 |
| `Frame` | 页面或 iframe 对应的文档执行上下文。 | 决定 DOM、URL 和跨站访问边界。 |
| `Locator` | 根据语义或稳定条件定位页面元素的抽象。 | 比脆弱 CSS 路径更适合稳定交互。 |
| `Wait Condition` | 对页面、Network、DOM 或业务状态的可观察等待条件。 | 代替固定 sleep，降低竞态。 |
| `Trace` | 将动作、请求、截图、DOM 和时间线关联起来的调试证据。 | 用于复现和定位自动化失败。 |

## 关系链

- [[Chromium Architecture]] 提供真实浏览器执行环境；
- BrowserContext 隔离 [[Chrome Storage]]，Page/Frame 访问 [[DOM]]；
- [[Chrome DevTools Protocol]] 或框架 Network API 观察 [[HTTP Request]] 和 [[HTTP Response]]；
- [[Chrome Rendering Pipeline]] 决定页面内容何时稳定；
- [[Crawler Architecture]] 只在 HTTP Client 无法满足数据获取条件时使用浏览器自动化。

## 一个最小例子

```text
打开页面
→ 等待目标请求或元素
→ 点击筛选条件
→ 读取最终 DOM
→ 保存截图和结构化结果
```

## 怎么观察到它

- 对照浏览器实际 Network 请求；
- 记录每个动作后的 URL、DOM 和等待条件；
- 失败时保存截图、Console、Trace 或 HAR；
- 与直接 HTTP 请求的结果比较。

## 常见误区

- 浏览器自动化不是“加长 sleep 的爬虫”；
- 能点击不代表数据提取稳定；
- 浏览器上下文中的登录态和权限数据需要谨慎处理。

## 进阶入口

- [[Chromium Architecture]]；
- [[Chrome DevTools Protocol]]；
- [[Chrome Rendering Pipeline]]；
- [[Chrome Storage]]；
- Playwright / WebDriver；
- Locator 与稳定选择器；
- Network Interception；
- 多上下文并发；
- Trace、截图和失败恢复；
- 反爬与合规边界。

## 学习资料

- [Playwright BrowserContext](https://playwright.dev/docs/api/class-browsercontext)：隔离上下文、页面生命周期和请求事件。
- [Playwright Network](https://playwright.dev/docs/network)：监听、路由、修改请求和 WebSocket 观测。
- [Puppeteer](https://pptr.dev/)：Chrome/Chromium 页面自动化、调试和浏览器控制。
- [Selenium WebDriver](https://www.selenium.dev/documentation/webdriver/)：跨浏览器 WebDriver 自动化模型。
- [Selenium WebDriver BiDi](https://www.selenium.dev/documentation/webdriver/bidi/)：基于 W3C 双向协议的事件流与浏览器控制。
- [Chrome DevTools Protocol](https://chromedevtools.github.io/devtools-protocol/)：Chrome 的 Page、DOM、Runtime、Network 等调试协议。

## 与已有知识的关系

- [[Browser]] 提供真实执行环境；
- [[DOM]] 是页面交互和读取对象；
- [[Chrome DevTools]] 提供自动化排错证据；
- [[Crawler]] 在必要时使用浏览器完成采集。

## 当前掌握状态

- 状态：seed
- 证据：已建立 HTTP 客户端与浏览器自动化的选择边界，尚未记录自动化流程。
- 下一步：对同一个动态页面比较 Fetch、HTTP 客户端和浏览器路径。
