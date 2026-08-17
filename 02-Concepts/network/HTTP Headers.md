---
type: concept
domain: network
status: seed
level: 2
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases: []
tags: []
related:
  - "[[HTTP]]"
  - "[[HTTP Request]]"
  - "[[HTTP Response]]"
  - "[[Cookie]]"
  - "[[CORS]]"
source_quality: mixed
---

# HTTP Headers

## 一句话解释

HTTP Headers 是 Request 和 Response 中携带的键值元信息，用来描述上下文、格式、缓存、身份状态和处理指示。

## 它解决什么问题

请求和响应除了正文，还需要表达内容类型、来源、缓存策略、认证状态和客户端能力。Headers 提供不把这些信息混进 Body 的标准位置。

## 它在系统中的位置

```text
[[HTTP Request]] Headers
↔ [[HTTP]]
↔ [[HTTP Response]] Headers
```

## 核心机制

Request Headers 和 Response Headers 方向不同。常见边界包括：

- `Content-Type`：消息体格式；
- `Accept`：客户端希望的格式；
- `Authorization` / `Cookie`：身份或状态信息；
- `Cache-Control` / `ETag`：缓存协商；
- `Location`：重定向目标；
- `Set-Cookie`：服务器要求浏览器保存状态；
- CORS Headers：浏览器跨源读取规则。

## 一个最小例子

```http
Content-Type: application/json
Cache-Control: no-store
```

看到 Header 不能只看名称，还要判断它属于请求还是响应，以及它对哪个组件生效。

## 怎么观察到它

在 DevTools Network 中分别展开 Request Headers 和 Response Headers，记录 Header 方向、值、来源和对结果的影响。

## 常见误区

- Header 不是全部请求数据，Body 和 URL 也可能携带重要信息；
- 浏览器自动添加的 Header 不一定能由 JavaScript 任意设置；
- 复制全部 Header 进行爬虫复现，容易掩盖真正必要条件。

## 进阶入口

- Header 合并与重复值；
- Content Negotiation；
- Cache Validator；
- 安全响应头；
- Fetch Metadata 和代理转发头。

## 与已有知识的关系

- [[Cookie]] 通过相关 Headers 参与状态传递；
- [[CORS]] 通过 Response Headers 影响浏览器读取；
- [[HTTP Caching]] 通过 Headers 协商缓存。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| HTTP Headers | HTTP Headers 是 Request 和 Response 中携带的键值元信息，用来描述上下文、格式、缓存、身份状态和处理指示。 | 当前笔记的核心概念 |
| URL | 描述访问方案、目标主机、路径、查询和片段的资源地址。 | 本笔记需要与它区分或建立连接 |
| HTTP Request | 客户端发送给服务端的请求消息。 | 本笔记需要与它区分或建立连接 |
| HTTP Response | 服务端返回的状态码、Headers 和 Body 组成的响应消息。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 协议语义、连接生命周期、编码、缓存、代理和失败分类。 | 判断方案是否可靠 |

## 关系链

[[HTTP]] → [[HTTP Headers]] → [[HTTP Request]]；协议语义、连接生命周期、编码、缓存、代理和失败分类。

## 当前掌握状态

- 状态：seed
- 证据：已建立 Header 的方向和职责边界，尚未记录真实 Header 对照。
- 下一步：从一个请求中挑出三个 Header 并解释其作用。
