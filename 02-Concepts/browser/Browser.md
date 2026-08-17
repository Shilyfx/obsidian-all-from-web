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

## 一句话解释

Browser（浏览器）是运行在用户设备上的 Web 客户端：它读取 URL，通过网络获取资源，再把 HTML、CSS 和 JavaScript 处理成可以交互的页面。

## 视觉摘要

```mermaid
flowchart LR
  A["Browser"] --> B["Web Client\n根据 URL 请求资源"]
  A --> C["Page Runtime\n处理 HTML / CSS / JS 并提供交互"]
```

从 Browser 开始看，两个分支表示它的两个基本角色，而不是两个独立产品。当前只需要记住：它能根据 URL 请求资源，也能把 HTML、CSS 和 JavaScript 组织成可交互页面。更深的浏览器内部架构暂时放到后续阶段。

## 当前学习位置

**Stage 1 — Web Foundation：★ Browser**

### 当前只需要记住

- Browser 是 Web Client；
- Browser 可以根据 URL 发起资源请求；
- Browser 会处理 HTML、CSS 和 JavaScript；
- Browser 提供可交互的页面环境；
- Browser ≠ 网页 ≠ 服务器。

## 它解决什么问题

没有浏览器，用户需要自己处理网络连接、资源下载、页面解析、脚本执行和输入事件。浏览器把这些步骤组织成一个可交互的应用运行环境。

## 它在系统中的位置

```text
Application System
→ Web
→ Browser
→ URL / HTTP / HTML / CSS / JavaScript / DOM
```

浏览器既是 HTTP 的客户端，也是页面代码的运行环境。它不等于服务器，也不等于网页本身。

```mermaid
flowchart LR
  A["URL"] --> B["Navigation"]
  B --> C["HTTP Requests"]
  C --> D["HTML / CSS / JS"]
  D --> E["DOM / CSSOM"]
  E --> F["Runtime + Rendering"]
  F --> G["Pixels / User Interaction"]
  G -. "new actions" .-> C
```

## 核心机制

一次典型导航可以粗略理解为：

```text
输入 URL
→ 解析 URL
→ 建立或复用连接
→ 发送 [[HTTP Request]]
→ 接收 [[HTTP Response]]
→ 解析资源
→ 构建 DOM / CSSOM
→ 执行 JavaScript
→ 绘制页面并响应用户操作
```

这是一条理解路径，不代表浏览器内部所有步骤都严格串行。缓存、并行请求、重定向、Service Worker 和预加载都可能改变实际顺序。

## Navigation 会触发哪些请求

这里的 `Document` 是浏览器 Network 面板中的请求类型，不是指服务器磁盘上一定存在一个 `.html` 文件。它表示一次页面文档导航的响应，通常是 `text/html`，也可能是由后端动态生成的 HTML；iframe 导航也会产生自己的 Document 请求。

```text
Navigation
→ Document Request（通常返回 HTML）
→ HTML Parser 发现外部资源
→ Stylesheet / Script / Image / Font Requests
→ JavaScript 执行
→ Fetch / XHR / WebSocket 等后续通信
```

| Network 类型   | 含义                         | 是否通常来自初始 HTML               |
| ------------ | -------------------------- | --------------------------- |
| Document     | 主页面或 iframe 的文档响应，通常是 HTML | 是页面入口                       |
| Script       | 外部 JavaScript 文件           | HTML 通过 `<script src>` 引用时是 |
| Stylesheet   | 外部 CSS 文件                  | HTML 通过 `<link>` 引用时是       |
| Image / Font | 图片或字体等静态资源                 | 由 HTML、CSS 或脚本发现            |
| Fetch / XHR  | JavaScript 发起的接口或数据请求      | 通常不是初始文档                    |

外部 CSS 和 JavaScript 会产生独立请求；`<style>` 和内联 `<script>` 已经包含在 Document 的 HTML 中，不会因为代码本身再次产生网络请求。单页应用（SPA）常只先请求一个 HTML 外壳，真正的数据随后由 JavaScript 通过 Fetch/XHR 获取，再更新 [[DOM]]。

还要区分两个 `Document`：Network 面板中的 Document 是“文档请求类型”；JavaScript 中的 `document` 是 HTML 解析后存在于内存中的 DOM 文档对象。前者属于网络证据，后者属于运行时对象。

## 关键术语

| 术语                 | 定义                                          | 与 Browser 的关系                             |
| ------------------ | ------------------------------------------- | ----------------------------------------- |
| `Navigation`       | 浏览器从一个文档或 URL 转移到另一个页面上下文的过程。               | 会触发 Document、资源和脚本请求。                     |
| `Renderer`         | 执行页 面解析、脚本和渲染的浏览器执行面。                       | 由 [[Chromium Architecture]] 进一步解释。        |
| [[DOM]]            | HTML 在运行时形成的节点树。                            | 是脚本、Elements 面板和自动化读取的对象。                 |
| `CSSOM`            | CSS 规则形成的样式对象模型。                            | 与 DOM 一起参与 [[Chrome Rendering Pipeline]]。 |
| `Runtime`          | 执行 JavaScript、事件和异步任务的运行环境。                 | 可能修改 DOM 并发起 [[Fetch API]] 请求。            |
| `Resource Request` | 浏览器为文档、脚本、样式、图片和数据发起的请求。                    | 解释为什么一个页面会对应多个 [[HTTP Request]]。          |
| `Document Request` | 页面导航或 iframe 导航获取文档内容的请求，通常返回 HTML，不等于本地文件。 | 是资源请求链的入口，之后可能发现 CSS、JS、图片和接口请求。          |
| `Subresource`      | 文档加载后发现的脚本、样式、图片、字体等依赖资源。                   | 解释为什么一次 Navigation 会产生多个请求。               |

## 关系链

- [[URL]] 启动 Navigation，Navigation 产生 [[HTTP Request]]；
- Document Request 的 [[HTTP Response]] 通常提供 HTML；HTML Parser 再发现 CSS、JavaScript、图片和字体等 Subresource；
- 外部 Script、Stylesheet 与 Image 会产生独立请求，内联代码不会；
- JavaScript 还可能通过 [[Fetch API]] 发起 API 请求，最终更新 [[DOM]]；
- Renderer 通过 DOM、CSSOM 和 Runtime 形成页面；
- [[Chrome DevTools]] 和 [[Chrome DevTools Protocol]] 负责观察这条链；
- [[Browser Automation]] 在合法授权范围内对 Navigation、Page、DOM 和 Network 进行编排。

## 一个最小例子

打开一个网页后，在 DevTools 的 Network 面板中通常可以看到：

- 一个文档请求；
- 后续的 CSS、JavaScript、图片等资源请求；
- 每个请求对应的状态码、Headers 和 Response。

## 怎么观察到它

1. 打开任意普通网页。
2. 打开 Chrome DevTools 的 Network 面板。
3. 刷新页面。
4. 区分 Document、Fetch/XHR、Script、Stylesheet 和 Img 请求。
5. 选中一个请求，分别查看 Headers、Payload、Preview 和 Response。

## 常见误区

- 浏览器不是“把网页文件打开”这么简单，它会继续发起资源请求并执行脚本。
- 地址栏中的 URL 不等于最终请求 URL，重定向、相对路径和脚本请求都可能产生其他 URL。
- 页面上看到的内容不一定全部来自初始 HTML，也可能由 JavaScript 后续生成。

## 进阶入口

- [[Chromium Architecture]]：浏览器进程、Renderer 和服务边界；
- [[Chrome Rendering Pipeline]]：HTML、DOM、脚本如何变成像素；
- [[Chrome DevTools Protocol]]：把观察和控制能力交给程序；
- [[Chrome Site Isolation]]：同源策略之外的浏览器隔离边界；
- [[Chrome Storage]]：Cookie、缓存和页面端状态；
- 页面、扩展和浏览器进程之间的边界。

## 学习资料

- [MDN How browsers work](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/How_browsers_work)：从网络资源、解析到渲染的浏览器整体流程。
- [MDN Overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview)：浏览器作为 HTTP 客户端如何发起请求并组合页面资源。

## 与已有知识的关系

- [[URL]]：浏览器从哪里开始定位资源；
- [[HTTP]]：浏览器如何和服务器交换数据；
- [[HTTP Request]]：浏览器发送什么；
- [[HTTP Response]]：浏览器收到什么。

## Chrome 主线

本仓库把 Chrome 作为浏览器学习的主要实例：先用通用 Browser 模型建立概念，再用 Chromium 的进程、渲染、存储、调试协议和扩展架构解释实际行为。这样学习结果可以迁移到其他浏览器，但不会停留在抽象定义。

## 我的实验

- 第一次 DevTools Network 观察实验：待执行。

## 我的实际使用

- 待接入 Web-Lab。

## 我的未解决问题

- [ ] 一个页面首次加载时，哪些请求是浏览器自动发出的？
- [ ] 页面显示出来的内容，哪些来自初始 HTML，哪些来自 JavaScript？
- [ ] 目标页面的数据是在 Document 响应中，还是在后续 Fetch/XHR 或 WebSocket 中？

## 当前掌握状态

- 状态：seed
- 证据：已建立基础笔记，尚未记录用户对真实页面的观察结果。
- 下一步：完成一次 Network 观察后，根据用户解释提升为 understood 或 verified。
