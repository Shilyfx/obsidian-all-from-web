---
type: concept
domain: network
status: seed
level: 2
created: 2026-08-17
updated: 2026-08-18
aliases:
  - HTTP 请求
tags: []
track: web-foundation
stage: 1
learning_state: current
primary_parent: "[[HTTP]]"
prerequisites:
  - "[[URL]]"
next:
  - "[[HTTP Response]]"
related:
  - "[[HTTP]]"
  - "[[Browser]]"
  - "[[HTTP Headers]]"
  - "[[Fetch API]]"
source_quality: mixed
---

# HTTP Request

## 一句话解释

HTTP Request（HTTP 请求）是客户端发给服务器的一条消息，用来表达“我要访问什么资源”以及“我附带了什么信息”。

## 视觉摘要

```mermaid
sequenceDiagram
  participant C as Client
  participant S as Server
  C->>S: Method + URL + Headers + Body
```

从 Client 发出的这一条消息开始看，箭头表示请求发送到 Server。当前只需要掌握 Method、URL、Headers、Body 四个组成部分；响应内容放到下一篇 [[HTTP Response]]。

## 它解决什么问题

客户端需要把目标资源、操作意图、上下文和可选数据传给服务器。Request 提供了这种标准化表达。

## 它在系统中的位置

```text
[[Browser]] / Client
→ HTTP Request
→ [[HTTP]]
→ Server
```

## 核心机制

一个请求通常可以拆成：

```text
Method + URL + Headers + Body（可选）
```

- Method：如 GET、POST、PUT、PATCH、DELETE；
- URL：请求目标；
- Headers：上下文和元信息，如 `Accept`、`Content-Type`、`Cookie`；
- Body：发送给服务器的数据，常见于 POST 或 PUT。

请求是否成功，要结合服务器返回的 [[HTTP Response]] 判断。

## Navigation 中的请求类型

浏览器导航时，Network 面板中的 `Document` 通常表示页面或 iframe 的入口文档请求，返回的多半是 HTML。它不是“本地文件请求”，也不表示 JS 或 CSS；JS、CSS、图片和字体通常属于后续 Subresource 请求。

```text
Document（HTML）
→ Script / Stylesheet / Image / Font
→ JavaScript 执行
→ Fetch / XHR / WebSocket
```

因此，分析一个页面时不能只看 Document：初始 HTML 可能只是 SPA 外壳，业务数据可能在后续 Fetch/XHR 响应中。外部 `<script src>` 和 `<link rel="stylesheet">` 会产生独立 Request，内联 `<script>`、`<style>` 则已经包含在 Document Body 中。

## 一个最小例子

```http
POST /api/login HTTP/1.1
Host: example.com
Content-Type: application/json

{"username":"alice","password":"..."}
```

这里的请求表达了：向 `/api/login` 发起 POST，并在 Body 中发送 JSON 数据。

## 怎么观察到它

1. 打开 DevTools → Network。
2. 选择一个 Fetch/XHR 或 Document 请求。
3. 查看 Headers 中的 Request Method 和 Request URL。
4. 展开 Request Headers。
5. 如果存在，查看 Payload 或 Request Body。

## 常见误区

- Request Headers 和 Response Headers 属于两条不同方向的消息。
- URL 查询参数、Headers 和 Body 都可能携带数据，但用途和发送位置不同。
- 浏览器自动附加的 Headers 不一定等于 JavaScript 手动设置的 Headers。
- 看到某个请求出现在 Network 中，不代表它一定是用户点击后才产生的，也可能来自页面初始化、预加载或脚本。

## 进阶入口

- Cookie 和凭据发送规则；
- CORS 与预检请求；
- Content Negotiation；
- 缓存验证 Headers；
- Fetch API 的 `credentials`、`mode` 和 `redirect`。

## 与已有知识的关系

- [[HTTP]]：请求遵循的协议；
- [[URL]]：请求目标；
- [[HTTP Response]]：请求对应的返回消息；
- [[Browser]]：常见的请求发起者。

## 我的实验

- 待执行一次 Document 请求和一次 Fetch/XHR 请求对比。

## 我的实际使用

- 待接入 Web-Lab 的 API 调用。

## 我的未解决问题

- [ ] 哪些 Headers 是浏览器自动添加的？
- [ ] GET 请求为什么通常没有用于提交数据的 Body？
- [ ] 一个页面的业务数据是在 Document Body，还是在后续 Fetch/XHR Response 中？


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| HTTP Request | HTTP Request（HTTP 请求）是客户端发给服务器的一条消息，用来表达“我要访问什么资源”以及“我附带了什么信息”。 | 当前笔记的核心概念 |
| URL | 描述访问方案、目标主机、路径、查询和片段的资源地址。 | 本笔记需要与它区分或建立连接 |
| HTTP Request | 客户端发送给服务端的请求消息。 | 本笔记需要与它区分或建立连接 |
| HTTP Response | 服务端返回的状态码、Headers 和 Body 组成的响应消息。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 协议语义、连接生命周期、编码、缓存、代理和失败分类。 | 判断方案是否可靠 |

## 关系链

[[HTTP]] → [[HTTP Request]] → [[URL]]；协议语义、连接生命周期、编码、缓存、代理和失败分类。

## 当前掌握状态

- 状态：seed
- 证据：已建立基础笔记，尚未记录用户实际观察结果。
- 下一步：在 Network 中拆解一条真实请求。
