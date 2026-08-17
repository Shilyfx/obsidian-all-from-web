---
type: concept
domain: network
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - WebSocket
  - 双向实时通信
tags: []
related:
  - "[[HTTP]]"
  - "[[HTTPS]]"
  - "[[Browser]]"
  - "[[Chrome DevTools]]"
  - "[[Browser Automation]]"
  - "[[Crawl Observability]]"
source_quality: mixed
---

# WebSocket

## 一句话解释

WebSocket 在 HTTP 握手后建立持久的双向通信通道，使浏览器和服务器可以持续推送消息，而不必为每条消息重新建立普通请求。

## 核心流程

```text
HTTP Upgrade Handshake
→ WebSocket Connection
→ Client ↔ Server Frames
→ Close / Reconnect
```

连接建立只是第一步，还需要处理心跳、断线、重连、顺序、背压、鉴权和消息 Schema。

## 对爬虫的意义

实时页面的数据可能不在普通 Fetch/XHR 响应中，而是通过 WebSocket 持续推送。此时应先在 Chrome DevTools Network 的 WS 过滤器中确认消息，再判断是否有公开 API 或合法的客户端协议可供采集。

## 常见误区

- WebSocket 是连接通道，不自动定义业务消息格式；
- 连接成功不代表订阅成功或有权限收到目标数据；
- 断线重连可能造成重复事件；
- 不能只抓初始 HTTP 页面来推断实时状态。

## 进阶入口

- [[Chrome DevTools Protocol]]：观察 WebSocket 生命周期和消息事件；
- [[Browser Automation]]：等待连接、订阅和稳定消息；
- [[Crawl Observability]]：记录连接时长、重连和消息计数；
- [[Authentication]]：连接建立和订阅通常需要身份上下文。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| WebSocket | WebSocket 在 HTTP 握手后建立持久的双向通信通道，使浏览器和服务器可以持续推送消息，而不必为每条消息重新建立普通请求。 | 当前笔记的核心概念 |
| URL | 描述访问方案、目标主机、路径、查询和片段的资源地址。 | 本笔记需要与它区分或建立连接 |
| HTTP Request | 客户端发送给服务端的请求消息。 | 本笔记需要与它区分或建立连接 |
| HTTP Response | 服务端返回的状态码、Headers 和 Body 组成的响应消息。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 协议语义、连接生命周期、编码、缓存、代理和失败分类。 | 判断方案是否可靠 |

## 关系链

[[HTTP]] → [[WebSocket]] → [[HTTPS]]；协议语义、连接生命周期、编码、缓存、代理和失败分类。

## 当前掌握状态

- 状态：seed
- 证据：已建立 HTTP Upgrade、持久连接、消息帧和重连模型。
- 下一步：在本地服务中记录一次连接、心跳、消息和关闭流程。
