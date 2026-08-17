---
type: concept
domain: network
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - SSE
  - 服务器推送事件
tags: []
related:
  - "[[HTTP Response]]"
  - "[[Browser]]"
  - "[[WebSocket]]"
  - "[[Chrome DevTools]]"
  - "[[Browser Automation]]"
source_quality: mixed
---

# Server-Sent Events

## 一句话解释

Server-Sent Events（SSE）使用一个长期存在的 HTTP 响应，让服务器向浏览器单向推送事件。

## 与 WebSocket 的区别

| 维度 | SSE | WebSocket |
| --- | --- | --- |
| 方向 | 服务器 → 客户端 | 双向 |
| 基础模型 | 长连接 HTTP Response | Upgrade 后的双向连接 |
| 浏览器接口 | EventSource | WebSocket |
| 适合 | 通知、日志、进度、流式更新 | 交互式实时协议 |

## 对爬虫的意义

页面的进度、状态或增量数据可能通过 SSE 到达。采集程序需要处理长连接、事件边界、断线重连和事件去重，而不能把响应当成一次普通 JSON 下载。

## 怎么观察到它

- DevTools Network 过滤 `EventStream`；
- 记录连接开始、事件类型、事件 ID 和最后一条消息；
- 重载页面并观察浏览器是否使用 `Last-Event-ID` 或重新订阅；
- 对照最终 DOM 与事件流中的数据。

## 进阶入口

- [[WebSocket]]：选择双向协议时的对照；
- [[HTTP Response]]：长期响应的 Header 和生命周期；
- [[Browser Automation]]：等待事件而不是等待固定时间；
- [[Crawl Observability]]：连接、事件、重连和空结果指标。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| Server-Sent Events | Server-Sent Events（SSE）使用一个长期存在的 HTTP 响应，让服务器向浏览器单向推送事件。 | 当前笔记的核心概念 |
| URL | 描述访问方案、目标主机、路径、查询和片段的资源地址。 | 本笔记需要与它区分或建立连接 |
| HTTP Request | 客户端发送给服务端的请求消息。 | 本笔记需要与它区分或建立连接 |
| HTTP Response | 服务端返回的状态码、Headers 和 Body 组成的响应消息。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 协议语义、连接生命周期、编码、缓存、代理和失败分类。 | 判断方案是否可靠 |

## 关系链

[[HTTP Response]] → [[Server-Sent Events]] → [[Browser]]；协议语义、连接生命周期、编码、缓存、代理和失败分类。

## 当前掌握状态

- 状态：seed
- 证据：已建立 SSE 与普通 Response、WebSocket 的边界。
- 下一步：在本地服务中实现一个带事件 ID 和断线重连的进度流。
