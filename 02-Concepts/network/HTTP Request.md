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
learning_state: later
primary_parent: "[[HTTP]]"
prerequisites:
  - "[[HTTP]]"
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

## Core

### 一句话解释

HTTP Request（HTTP 请求）是客户端发给服务器的一条消息，用来表达“访问什么、用什么方法访问，以及附带哪些信息”。

### 先回答一个问题：请求把什么交给服务器？

```mermaid
flowchart LR
  A["HTTP Request"] --> B["Method"]
  A --> C["URL"]
  A --> D["Headers"]
  A --> E["Body（可选）"]
```

四个部分的最小含义：`Method` 表达操作意图；`URL` 表达目标；`Headers` 携带元数据；`Body` 携带可选的数据内容。请求是否成功，要结合后续 [[HTTP Response]] 判断。

### 最小闭环

```text
[[Browser]] / Client
→ HTTP Request
→ [[HTTP]]
→ Server / Application
→ HTTP Response
```

```http
POST /api/login HTTP/1.1
Host: example.com
Content-Type: application/json

{"username":"alice","password":"..."}
```

这个例子表达：向 `/api/login` 发起 POST，并在 Body 中发送 JSON。它不是一条完整的业务成功证明，服务器仍需通过 Response 返回结果。

### 最小观察

在 Chrome DevTools → Network 选择一个 Document 或 Fetch/XHR 请求，先只找 `Request Method`、`Request URL`、Request Headers 和 Payload；不要把 Response Headers 当成请求的一部分。

## Later

<details>
<summary>Later：Navigation 请求类型、浏览器策略与复现</summary>

### Request 在系统中的位置

```text
[[Browser]] / Client
→ HTTP Request
→ [[HTTP]]
→ Server
→ [[HTTP Response]]
```

请求通常包含 Method、目标 URL、Headers 和可选 Body：

| 部分 | 作用 | 例子 |
| --- | --- | --- |
| Method | 表达操作意图 | GET、POST、PUT、PATCH、DELETE |
| URL | 指出访问目标 | `/api/articles?page=1` |
| Headers | 携带上下文、格式、缓存和认证元数据 | `Accept`、`Content-Type`、`Cookie` |
| Body | 发送给服务器的数据 | JSON、表单、文件、二进制 |

### Navigation 中的请求类型

Network 面板中的 `Document` 通常表示页面或 iframe 的入口文档请求，返回的多半是 HTML。它不是本地文件请求，也不表示 JS 或 CSS；JS、CSS、图片和字体通常属于后续 Subresource 请求。

```text
Document（HTML）
→ Script / Stylesheet / Image / Font
→ JavaScript 执行
→ Fetch / XHR / WebSocket
```

初始 HTML 可能只是 SPA 外壳，业务数据会出现在后续 Fetch/XHR Response 中。外部 `<script src>` 和 `<link rel="stylesheet">` 会产生独立 Request；内联 `<script>`、`<style>` 已经位于 Document Body 中。

### Headers、查询和 Body 的边界

- 查询参数位于 URL 中，通常用于资源筛选、分页或定位；
- Headers 是请求元数据和协商信息，不应当把任意业务对象都塞进 Header；
- Body 是请求内容，常见于 POST、PUT、PATCH，但具体是否允许由方法和服务器实现决定；
- 浏览器自动附加的 Headers 不一定等于 JavaScript 手动设置的 Headers；
- Cookie、Authorization、Origin、缓存条件和 Content-Type 会影响服务器如何理解请求。

### 继续学习的边界

- Cookie 和凭据发送规则；
- CORS 与预检请求；
- Content Negotiation；
- 缓存验证 Headers；
- Fetch API 的 `credentials`、`mode` 和 `redirect`；
- 用 [[HTTP Client]] 程序化复现时，必须记录真实请求 Profile，而不是只复制 URL。

### 当前待观察问题

- [ ] 哪些 Headers 是浏览器自动添加的？
- [ ] GET 请求为什么通常没有用于提交数据的 Body？
- [ ] 页面业务数据是在 Document Body，还是后续 Fetch/XHR Response 中？

</details>

## Reference

<details>
<summary>Reference：术语、关系与资料</summary>

### 关键术语

| 术语 | 精确定义 | 关联作用 |
| --- | --- | --- |
| Method | 表达客户端操作意图的请求方法。 | 影响路由、缓存、幂等性和副作用判断。 |
| URL | 请求目标的地址表达。 | 决定客户端试图访问的位置。 |
| Header | 请求中的元数据字段。 | 携带格式、认证、缓存和来源等上下文。 |
| Body | Request 携带的可选内容。 | 可以是 JSON、表单、文件或二进制。 |
| Document Request | 导航得到页面或 iframe 文档的请求。 | 通常返回 HTML，不等于本地文件。 |

### 关系链

[[URL]] → HTTP Request → [[HTTP]] → [[HTTP Response]]；[[Browser]] 和 [[HTTP Client]] 都可以构造请求，[[Fetch API]] 为浏览器 JavaScript 暴露请求接口。

### 学习资料

- [MDN HTTP messages](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Messages)：请求行、Headers、Body 和消息结构。
- [MDN HTTP request methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods)：HTTP 方法语义和常见用途。

### 学习记录

- 状态：seed
- 证据：已建立 Request 四部分边界，尚无用户对真实请求的拆解记录。
- 下一步：在 Network 中指出一条请求的 Method、URL、Headers 和 Body。

</details>
