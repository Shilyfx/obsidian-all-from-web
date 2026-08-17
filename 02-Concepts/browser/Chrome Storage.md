---
type: concept
domain: browser
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - Chrome 存储
  - 浏览器端状态
tags: []
related:
  - "[[Browser]]"
  - "[[Cookie]]"
  - "[[Session]]"
  - "[[HTTP Caching]]"
  - "[[Chrome Site Isolation]]"
  - "[[Chrome DevTools]]"
  - "[[Crawler]]"
source_quality: mixed
---

# Chrome Storage

## 一句话解释

Chrome Storage 是页面、浏览器和扩展用于保存状态的总称；不同存储机制的生命周期、访问边界、容量和发送方式不同。

## 先建立分类

| 机制 | 主要用途 | 是否自动随 HTTP 请求发送 |
| --- | --- | --- |
| Cookie | 会话、偏好、服务器识别 | 在满足域、路径和安全条件时发送 |
| HTTP Cache | 复用资源响应 | 由浏览器缓存策略决定 |
| Local Storage | 页面侧键值状态 | 不自动作为请求 Header 发送 |
| IndexedDB | 较复杂的页面端结构化数据 | 不自动作为请求发送 |
| Extension Storage | 扩展配置和状态 | 由扩展 API 和权限决定 |

这里先建立边界；具体机制、配额、事务和一致性再分别展开。

## 对爬虫的价值

当一个页面需要登录态、筛选条件、已加载游标或本地配置时，只抓初始 HTML 可能无法复现结果。采集前应判断状态来自 Cookie、响应缓存、页面存储、扩展存储还是服务器接口。

## 怎么观察到它

- DevTools Application 面板查看 Cookies、Local Storage、IndexedDB、Cache Storage；
- Network 查看 Request Headers、Response Headers 和 `Set-Cookie`；
- 清空站点数据后重新加载，观察哪些请求和页面状态发生变化；
- 对比同一 URL 的“新上下文”和“已有上下文”结果。

## 常见误区

- Cookie 不是所有浏览器状态的总称；
- 复制 Cookie 可能带来会话泄露风险，实验记录不得保存真实敏感值；
- Local Storage 中存在 token，不代表服务器会自动收到它；
- 清理缓存不一定清理 Cookie、IndexedDB 或 Service Worker 状态。

## 进阶入口

- [[Cookie]] / [[Session]]：服务器会话与浏览器状态；
- [[HTTP Caching]]：缓存如何改变请求和响应；
- [[Chrome Site Isolation]]：站点和执行上下文边界；
- [[Chrome Extension Architecture]]：扩展状态与页面状态如何通信；
- [[Browser Automation]]：为每个任务建立可复现的 Browser Context。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| Chrome Storage | Chrome Storage 是页面、浏览器和扩展用于保存状态的总称；不同存储机制的生命周期、访问边界、容量和发送方式不同。 | 当前笔记的核心概念 |
| DOM | 浏览器根据 HTML 解析出的运行时文档树。 | 本笔记需要与它区分或建立连接 |
| Renderer | 执行页面代码并生成页面显示结果的渲染环境。 | 本笔记需要与它区分或建立连接 |
| DevTools | 观察 Network、DOM、Console 和性能证据的调试工具。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 运行时状态、页面生命周期、进程隔离、可观测性和资源消耗。 | 判断方案是否可靠 |

## 关系链

[[Browser]] → [[Chrome Storage]] → [[Cookie]]；运行时状态、页面生命周期、进程隔离、可观测性和资源消耗。

## 当前掌握状态

- 状态：seed
- 证据：已建立 Cookie、Cache、Local Storage、IndexedDB 和扩展存储的初步边界。
- 下一步：用一个登录页面做“清理站点数据—重新登录—复现请求”的状态实验。
