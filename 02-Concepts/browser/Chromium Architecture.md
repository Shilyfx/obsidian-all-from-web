---
type: concept
domain: browser
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - Chromium 架构
  - Chrome 多进程架构
tags: []
related:
  - "[[Browser]]"
  - "[[Chrome Rendering Pipeline]]"
  - "[[Chrome Site Isolation]]"
  - "[[Chrome DevTools Protocol]]"
  - "[[Browser Automation]]"
source_quality: authoritative
---

# Chromium Architecture

## 一句话解释

Chromium Architecture 是理解 Chrome 如何把浏览器、页面、网络和存储拆分为多个协作进程与服务的入口。

## 为什么它是爬虫和自动化的基础

爬虫遇到动态渲染、跨站 iframe、页面崩溃、浏览器资源占用或调试协议时，问题通常已经超出“发一个 HTTP 请求”的范围。此时需要知道：哪个组件负责导航，哪个进程执行页面 JavaScript，哪个边界决定数据是否可见。

## 核心结构

```text
Chrome Browser Process
├─ Navigation / Tabs / Permissions
├─ Renderer Process
│  ├─ Blink
│  └─ V8 JavaScript Runtime
├─ Network Service
├─ Storage Service
└─ GPU / Utility Processes
```

实际进程数量和服务拆分会随版本、平台和启动参数变化。这里的重点不是背进程名称，而是建立“浏览器控制面”和“页面执行面”的边界。

## 关键术语

| 术语 | 定义 | 架构位置 |
| --- | --- | --- |
| `Browser Process` | 管理窗口、导航、权限和浏览器级协调的控制面。 | 负责协调，不等于页面 JavaScript 执行。 |
| `Renderer Process` | 执行页面解析、脚本、DOM 和渲染的进程。 | 承载 [[Chrome Rendering Pipeline]]。 |
| `Blink` | Chromium 中负责 Web 页面解析、布局和渲染的引擎组件。 | 连接 HTML/CSS/DOM 与像素。 |
| `V8` | 执行 JavaScript 的引擎。 | 连接 [[JavaScript Runtime]]、DOM 修改和异步请求。 |
| `Network Service` | 处理网络请求、响应和相关网络能力的服务边界。 | 是 Browser、HTTP 和 CDP 观测的交汇点。 |
| `Service Boundary` | 组件之间通过消息或接口协作而不是直接共享全部内部状态的边界。 | 影响调试、故障定位和并发资源。 |

## 关系链

- [[Browser]] 提供用户可见的整体客户端；
- Chromium Architecture 解释 Browser Process、Renderer、Network Service 和 Storage Service 的职责分工；
- Renderer 负责 [[Chrome Rendering Pipeline]]，其中 JavaScript 由 [[JavaScript Runtime]] 执行；
- [[Chrome DevTools Protocol]] 跨过这些边界提供程序化观察入口；
- [[Chrome Site Isolation]] 进一步解释不同站点之间的安全隔离。

## 与爬虫的关系

- 直接 HTTP 客户端主要处理请求和响应，不会完整执行页面脚本；
- 浏览器自动化需要启动和控制 Chromium，并管理 Page、Context、Cookie 和等待条件；
- 一个页面崩溃或渲染异常，不一定意味着目标服务器失败；
- 并发浏览器任务的瓶颈可能来自 Renderer、内存、文件描述符或 GPU，而不是网络带宽。

## 怎么观察到它

1. 在 Chrome 中打开 `chrome://process-internals` 或系统进程查看器。
2. 在 DevTools 的 Performance、Network 和 Application 面板观察页面行为。
3. 用自动化框架记录页面、上下文、请求和浏览器进程的对应关系。
4. 对比“HTTP 客户端成功但浏览器页面失败”和“浏览器成功但解析失败”两类故障。

## 常见误区

- “浏览器进程”不等于所有页面都在同一个进程中运行；
- 浏览器自动化稳定，不代表可以无限提高并发；
- Renderer 中拿到的 DOM 不能直接推断服务器返回的原始 HTML；
- 进程拆分是实现细节，不能把某个版本的进程列表当成永久 API。

## 进阶入口

- [[Chrome Site Isolation]]：站点之间的安全边界；
- [[Chrome Rendering Pipeline]]：从文档到像素的执行路径；
- [[Chrome DevTools Protocol]]：程序化观察和控制 Chrome；
- [[Chrome Storage]]：Cookie、缓存、Local Storage 和 IndexedDB 的位置差异；
- [[Browser Automation]]：把架构知识转为可复现的采集流程。

## 来源

- Chromium：[Multi-process Architecture](https://www.chromium.org/developers/design-documents/multi-process-architecture/)

## 当前掌握状态

- 状态：seed
- 证据：已建立浏览器控制面、页面执行面和服务边界。
- 下一步：用一个动态页面记录导航、Renderer、Network 和 DOM 结果之间的对应关系。
