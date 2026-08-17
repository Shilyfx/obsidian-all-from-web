---
type: concept
domain: browser
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - IndexedDB
  - 浏览器结构化存储
tags: []
related:
  - "[[Chrome Storage]]"
  - "[[Local Storage]]"
  - "[[Same-Origin Policy]]"
  - "[[Data Pipeline]]"
  - "[[Browser Automation]]"
source_quality: mixed
---

# IndexedDB

## 一句话解释

IndexedDB 是浏览器提供的按 Origin 隔离的异步结构化数据存储，支持对象仓库、索引和事务。

## 为什么爬虫会遇到它

离线应用、复杂前端和渐进式 Web 应用可能把数据、缓存结果或同步队列放在 IndexedDB，而不是 HTML 或 Local Storage。此时必须先判断数据是否最终来自网络，还是已经在本地数据库中缓存。

## 怎么观察到它

- DevTools Application → IndexedDB；
- 观察数据库、Object Store、Key 和索引；
- 清空站点数据后比较首次加载与再次加载；
- 用页面运行时和 Network 对照数据写入、读取和更新时机。

## 常见误区

- IndexedDB 中有数据不代表服务器当前有同样数据；
- 读到本地缓存不等于完成一次有效采集；
- 事务边界和版本升级会影响结果；
- 自动化上下文销毁可能同时销毁或隔离对应的站点状态。

## 进阶入口

- [[Local Storage]]：简单键值存储对照；
- [[Chrome Storage]]：浏览器状态总览；
- [[Data Pipeline]]：本地缓存数据进入采集管道前的来源标记；
- [[Browser Automation]]：管理持久化和临时 Browser Context。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| IndexedDB | IndexedDB 是浏览器提供的按 Origin 隔离的异步结构化数据存储，支持对象仓库、索引和事务。 | 当前笔记的核心概念 |
| DOM | 浏览器根据 HTML 解析出的运行时文档树。 | 本笔记需要与它区分或建立连接 |
| Renderer | 执行页面代码并生成页面显示结果的渲染环境。 | 本笔记需要与它区分或建立连接 |
| DevTools | 观察 Network、DOM、Console 和性能证据的调试工具。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 运行时状态、页面生命周期、进程隔离、可观测性和资源消耗。 | 判断方案是否可靠 |

## 关系链

[[Chrome Storage]] → [[IndexedDB]] → [[Local Storage]]；运行时状态、页面生命周期、进程隔离、可观测性和资源消耗。

## 当前掌握状态

- 状态：seed
- 证据：已建立 IndexedDB、Origin、事务和离线缓存的关系。
- 下一步：制作一个本地页面，观察 IndexedDB 写入与网络请求的先后关系。
