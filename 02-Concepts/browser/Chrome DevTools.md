---
type: concept
domain: browser
status: seed
level: 2
created: 2026-08-17
updated: 2026-08-18
learning_state: reference
aliases:
  - Chrome 开发者工具
tags: []
related:
  - "[[Browser]]"
  - "[[HTTP Request]]"
  - "[[HTTP Response]]"
  - "[[DOM]]"
  - "[[JavaScript Runtime]]"
  - "[[Chrome DevTools Protocol]]"
  - "[[Chrome Rendering Pipeline]]"
  - "[[Chrome Storage]]"
source_quality: mixed
---

# Chrome DevTools

## 一句话解释

Chrome DevTools 是观察浏览器页面、网络、JavaScript、DOM 和存储状态的证据工具。

## 它解决什么问题

只看页面表象，无法知道数据来自哪里、请求是否成功、脚本改了什么。DevTools 把浏览器内部可观察状态暴露出来。

## 它在系统中的位置

```text
Browser
→ DevTools
→ Network / Elements / Console / Application / Sources
→ 可验证证据
```

## 核心机制

- Network：Request、Response、Headers、Payload、Timing；
- Elements：最终 DOM、样式和 DOM Breakpoint；
- Console：执行 JavaScript、查看错误和对象；
- Application：Cookie、Storage、Service Worker；
- Sources：断点、调用栈、脚本源代码。

DevTools 不是孤立的界面。它通过 [[Chrome DevTools Protocol]] 与 Chrome 的 Page、Network、Runtime、DOM 等域交互，所以 Network 里看到的请求、Elements 里看到的 DOM 和 Console 里的运行时错误可以被程序记录并关联。

## 一个最小例子

刷新页面后，在 Network 里找到 Document 请求，再找到一个 Fetch/XHR 请求，比较它们的 URL、Method、Status、Response 和 Initiator。

## 用 Network 区分 Document、资源和脚本

一次 Navigation 通常从 `Document` 开始：它是页面或 iframe 的文档响应，通常返回 HTML。随后 Network 面板可能出现 `Script`、`Stylesheet`、`Image`、`Font` 等资源请求；JavaScript 执行后，还可能出现 `Fetch/XHR` 或 `WebSocket` 请求。

排查页面数据来源时，可以按这个顺序观察：

1. 先打开 `Document`，在 Response 中确认初始 HTML 是否已经包含目标数据；
2. 查看 `Initiator`，判断 CSS、Script 或 Fetch 请求由 HTML Parser、脚本还是其他资源触发；
3. 检查 `Script` 请求和 Console，确认脚本是否在运行时修改 [[DOM]]；
4. 检查 `Fetch/XHR` 的 Response，确认业务数据是否来自 API；
5. 对单页应用分别记录“HTML 外壳”和“后续数据请求”，不要把它们混成一个文件。

Network 中的 `Document` 也不要和 JavaScript 的 `document` 对象混淆：前者是请求类型，后者是浏览器内存中的 DOM 文档。

## 怎么观察到它

按“先观察后猜测”的顺序记录：时间、请求名称、状态码、关键 Header、Response 和触发者。

## 常见误区

- Network 面板显示的是浏览器实际看到的请求，不是后端源码。
- Elements 显示的是当前 DOM，不一定等于初始 HTML。
- Console 中手动执行的代码不一定代表页面原本的执行路径。

## 进阶入口

- [[Chrome DevTools Protocol]]：从手工面板进入程序化观察；
- [[Chrome Rendering Pipeline]]：用 Performance 解释加载、布局和绘制；
- [[Chrome Storage]]：在 Application 面板核对页面状态；
- Preserve Log 与 Disable Cache；
- Initiator / Call Stack；
- HAR 导出；
- Performance、Coverage 与 Memory；
- Service Worker、Cache Storage 与离线调试。

## 与已有知识的关系

- [[Browser]] 是被观察的运行环境；
- [[HTTP Request]] / [[HTTP Response]] 是 Network 的核心对象；
- [[DOM]] 和 [[JavaScript Runtime]] 对应 Elements 与 Sources。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| Chrome DevTools | Chrome DevTools 是观察浏览器页面、网络、JavaScript、DOM 和存储状态的证据工具。 | 当前笔记的核心概念 |
| DOM | 浏览器根据 HTML 解析出的运行时文档树。 | 本笔记需要与它区分或建立连接 |
| Renderer | 执行页面代码并生成页面显示结果的渲染环境。 | 本笔记需要与它区分或建立连接 |
| DevTools | 观察 Network、DOM、Console 和性能证据的调试工具。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 运行时状态、页面生命周期、进程隔离、可观测性和资源消耗。 | 判断方案是否可靠 |

## 关系链

[[Browser]] → [[Chrome DevTools]] → [[HTTP Request]]；运行时状态、页面生命周期、进程隔离、可观测性和资源消耗。

## 当前掌握状态

- 状态：seed
- 证据：已建立面板与证据类型映射，尚未记录用户一次完整观察。
- 下一步：完成一次 Document 与 Fetch/XHR 对照。
