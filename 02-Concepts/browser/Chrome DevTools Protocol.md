---
type: concept
domain: browser
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - CDP
  - Chrome 调试协议
tags: []
related:
  - "[[Chrome DevTools]]"
  - "[[Chromium Architecture]]"
  - "[[Browser Automation]]"
  - "[[HTTP Request]]"
  - "[[DOM]]"
  - "[[Crawler]]"
source_quality: authoritative
---

# Chrome DevTools Protocol

## 一句话解释

Chrome DevTools Protocol（CDP）是通过结构化命令和事件，对 Chrome/Chromium 的 DOM、Network、Runtime、Page、Performance 等能力进行程序化观察和控制的协议。

## 为什么它是 Chrome 主线的关键节点

它把“在 DevTools 面板里看到的证据”连接到了“由程序自动采集和控制的能力”。对于爬虫，CDP 可以帮助确认页面请求、监听响应、读取渲染后的 DOM、捕获 Console 和保存调试证据。

## 核心模型

```text
Client
→ WebSocket / CDP Transport
→ Domain
→ Command / Event
→ Chrome Target（Browser / Page / Worker）
```

- Domain：能力分组，例如 `Network`、`Page`、`Runtime`、`DOM`；
- Command：客户端请求 Chrome 执行动作或返回状态；
- Event：Chrome 主动推送的网络、页面、日志或运行时事件；
- Target：被连接和控制的页面、iframe、Worker 或浏览器对象。

```mermaid
sequenceDiagram
  participant A as Automation Client
  participant T as Chrome Target
  participant N as Network Domain
  participant R as Runtime / DOM Domain
  A->>T: Attach to Page / Worker
  A->>N: Enable Network
  A->>R: Enable Runtime / DOM
  T-->>A: Request / Response Events
  T-->>A: DOM / Console / Runtime Events
  A->>T: Command: Navigate / Evaluate / Capture
```

## 关键术语

| 术语 | 定义 | 与 CDP 的关系 |
| --- | --- | --- |
| `Target` | 可被连接的页面、Worker 或浏览器对象。 | 决定命令和事件的作用范围。 |
| `Domain` | CDP 能力分组，如 Network、Page、Runtime、DOM。 | 需要按需启用和监听。 |
| `Command` | 客户端发给 Chrome 的结构化动作或查询。 | 例如导航、执行脚本或启用 Network。 |
| `Event` | Chrome 主动推送给客户端的状态变化。 | 例如请求、响应、Console 或页面事件。 |
| `Session` | 客户端与 Target 之间的协议连接上下文。 | 用于隔离多个页面或 Worker 的事件。 |
| `Protocol Version` | 浏览器支持的协议定义版本。 | 影响 Domain、Command 和 Event 的可用性。 |

## 关系链

- [[Chrome DevTools]] 是人手观察界面，CDP 是程序化观察和控制层；
- [[Chromium Architecture]] 提供被观察的浏览器和页面执行对象；
- Network Domain 连接 [[HTTP Request]]、[[HTTP Response]] 和 [[Crawl Observability]]；
- DOM/Runtime Domain 连接 [[DOM]]、[[JavaScript Runtime]] 和 [[Chrome Rendering Pipeline]]；
- [[Browser Automation]] 可以封装 CDP，但调试时应保留底层事件证据。

## 爬虫中的典型用途

- 监听 `Network` 请求和响应，定位真实数据接口；
- 等待某个响应或页面状态，而不是固定 sleep；
- 在渲染完成后读取 DOM 或执行页面内 JavaScript；
- 捕获 Console、页面错误、截图、Trace 和性能数据；
- 在问题复现时保存命令、事件和时间线。

## 与浏览器自动化框架的关系

Playwright、Puppeteer 和其他工具可以封装浏览器控制，但学习 CDP 有助于理解封装层下面的事件和边界。封装工具适合日常编排，CDP 适合定位协议层证据和处理框架未直接暴露的能力。

## 常见误区

- CDP 不是“万能绕过器”，它不能替代授权、会话和合规判断；
- 一个事件到达不代表页面业务已经稳定完成，仍需要定义业务级等待条件；
- Chrome DevTools Protocol 的协议版本和可用域可能随浏览器版本变化；
- 只记录最终 DOM 会丢失导致结果的请求、响应和脚本证据。

## 一个最小观察任务

```text
打开 Chrome 页面
→ 连接 CDP
→ 开启 Network / Runtime / Page
→ 记录 Document 与 Fetch/XHR
→ 等待目标响应
→ 保存响应元数据、最终 DOM 和 Console
```

## 进阶入口

- [[Chrome DevTools]]：手工观察面板与协议证据的对应关系；
- [[Browser Automation]]：把 CDP 事件嵌入稳定的导航和提取流程；
- [[HTTP Client]]：比较直接请求和浏览器请求的差异；
- [[Crawl Observability]]：将 CDP 事件变成可检索的采集日志。

## 来源

- Chrome for Developers：[Protocol monitor](https://developer.chrome.com/docs/devtools/protocol-monitor)
- Chrome DevTools：[Chrome DevTools Protocol](https://chromedevtools.github.io/devtools-protocol/)

## 当前掌握状态

- 状态：seed
- 证据：已建立 CDP 的 Client、Target、Domain、Command、Event 模型。
- 下一步：用 CDP 或自动化框架记录一个动态页面的 Network 事件和最终 DOM。
