---
type: concept
domain: network
status: seed
level: 2
created: 2026-08-17
updated: 2026-08-18
aliases:
  - HTTP 响应
tags: []
track: web-foundation
stage: 1
learning_state: later
primary_parent: "[[HTTP Request]]"
prerequisites:
  - "[[HTTP Request]]"
next:
  - "[[HTML]]"
related:
  - "[[HTTP]]"
  - "[[Browser]]"
  - "[[Fetch API]]"
  - "[[HTTP Caching]]"
source_quality: mixed
---

# HTTP Response

## Core

### 一句话解释

HTTP Response（HTTP 响应）是服务器针对客户端 Request 返回的一条消息，用来说明处理结果并提供数据或下一步指示。

### 先回答一个问题：响应如何让客户端知道“发生了什么”？

```mermaid
flowchart LR
  A["HTTP Response"] --> B["Status"]
  A --> C["Headers"]
  A --> D["Body（可选）"]
```

`Status` 说明 HTTP 层处理结果；`Headers` 说明内容格式、缓存、Cookie 或重定向等元数据；`Body` 承载 HTML、JSON、图片、文本或其他数据。三者需要一起观察。

### 最小闭环

```text
Client Request
→ Server / Application
→ HTTP Response
→ Browser / Client 解析、渲染或保存
```

```http
HTTP/1.1 200 OK
Content-Type: application/json

{"ok":true,"data":[]}
```

这里 HTTP 层状态是 200，Body 是 JSON；`ok` 字段则是应用层自己的约定，不能只看状态码判断业务结论。

### 最小观察

在 Chrome DevTools → Network 选择一个请求，查看 Status Code、Response Headers 和 Response；再比较 Preview 中浏览器解析后的展示与原始 Body 的区别。

## Later

<details>
<summary>Later：状态分类、缓存、重定向与流式响应</summary>

### Response 在系统中的位置

```text
Server
→ HTTP Response
→ [[HTTP]]
→ [[Browser]] / Client
```

一个响应通常包含：

| 部分 | 作用 | 例子 |
| --- | --- | --- |
| Status Code | 表示处理结果类别 | `200`、`301`、`400`、`401`、`403`、`404`、`500` |
| Headers | 描述响应格式和处理指示 | `Content-Type`、`Cache-Control`、`Set-Cookie`、`Location` |
| Body | 实际返回内容 | HTML、JSON、图片、文本、流 |

### HTTP 层与业务层

`200` 只说明 HTTP 层返回了成功状态，Body 仍可能包含 `ok: false`、错误码或空数据；`4xx/5xx` 也需要结合 Response Body、服务器日志和请求条件分类。观察 API 时要同时记录 Status、Content-Type、Body 和最终 URL。

### 其他响应行为

- 重定向会产生新的请求，最终响应不一定是第一次响应；
- `Set-Cookie`、缓存字段、ETag 和条件请求会影响浏览器后续状态；
- `Content-Encoding`、分块传输和流式响应会影响客户端读取过程；
- 页面显示文字可能是浏览器根据 HTML 或 JSON 二次处理后的结果，不一定等于原始 Body；
- Fetch API 得到 `Response` 对象后，还需要显式读取 `json()`、`text()` 或其他 Body 方法。

### 当前待观察问题

- [ ] 如何区分 HTTP 层错误和业务层错误？
- [ ] 为什么浏览器最终显示的内容可能和 Response Body 不同？
- [ ] 重定向发生时，Network 中哪一条是最终响应？

</details>

## Reference

<details>
<summary>Reference：术语、关系与资料</summary>

### 关键术语

| 术语 | 精确定义 | 关联作用 |
| --- | --- | --- |
| Status Code | 表示响应处理结果类别的数字。 | 是 HTTP 层判断的第一层线索。 |
| Response Header | 响应中的元数据字段。 | 说明格式、缓存、Cookie、重定向等处理信息。 |
| Body | Response 携带的可选内容。 | 是 HTML、JSON、文件或流的实际载体。 |
| Content-Type | 描述 Body 媒体类型的响应字段。 | 帮助客户端决定解析方式。 |
| Business Result | 应用层在 Body 或业务字段中表达的结果。 | 不能用 HTTP 状态码单独替代。 |

### 关系链

[[HTTP Request]] → HTTP Response → [[HTML]] / JSON / Resource Body；[[Fetch API]] 将响应暴露为 Response 对象，[[Browser]] 再决定解析、渲染或继续请求。

### 学习资料

- [MDN HTTP messages](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Messages)：响应结构、状态码、Headers 和 Body。
- [MDN HTTP response status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status)：状态码分类和语义。

### 学习记录

- 状态：seed
- 证据：已建立 Status、Headers、Body 的边界，尚无用户对成功/错误响应的对比记录。
- 下一步：观察一条成功响应和一条错误响应，并分别解释 HTTP 层与业务层结果。

</details>
