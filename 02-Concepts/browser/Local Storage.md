---
type: concept
domain: browser
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - LocalStorage
  - 本地存储
tags: []
related:
  - "[[Chrome Storage]]"
  - "[[Same-Origin Policy]]"
  - "[[JavaScript Runtime]]"
  - "[[Crawler]]"
  - "[[Browser Automation]]"
source_quality: mixed
---

# Local Storage

## 一句话解释

Local Storage 是按 Origin 隔离的浏览器端键值存储，页面脚本可以同步读取和写入，但数据不会自动作为 HTTP Header 发送。

## 对爬虫的意义

筛选条件、分页游标、功能开关或某些客户端状态可能只保存在 Local Storage。直接请求接口时，这些值不会自动出现；使用 Chrome 自动化时，则可能随着 Browser Context 一起存在。

## 怎么观察到它

- DevTools Application → Local Storage；
- Console 使用 `localStorage.getItem()` 对照页面行为；
- 清理站点数据后重新加载，观察请求和 DOM 是否变化；
- 记录 key 名和数据类型，不记录真实 Token 或个人数据。

## 常见误区

- Local Storage 不是 Cookie，也不会自动随请求发送；
- Origin 改变后通常不能直接读取原值；
- 同步 API 可能阻塞页面主线程；
- 只复制 Local Storage 仍可能缺少 Cookie、IndexedDB 或服务器会话。

## 进阶入口

- [[Chrome Storage]]：与 Cookie、Cache、IndexedDB 的总览对照；
- [[IndexedDB]]：更适合结构化数据的页面存储；
- [[Same-Origin Policy]]：访问边界；
- [[Browser Automation]]：可复现上下文和状态。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| Local Storage | Local Storage 是按 Origin 隔离的浏览器端键值存储，页面脚本可以同步读取和写入，但数据不会自动作为 HTTP Header 发送。 | 当前笔记的核心概念 |
| DOM | 浏览器根据 HTML 解析出的运行时文档树。 | 本笔记需要与它区分或建立连接 |
| Renderer | 执行页面代码并生成页面显示结果的渲染环境。 | 本笔记需要与它区分或建立连接 |
| DevTools | 观察 Network、DOM、Console 和性能证据的调试工具。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 运行时状态、页面生命周期、进程隔离、可观测性和资源消耗。 | 判断方案是否可靠 |

## 关系链

[[Chrome Storage]] → [[Local Storage]] → [[Same-Origin Policy]]；运行时状态、页面生命周期、进程隔离、可观测性和资源消耗。

## 当前掌握状态

- 状态：seed
- 证据：已区分页面端键值状态和自动发送的请求状态。
- 下一步：对一个本地页面记录 Local Storage 改变前后的请求和 DOM 差异。
