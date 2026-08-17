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
learning_state: current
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

## 一句话解释

HTTP（Hypertext Transfer Protocol）是客户端和服务器交换 Web 资源与数据时使用的应用层协议。

## 视觉摘要

```mermaid
sequenceDiagram
  participant C as Client
  participant S as Server
  C->>S: HTTP Request
  S-->>C: HTTP Response
```

从 Client 发出 Request 开始，Server 返回 Response。当前只需要理解请求—响应消息边界；DNS、TLS、HTTP/2 和 HTTP/3 暂时不放进主线。

## 它解决什么问题

没有统一协议，浏览器、后端、API 客户端和爬虫就无法用共同格式表达“我要什么”和“结果是什么”。HTTP 规定了请求、响应、Headers、状态码和消息内容的基本结构。

## 它在系统中的位置

```text
Browser / Client
→ [[HTTP Request]]
→ HTTP
→ [[HTTP Response]]
→ Server / Application
```

## 核心机制

HTTP 的基础交互是请求—响应模型：

```text
Client: 发送 Request
Server: 处理请求
Server: 返回 Response
Client: 解析并使用结果
```

请求通常包含 Method、目标 URL、Headers 和可选 Body。响应通常包含 Status Code、Headers 和可选 Body。

HTTP 本身主要描述消息如何表达，不保证业务一定成功，也不等于 TCP、TLS 或浏览器渲染。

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

这张图强调 HTTP 的位置：它负责消息交换；代理、缓存、服务器应用和客户端后续处理分别属于不同层次。

## 关键术语

| 术语 | 定义 | 在 HTTP 中的作用 |
| --- | --- | --- |
| `Method` | 表达请求操作意图的动词，例如 GET、POST、PUT、DELETE。 | 影响缓存、幂等性和服务器路由。 |
| `Target` | 请求希望访问的路径和查询目标。 | 由 [[URL]] 提供完整地址语义。 |
| `Header` | 携带元数据和协商信息的键值字段。 | 影响认证、缓存、内容协商和跨源行为。 |
| `Body` | 请求或响应携带的实际内容。 | 可以是 HTML、JSON、文件或流。 |
| `Status Code` | 表示处理结果类别的数字。 | 是重试、错误分类和业务判断的初步信号。 |
| `Proxy` | 代表客户端转发或缓存请求的中间实体。 | 可能改变连接、缓存和可观测路径。 |

## 关系链

- [[URL]] 定义请求目标，[[HTTP Request]] 承载 Method、Headers 和 Body；
- 服务器返回 [[HTTP Response]]，其中 Status、Headers 和 Body 决定客户端后续动作；
- [[Browser]] 可能继续解析资源并触发更多 Request；
- [[HTTP Client]] 负责程序化复现，[[HTML Parser]] 或 [[Data Pipeline]] 负责处理结果。

## 一个最小例子

```http
GET /hello HTTP/1.1
Host: example.com

```

服务器可能返回：

```http
HTTP/1.1 200 OK
Content-Type: text/plain

hello
```

## 怎么观察到它

1. 打开 DevTools → Network。
2. 刷新页面并选择一个请求。
3. 观察 Request Method、Status Code、Request Headers、Response Headers 和 Response。
4. 将同一个请求与浏览器地址栏或页面中的 Fetch 请求比较。

## 常见误区

- HTTP 状态码 `200` 只说明 HTTP 层成功返回，不代表业务逻辑一定成功。
- GET、POST 等 Method 表达意图，但实际行为仍取决于服务器实现。
- HTTP Request 和 HTTP Response 是消息，不是“页面”本身。

## 进阶入口

- HTTP 缓存与条件请求；
- 重定向、压缩、分块传输和流式响应；
- HTTP/2、HTTP/3 与连接复用；
- HTTPS 中 HTTP 与 TLS 的边界；
- 幂等性、安全方法和 API 设计。

## 学习资料

- [MDN Overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview)：HTTP 系统组成、请求—响应流和 HTTP 消息。
- [MDN HTTP messages](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Messages)：请求行、Headers、Body、状态码和响应结构。

## 与已有知识的关系

- [[Browser]]：HTTP 的常见客户端；
- [[URL]]：请求目标的地址表达；
- [[HTTP Request]]：客户端发送的消息；
- [[HTTP Response]]：服务器返回的消息。

## 我的实验

- 待执行第一次 Request/Response 观察实验。

## 我的实际使用

- 待接入 Web-Lab 的前后端数据流。

## 我的未解决问题

- [ ] 为什么一个页面加载会产生多个 HTTP 请求？
- [ ] 为什么浏览器地址栏能打开，但代码请求可能得到不同结果？

## 当前掌握状态

- 状态：seed
- 证据：已建立基础笔记，尚未记录用户实际观察结果。
- 下一步：从一个真实请求中区分 Request 和 Response。
