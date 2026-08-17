---
type: concept
domain: network
status: seed
level: 2
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - HTTP 缓存
tags: []
related:
  - "[[HTTP]]"
  - "[[HTTP Request]]"
  - "[[HTTP Response]]"
  - "[[HTTP Headers]]"
  - "[[Browser]]"
source_quality: mixed
---

# HTTP Caching

## 一句话解释

HTTP Caching 是客户端或中间节点根据缓存规则复用已有响应，减少重复传输和服务器处理的机制。

## 它解决什么问题

静态资源和部分 API 响应会被重复请求。缓存可以降低延迟和带宽，但必须解决“什么时候旧数据仍可用、什么时候需要重新验证”。

## 它在系统中的位置

```text
Client Cache
→ Cache Decision
→ [[HTTP Request]] / Conditional Request
→ [[HTTP Response]]
```

## 核心机制

`Cache-Control` 决定可缓存性和新鲜时间；`ETag` / `Last-Modified` 支持条件请求。缓存命中可能直接返回本地结果，验证命中则可能得到 `304 Not Modified`。

## 一个最小例子

```http
Cache-Control: max-age=60
ETag: "v1"
```

第一次响应后，后续请求可能复用缓存，或带 `If-None-Match` 请求服务器确认版本。

## 怎么观察到它

- DevTools Network 查看 Size、Status、Response Headers；
- 勾选或取消 Disable Cache 比较结果；
- 查看 200、304 和 memory/disk cache 的区别。

## 常见误区

- 刷新页面不一定绕过所有缓存；
- 缓存命中不是服务器重新返回了同一 Body；
- `no-cache` 通常表示需要验证，不一定等于完全不存储。

## 进阶入口

- CDN 与 Cache Key；
- Vary；
- stale-while-revalidate；
- 缓存污染和失效策略；
- API 缓存与用户私有数据隔离。

## 与已有知识的关系

- [[HTTP Headers]] 承载缓存策略；
- [[Browser]] 维护客户端缓存；
- [[HTTP Request]] / [[HTTP Response]] 展示缓存协商。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| HTTP Caching | HTTP Caching 是客户端或中间节点根据缓存规则复用已有响应，减少重复传输和服务器处理的机制。 | 当前笔记的核心概念 |
| URL | 描述访问方案、目标主机、路径、查询和片段的资源地址。 | 本笔记需要与它区分或建立连接 |
| HTTP Request | 客户端发送给服务端的请求消息。 | 本笔记需要与它区分或建立连接 |
| HTTP Response | 服务端返回的状态码、Headers 和 Body 组成的响应消息。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 协议语义、连接生命周期、编码、缓存、代理和失败分类。 | 判断方案是否可靠 |

## 关系链

[[HTTP]] → [[HTTP Caching]] → [[HTTP Request]]；协议语义、连接生命周期、编码、缓存、代理和失败分类。

## 当前掌握状态

- 状态：seed
- 证据：已建立缓存与请求复用的机制，尚未记录 200/304 对照。
- 下一步：观察一次缓存命中和一次重新验证。
