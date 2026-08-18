---
type: concept
domain: network
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
aliases:
  - Fetch
  - Fetch API
tags: []
track: web-foundation
stage: 1
learning_state: later
primary_parent: "[[JavaScript Runtime]]"
prerequisites:
  - "[[JavaScript Runtime]]"
  - "[[HTTP Response]]"
next: []
related:
  - "[[JavaScript Runtime]]"
  - "[[HTTP Request]]"
  - "[[HTTP Response]]"
  - "[[CORS]]"
  - "[[Browser]]"
source_quality: high
---

# Fetch API

## 一句话解释

Fetch API 是浏览器提供给 JavaScript 的网络编程接口，用来构造请求、发送资源请求、接收响应，并以 Promise 和流的方式处理响应数据。

它不是一种数据格式，也不是 HTTP 协议本身；它是 JavaScript 调用浏览器网络能力的一层 Web API。

## 视觉摘要

```mermaid
flowchart LR
  A["JavaScript\nfetch()"] --> B["HTTP Request"]
  B --> C["HTTP Response"]
  C --> D["Response Body"]
  D --> E["json() / text()"]
```

从 JavaScript 调用 `fetch()` 开始，浏览器生成 HTTP Request，接收 HTTP Response，再由脚本读取 Body。当前只需要理解这条数据流；CORS、凭据、流和取消属于下一层边界。

## Core

```text
JavaScript 调用 fetch()
→ HTTP Request
→ HTTP Response
→ Response Body
→ json() / text()
```

`fetch()` 返回的 Promise fulfilled，只表示请求得到了可交付给脚本处理的响应对象；它不自动代表 HTTP 状态是 2xx，也不代表业务操作成功。

后续数据格式 checkpoint：JSON；JSON 是数据格式，不是本仓库单独创建的 Concept。

## Later

> [!note]- Later：本阶段以后再学
> 下面的内容保留用于后续学习和查阅；当前不要从这里继续扩展。

<details>
<summary>Later：Fetch API 的边界、配置、安全和工程细节</summary>

## Fetch API、HTTP 和 Fetch/XHR 的层次

需要把三个容易混淆的概念分开：

| 名称 | 本质 | 例子 |
| --- | --- | --- |
| HTTP | 客户端与服务器交换消息的应用层协议。 | Method、Status、Headers、Body。 |
| Fetch API | 浏览器提供给 JavaScript 的请求接口。 | `fetch(url, options)`、`Request`、`Response`。 |
| `Fetch/XHR` | Chrome DevTools 对 JavaScript 发起请求的 Network 分类/过滤器。 | `fetch()` 通常显示为 `fetch`，`XMLHttpRequest` 通常显示为 `xhr`。 |

因此，`Fetch/XHR` 不是“Fetch API 返回的数据类型”。它只是 Network 面板把 Fetch API 请求和 XMLHttpRequest 请求放在一起的观察分类。请求的真正数据格式要看响应的 `Content-Type` 和 Body，可能是 JSON、HTML、纯文本、图片或二进制流。

## 它在系统中的位置

```text
JavaScript Runtime
→ Fetch API
→ Request object
→ Browser Network Stack
→ HTTP Request
→ Server
→ HTTP Response
→ Response object
→ json() / text() / blob() / stream
→ DOM、页面状态或 Data Pipeline
```

图中有两个边界：

1. `Request` 和 `Response` 是 JavaScript 可以访问的对象；真正在线路上传输的仍然是 [[HTTP Request]] 和 [[HTTP Response]]。
2. `fetch()` 得到 `Response` 对象后，Fetch API 不会自动把 Body 解析成 JSON；必须显式调用 `response.json()`、`response.text()` 或其他读取方法。

## 核心执行流程

### 1. 构造请求

`fetch()` 接受一个 URL 字符串、URL 对象或 `Request` 对象，以及可选的 `RequestInit` 配置。

```js
const request = new Request('/api/articles?page=1', {
  method: 'GET',
  headers: {
    Accept: 'application/json'
  },
  credentials: 'same-origin'
});

const response = await fetch(request);
```

常见配置包括：

| 配置 | 作用 | 爬虫观察点 |
| --- | --- | --- |
| `method` | 指定 GET、POST、PUT、PATCH、DELETE 等请求方法。 | 决定是否需要 Body，以及请求是否具有副作用。 |
| `headers` | 描述请求格式、期望响应格式和业务上下文。 | 记录 `Content-Type`、`Accept`、`Authorization` 等字段。 |
| `body` | 携带 POST/PUT/PATCH 等请求的数据。 | 可能是 JSON、FormData、URL 编码或二进制。 |
| `mode` | 控制跨源请求模式，如 `cors`、`same-origin`、`no-cors`。 | 决定浏览器是否执行跨源检查，以及脚本能否读取响应。 |
| `credentials` | 控制 Cookie、认证信息和响应 Cookie 的处理。 | 区分 `omit`、`same-origin`、`include`，不能简单等同于“自动带 Cookie”。 |
| `redirect` | 控制遇到 3xx 响应时的处理方式。 | 观察最终 URL、重定向链和身份状态是否变化。 |
| `signal` | 接收 `AbortSignal`，用于取消请求。 | 把超时、页面销毁和用户取消转换为可识别的失败。 |

默认方法是 GET。GET 通常通过 URL Query 传参，不能依赖 Request Body 传递数据；需要提交数据时，通常使用 POST、PUT 或 PATCH。

### 2. 发送请求并等待响应头

```js
const response = await fetch('/api/articles');
```

`await fetch()` 结束时，通常表示浏览器已经拿到响应状态和响应头，并创建了 `Response` 对象；它不一定表示整个响应 Body 已经读取完成。

这解释了两个重要现象：

- `fetch()` 返回 Promise，但 Promise fulfilled 不等于业务成功；
- `Response` 已经可用，但 `response.json()` 仍然可能需要继续等待和解析 Body。

### 3. 判断 HTTP 层结果

```js
const response = await fetch('/api/articles');

if (!response.ok) {
  throw new Error(`HTTP ${response.status}`);
}
```

`fetch()` 通常只会在网络错误、请求被取消、URL scheme 无效等情况下 reject。服务器返回 `404`、`401` 或 `500` 时，Promise 仍可能 fulfilled，因此必须检查 `response.ok` 或 `response.status`。

同时还要区分：

```text
HTTP 层成功（例如 200）
≠ API 业务成功（例如 {"ok": false}）
```

### 4. 读取响应 Body

```js
const contentType = response.headers.get('content-type') || '';

if (contentType.includes('application/json')) {
  const data = await response.json();
  console.log(data);
} else {
  const text = await response.text();
  console.log(text);
}
```

常见读取方法如下：

| 方法 | 结果 | 适合内容 |
| --- | --- | --- |
| `json()` | 解析为 JavaScript 值 | JSON API。 |
| `text()` | 字符串 | HTML、纯文本、CSV。 |
| `blob()` | `Blob` 对象 | 图片、文件下载。 |
| `arrayBuffer()` | 原始二进制缓冲区 | 二进制协议、压缩数据。 |
| `formData()` | `FormData` | 表单或 multipart 数据。 |
| `body` | `ReadableStream` | 大响应、流式处理、增量消费。 |

Body 通常是一次性流。调用 `json()` 后，再调用 `text()` 可能失败；如果需要读取两次，应在消费前使用 `response.clone()`，或在一次读取后自行保存解析结果。

## Request、Response 与 HTTP 消息的区别

Fetch API 中的 `Request` 和 `Response` 是浏览器提供的 JavaScript 对象，它们分别表示请求和响应，但不等同于原始线路消息。

| Fetch API 对象 | 主要内容 | 对应的 HTTP 概念 |
| --- | --- | --- |
| `Request` | `url`、`method`、`headers`、`body`、`mode`、`credentials` 等。 | HTTP Request 的目标、Headers 和 Body，加上浏览器策略。 |
| `Response` | `status`、`ok`、`headers`、`url`、`type`、`body` 等。 | HTTP Response 的 Status、Headers 和 Body，加上浏览器读取权限。 |
| `Headers` | 读取或设置允许操作的 Header 字段。 | HTTP Header 集合，但部分字段由浏览器控制。 |
| `Promise` | 表示异步操作未来的完成或失败。 | 不属于 HTTP；它是 JavaScript 异步编程模型。 |

例如，`response.status` 是浏览器暴露给 JavaScript 的状态码；`response.type` 还可能反映同源、CORS 或 opaque 响应，而不是服务器额外发送的业务字段。

## CORS、凭据与浏览器安全边界

Fetch API 能发起跨源请求，不代表 JavaScript 一定能读取响应。浏览器会依据 [[Same-Origin Policy]]、`mode`、服务器的 CORS Response Headers 和凭据规则决定读取权限。

```text
JavaScript fetch()
→ 浏览器判断 Origin / mode / credentials
→ 可能直接发送请求
→ 复杂请求可能先发送 OPTIONS Preflight
→ 检查 Access-Control-Allow-* 响应头
→ 允许或阻止脚本读取 Response
```

需要特别区分：

- CORS 是浏览器的跨源读取控制，不是服务器是否收到请求的唯一判断；
- `credentials: 'include'` 表示允许跨源携带凭据的请求路径，但仍受 Cookie 的 `SameSite`、服务器 CORS 和安全策略限制；
- `mode: 'no-cors'` 得到的 opaque Response 通常不能被 JavaScript 读取状态、Headers 和 Body；
- CORS 与 [[CSRF]] 不是同一个问题，前者主要控制跨源读取，后者关注带身份状态的副作用请求。

## 取消请求与超时

Fetch 没有直接的 `timeout` 参数，通常使用 `AbortController` 实现取消或超时：

```js
const controller = new AbortController();
const timer = setTimeout(() => controller.abort(), 5000);

try {
  const response = await fetch('/api/articles', {
    signal: controller.signal
  });
  console.log(await response.json());
} catch (error) {
  if (error.name === 'AbortError') {
    console.error('请求被取消或超时');
  } else {
    throw error;
  }
} finally {
  clearTimeout(timer);
}
```

取消请求与服务器回滚不是同一件事：浏览器停止等待或读取，不代表服务器已经撤销了一个可能产生副作用的操作。因此 POST、PUT、PATCH 等请求必须结合幂等性和服务端事务设计。

## 与 Chrome DevTools 和爬虫的关系

在 Chrome DevTools 中，可以通过 Network 面板观察：

- `Type`：通常区分 `fetch` 和 `xhr`，但 `Fetch/XHR` 是合并过滤器；
- `Initiator`：定位是哪段脚本、调用栈或页面行为触发请求；
- Headers：查看 URL、Method、Request Headers、Response Headers 和 Cookie；
- Payload：查看 POST/PUT/PATCH 的请求数据；
- Preview/Response：查看实际 Body，而不是只根据 URL 猜测格式。

对爬虫而言，Fetch API 请求通常意味着“Document 之后由 JavaScript 发起的二次数据请求”，但不能直接断定响应就是 JSON。正确流程是：

```text
Network 取证
→ 确认 Request Profile
→ 判断 Response 内容和认证状态
→ 可复现则转为 [[HTTP Client]]
→ 必须依赖浏览器状态则使用 [[Browser Automation]]
```

具体的请求复现策略放在 [[HTTP Client]]；浏览器工具选择放在 [[Browser Automation]]；CORS 与身份边界放在 [[CORS]]、[[Cookie]] 和 [[Same-Origin Policy]]，本笔记只保留它们与 Fetch API 的接口关系。

## Fetch API 与 XMLHttpRequest

`XMLHttpRequest`（XHR）是更早的浏览器异步请求 API，主要使用事件和回调；Fetch API 以 Promise 为核心，并与 `Request`、`Response`、Streams、Service Worker 和 CORS 等现代 Web 能力整合。

```js
// Fetch API
const response = await fetch('/api/data');
const data = await response.json();

// XMLHttpRequest
const xhr = new XMLHttpRequest();
xhr.open('GET', '/api/data');
xhr.onload = () => console.log(JSON.parse(xhr.responseText));
xhr.send();
```

两者最终都可能产生 HTTP Request，并且都可能在 Chrome Network 的 `Fetch/XHR` 过滤器中出现；差别在于 JavaScript 调用接口和异步处理模型。

## 常见误区

- Fetch API 不是 JSON 数据类型，Fetch 响应也不一定是 JSON；
- `Fetch/XHR` 是 DevTools 分类，不等于所有请求都由 Fetch API 发起；
- `fetch()` fulfilled 不代表 2xx，更不代表业务层成功；
- `response.json()` 是异步 Body 解析操作，不是字段访问；
- CORS 报错不一定代表服务器没有收到请求；
- 浏览器里的 Fetch 请求和 Python/Node HTTP Client 的请求不天然等价，Cookie、Headers、CORS、代理、TLS 和签名状态都可能不同；
- 取消 Fetch 不等于撤销服务器已经执行的副作用操作。

</details>

## Reference

> [!info]- Reference：以后查阅
> 术语表、关系链和资料用于回查，不属于当前第一次学习内容。

<details>
<summary>Reference：术语、关系链和资料</summary>

## 关键术语

| 术语 | 精确定义 | 在本笔记中的作用 |
| --- | --- | --- |
| `Fetch API` | 浏览器提供给 JavaScript 的网络请求接口。 | 本笔记的核心概念。 |
| `fetch()` | 发起 Fetch 请求并返回 `Promise<Response>` 的全局方法。 | 连接 JavaScript 与浏览器网络栈。 |
| `Request` | 描述待发送资源请求的 JavaScript 对象。 | 保存 URL、Method、Headers、Body 和请求策略。 |
| `Response` | 表示服务器响应及其浏览器可见部分的 JavaScript 对象。 | 暴露 Status、Headers、Body 和读取方法。 |
| `Headers` | 读取或管理允许脚本操作的请求/响应头集合。 | 连接业务格式、认证、缓存和 CORS。 |
| `Body` | Request 或 Response 携带的内容，通常以流表示。 | 可读取为 JSON、文本、Blob、ArrayBuffer 或 FormData。 |
| `Promise` | 表示异步操作未来完成或失败的 JavaScript 对象。 | 表示 Fetch 请求和 Body 读取的异步结果。 |
| `Credentials` | Cookie、Authorization 等用于身份关联的额外信息。 | 由 `credentials`、Cookie 属性和 CORS 共同约束。 |
| `Preflight` | 复杂跨源请求发送实际请求前的 OPTIONS 检查请求。 | 验证服务器是否允许 Method、Headers 和 Origin。 |
| `Opaque Response` | 受 `no-cors` 等规则限制、脚本无法读取详细内容的响应。 | 说明“请求可能发出”不等于“脚本可读取”。 |
| `AbortController` | 通过 `AbortSignal` 向异步操作发出取消信号的控制器。 | 实现 Fetch 取消、超时和生命周期清理。 |

## 关系链

[[JavaScript Runtime]] → Fetch API → [[HTTP Request]] → Server → [[HTTP Response]] → Response Body → [[DOM]] / [[Data Pipeline]]

安全和状态约束：Fetch API → [[Same-Origin Policy]] → [[CORS]]；[[Cookie]] / [[Session]] → `credentials` → 身份关联。

## 学习资料

- [MDN Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API)：Fetch API 的接口范围和基础定义。
- [MDN Using the Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch)：请求配置、CORS、凭据、取消、响应读取和流式 Body。
- [MDN Request](https://developer.mozilla.org/en-US/docs/Web/API/Request)：Request 对象和请求配置。
- [MDN Response](https://developer.mozilla.org/en-US/docs/Web/API/Response)：Response 对象、状态、Headers、Body 和响应类型。
- [WHATWG Fetch Standard](https://fetch.spec.whatwg.org/)：Fetch API、请求、响应、Body 和浏览器处理语义的规范。

## 当前掌握状态

- 状态：seed
- 证据：当前没有用户实验或用户用自己的话解释 Fetch API 的证据。
- 位置：later；完成 Browser 和 URL 后，再回到上面的 Core 内容。

</details>
