---
type: concept
domain: network
status: seed
level: 2
created: 2026-08-17
updated: 2026-08-18
aliases: []
tags: []
track: web-foundation
stage: 1
learning_state: later
primary_parent: "[[URL]]"
prerequisites:
  - "[[Browser]]"
  - "[[URL]]"
next:
  - "[[HTTP Request]]"
related:
  - "[[Browser]]"
  - "[[URL]]"
  - "[[HTTP Response]]"
  - "[[HTTPS]]"
source_quality: mixed
---

# HTTP

## Core

### 一句话解释

HTTP（Hypertext Transfer Protocol）是客户端和服务器交换 Web 资源与数据时使用的应用层协议；它规定消息如何表达，不负责页面如何渲染。

### 先回答一个问题：HTTP 一次交换的两条消息是什么？

```mermaid
sequenceDiagram
  participant C as Client
  participant S as Server
  C->>S: HTTP Request
  S-->>C: HTTP Response
```

客户端发送 [[HTTP Request]]，服务器返回 [[HTTP Response]]。请求通常包含 Method、目标 URL、Headers 和可选 Body；响应通常包含 Status、Headers 和可选 Body。当前只需掌握这条消息边界。

### 最小闭环

```text
[[Browser]] / Client
→ HTTP Request
→ Server / Application
→ HTTP Response
→ Client 解析、渲染或保存
```

HTTP 状态 `200` 只表示 HTTP 层返回成功，不等于业务成功；HTTP 也不等于 TCP、TLS、DNS 或浏览器渲染。

### 最小观察

在 Chrome DevTools → Network 刷新页面，选中一个 Document 或 Fetch/XHR 请求，分别观察 Request Method、Request URL、Request Headers、Status Code、Response Headers 和 Response Body。

## Later

<details>
<summary>Later：代理、缓存、连接与协议进阶</summary>

### HTTP 在系统中的位置

```text
Browser / Client
→ [[HTTP Request]]
→ HTTP
→ [[HTTP Response]]
→ Server / Application
```

HTTP 负责消息交换；代理、缓存、服务器应用和客户端的解析/渲染属于相邻层次。一次实际请求还可能经过 DNS、TLS、代理、缓存和连接复用。

```mermaid
sequenceDiagram
  participant C as Client / Browser / Crawler
  participant P as Proxy / Cache
  participant S as Server
  C->>P: HTTP Request
  P->>S: Forward or serve from cache
  S-->>P: HTTP Response
  P-->>C: Response
  C->>C: Parse / Render / Store
```

### 基础消息结构

```text
Request:  Method + Target + Headers + Body（可选）
Response: Status Code + Headers + Body（可选）
```

| 术语 | 含义 | 作用 |
| --- | --- | --- |
| Method | 请求操作意图，如 GET、POST、PUT、DELETE。 | 影响路由、缓存、幂等性和副作用判断。 |
| Target | 请求希望访问的路径和查询目标。 | 由 [[URL]] 提供完整地址语义。 |
| Header | 携带元数据和协商信息的键值字段。 | 影响认证、缓存、内容协商和跨源行为。 |
| Body | 请求或响应的实际内容。 | 可以是 HTML、JSON、文件或流。 |
| Status Code | 表示处理结果类别的数字。 | 是重试、错误分类和业务判断的初步信号。 |
| Proxy | 代表客户端转发或缓存请求的中间实体。 | 可能改变缓存、连接和可观测路径。 |

### 一个最小消息

```http
GET /hello HTTP/1.1
Host: example.com

```

```http
HTTP/1.1 200 OK
Content-Type: text/plain

hello
```

### 继续学习的边界

- HTTP 缓存与条件请求；
- 重定向、压缩、分块传输和流式响应；
- HTTP/2、HTTP/3 与连接复用；
- HTTPS 中 HTTP 与 TLS 的边界；
- 幂等性、安全方法和 API 设计；
- [[HTTP Client]] 如何程序化复现请求，[[HTML Parser]] 如何处理结果。

### 当前待观察问题

- [ ] 为什么一个页面加载会产生多个 HTTP 请求？
- [ ] 为什么地址栏能打开，但代码请求可能得到不同结果？
- [ ] 如何从一条真实 Network 记录区分请求方向和响应方向？

</details>

## Reference

<details>
<summary>Reference：术语、关系与资料</summary>

### 关系链

[[URL]] → [[HTTP Request]] → HTTP → [[HTTP Response]] → [[HTML]] / JSON / Resource Body

[[Browser]]、[[HTTP Client]] 和爬虫都可以是 HTTP 客户端；客户端收到响应后，可能继续解析、渲染、存储或进入 [[Data Pipeline]]。

### 学习资料

- [MDN Overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview)：HTTP 系统组成和请求—响应流。
- [MDN HTTP messages](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Messages)：请求、响应、Headers、Body 和状态码。
- [RFC 9110 HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110)：HTTP 语义、方法、状态码和字段语义。

### 学习记录

- 状态：seed
- 证据：已建立请求—响应边界，尚无用户的真实请求拆解记录。
- 下一步：从一个请求中分别指出 Request 和 Response 的组成。

</details>
