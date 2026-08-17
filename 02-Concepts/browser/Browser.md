---
type: concept
domain: browser
status: seed
level: 2
created: 2026-08-17
updated: 2026-08-18
aliases: []
tags: []
track: web-foundation
stage: 1
learning_state: current
primary_parent: null
prerequisites: []
next:
  - "[[URL]]"
related:
  - "[[URL]]"
  - "[[HTTP]]"
  - "[[DOM]]"
  - "[[Chrome DevTools]]"
source_quality: mixed
---

# Browser

## Core

### 一句话解释

Browser（浏览器）同时扮演两个角色：它是根据 URL 获取资源的 Web Client，也是执行页面代码并管理可交互文档的 Page Runtime。

### 先回答一个问题：浏览器到底做了什么？

```mermaid
flowchart LR
  A["Browser"] --> B["Web Client"]
  B --> C["URL / HTTP"]
  C --> D["Document / Resources"]
  A --> E["Page Runtime"]
  E --> F["DOM / JavaScript"]
  F --> G["User Interaction"]
```

上面的两条分支不是两个产品：左侧负责取得文档和资源，右侧负责把 HTML、CSS、JavaScript 组织成运行中的页面。一次导航通常从 URL 开始，但页面显示出来后还可能继续产生脚本、样式、图片和 Fetch/XHR 请求。

### 当前只需要记住

- Browser 不是网页文件，也不是服务器；
- Browser 是 HTTP 的常见客户端；
- Browser 的 `Document` 请求通常返回 HTML 文档，不等于磁盘上的 `.html` 文件；
- 外部 CSS、JavaScript、图片和字体通常会产生独立资源请求；
- JavaScript 可以在文档到达后继续请求数据并修改 [[DOM]]。

### 最小观察

在 Chrome 中打开 DevTools → Network，刷新页面，先只区分 `Document`、`Script`、`Stylesheet` 和 `Fetch/XHR`。选中 `Document` 查看它的 Response，再选中后续 Fetch/XHR 比较两者的 URL、Headers 和 Body。

## Later

<details>
<summary>Later：Navigation、资源发现与 Chrome 内部边界</summary>

### 浏览器在系统中的位置

```text
Application System
→ Web
→ Browser
→ URL / HTTP / HTML / CSS / JavaScript / DOM
```

浏览器既是 HTTP 客户端，也是页面代码的运行环境。它会解析响应、发现依赖资源、执行脚本、构建运行时结构并响应用户输入；这些步骤会并行、缓存或被重定向影响，不应理解成严格的一条串行流水线。

### 一次典型 Navigation

```text
输入 URL
→ 解析 URL
→ 建立或复用连接
→ 发送 [[HTTP Request]]
→ 接收 [[HTTP Response]]
→ 解析 HTML
→ 构建 DOM / CSSOM
→ 执行 JavaScript
→ 绘制页面并响应操作
```

Navigation 不是“打开一个文件”。Network 面板中的 `Document` 表示页面或 iframe 的文档请求，响应通常是 `text/html`，也可能由后端动态生成；JavaScript 中的 `document` 则是 HTML 解析后存在于内存中的 DOM 文档对象。

### Navigation 会产生哪些请求

```text
Navigation
→ Document（通常返回 HTML）
→ HTML Parser 发现外部资源
→ Stylesheet / Script / Image / Font
→ JavaScript 执行
→ Fetch / XHR / WebSocket 等后续通信
```

| Network 类型 | 含义 | 常见来源 |
| --- | --- | --- |
| Document | 主页面或 iframe 的文档响应 | 地址栏导航或 iframe 导航 |
| Script | 外部 JavaScript 文件 | `<script src>` |
| Stylesheet | 外部 CSS 文件 | `<link rel="stylesheet">` |
| Image / Font | 图片、字体等资源 | HTML、CSS 或脚本 |
| Fetch / XHR | JavaScript 发起的数据请求 | 页面初始化或用户操作 |

内联 `<script>`、`<style>` 已经包含在 Document 的 HTML 中，不会因为代码本身再次产生一个外部脚本或样式请求。SPA 可能先返回 HTML 外壳，再由 JavaScript 通过 Fetch/XHR 获取业务数据并更新 DOM。

### Chrome 主线

本仓库以 Chrome 作为浏览器的主要实例：先用通用 Browser 模型建立可迁移的概念，再用 Chromium 进程、渲染、存储和调试协议解释实际行为。

- [[Chromium Architecture]]：浏览器进程、Renderer 和服务边界；
- [[Chrome Rendering Pipeline]]：DOM、CSSOM 如何走向像素；
- [[Chrome DevTools Protocol]]：把观察和控制能力交给程序；
- [[Chrome Site Isolation]]：浏览器隔离边界；
- [[Chrome Storage]]：浏览器状态、缓存和页面端存储。

### 与爬虫和自动化的关系

- HTTP 客户端拿到的是 Response；浏览器还会继续解析、执行和请求；
- 如果数据已在 Document Body，解析 HTML 可能足够；
- 如果数据由 JavaScript 通过 Fetch/XHR 获取，应先定位真实接口，再判断是否需要 [[HTTP Client]] 或 [[Browser Automation]]；
- 自动化可以观察和操作页面，但不能把“DOM 出现”直接等同于“数据已经稳定”。

### 当前待观察问题

- [ ] 首次加载时哪些请求属于浏览器自动发现的资源？
- [ ] 页面可见内容哪些来自初始 HTML，哪些来自 JavaScript？
- [ ] 目标数据是在 Document Response，还是后续 Fetch/XHR 或 WebSocket 中？

</details>

## Reference

<details>
<summary>Reference：术语、关系与资料</summary>

### 关键术语

| 术语 | 精确定义 | 与 Browser 的关系 |
| --- | --- | --- |
| Navigation | 从一个页面上下文转移到另一个文档或 URL 的过程。 | 可能触发 Document 和后续资源请求。 |
| Document Request | 获取页面或 iframe 文档内容的请求，通常返回 HTML。 | 是资源请求链的入口，不等于本地文件。 |
| Resource Request | 为文档、脚本、样式、图片或数据发起的请求。 | 解释一次页面访问为何有多个 Network 条目。 |
| DOM | HTML 在运行时形成的节点树。 | 是脚本、Elements 面板和自动化读取的对象。 |
| Page Runtime | 执行 JavaScript、事件和 Web API 的页面运行环境。 | 可以修改 DOM 或发起 [[Fetch API]]。 |

### 关系链

[[URL]] → Navigation → [[HTTP Request]] → Document / Subresource → [[HTTP Response]] → [[HTML]] → [[DOM]] → [[JavaScript Runtime]] → [[Fetch API]]

观察入口是 [[Chrome DevTools]]；Chrome 的具体实现入口是 Chromium、Rendering Pipeline 和 DevTools Protocol。关系表示系统位置，不表示当前学习顺序；当前唯一学习焦点仍是 Browser。

### 学习资料

- [MDN How browsers work](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/How_browsers_work)：网络资源、解析与渲染的整体流程。
- [MDN Overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview)：浏览器作为 HTTP 客户端如何发起请求。

### 学习记录

- 状态：seed
- 证据：已建立基础笔记，尚无用户对真实页面的观察结果。
- 下一步：完成一次 Network 观察，用自己的话区分 Document、资源请求和 Fetch/XHR。

</details>
