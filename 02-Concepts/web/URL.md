---
type: concept
domain: web
status: seed
level: 2
created: 2026-08-17
updated: 2026-08-18
aliases:
  - 统一资源定位符
tags: []
track: web-foundation
stage: 1
learning_state: next
primary_parent: null
prerequisites:
  - "[[Browser]]"
next:
  - "[[HTTP]]"
related:
  - "[[Browser]]"
  - "[[HTTP]]"
  - "[[HTTP Request]]"
source_quality: mixed
---

# URL

## Core

### 一句话解释

URL（Uniform Resource Locator，统一资源定位符）是描述“用什么方案，到哪个主机的什么资源，并附带什么条件”的资源地址。

### 先回答一个问题：URL 的每一部分分别影响什么？

```mermaid
flowchart LR
  A["https"] --> B["example.com:443"]
  B --> C["/articles"]
  C --> D["?id=42"]
  D --> E["#comments"]
```

```text
https://example.com:443/articles?id=42#comments
\___/   \_________/ \_/ \________/ \______/ \______/
scheme     host     port   path       query   fragment
```

- `scheme`：访问方案，例如 `https`；
- `host`：目标主机名，例如 `example.com`；
- `port`：端口，未写时通常使用协议默认端口；
- `path`：资源路径；
- `query`：发送给服务器的查询参数；
- `fragment`：页面内部位置，通常不会随 HTTP 请求发送。

### 最小闭环

```text
Browser
→ 解析 URL
→ 形成 [[HTTP Request]] 的目标
→ 服务器返回 [[HTTP Response]]
```

URL 是地址表达，不是响应内容，也不保证服务器一定存在对应资源。浏览器地址栏中的 URL 与页面后续 Fetch 发出的 URL 可以不同。

### 最小观察

在 Chrome DevTools → Network 中选中一个请求，比较地址栏 URL 和 Request URL；修改 `?query` 后重新访问，再观察请求目标和响应是否变化。

## Later

<details>
<summary>Later：解析、来源边界与浏览器行为</summary>

### URL 在系统中的位置

```text
Web
→ Resource Address
→ URL
→ [[HTTP Request]] 的目标
```

相对 URL 需要结合 Base URL 解析；重定向、脚本、表单和资源标签都可能生成新的 URL。地址栏 URL 不等于一次页面访问中的全部请求 URL。

### 容易混淆的边界

- `#fragment` 通常只在客户端定位文档，不作为 HTTP 请求目标发送给服务器；
- 查询参数可能影响服务端返回，但参数含义由服务端实现决定；
- Origin 由 scheme、host、port 构成，用于浏览器安全判断，不等于完整 URL；
- URL 编码处理特殊字符，不能把原始字符串拼接当作可靠的参数编码策略；
- 地址栏导航与脚本 Fetch 可以访问不同路径、不同 Origin 或不同资源格式。

### 当前待观察问题

- [ ] 地址栏 URL 与 Network 中的请求 URL 为什么可能不同？
- [ ] 相对 URL 如何根据当前页面解析成绝对 URL？
- [ ] 哪些 URL 部分影响 Origin，哪些只影响资源定位？

</details>

## Reference

<details>
<summary>Reference：术语、关系与资料</summary>

### 关键术语

| 术语 | 精确定义 | 关联作用 |
| --- | --- | --- |
| URL | 访问方案、目标位置和附加定位条件的统一地址表达。 | 本笔记的核心概念。 |
| Scheme | URL 的访问方案，如 `http`、`https`。 | 影响协议处理和 Origin。 |
| Host | URL 中的主机名或地址。 | 指向目标服务的网络名称。 |
| Port | 目标服务使用的端口。 | 省略时通常采用协议默认端口。 |
| Path | 主机上的资源路径。 | 参与服务器路由和资源定位。 |
| Query | `?` 后的查询字符串。 | 通常随请求发送给服务器。 |
| Fragment | `#` 后的文档内部定位信息。 | 通常由客户端处理，不发送给服务器。 |
| Origin | 由 Scheme、Host、Port 构成的来源。 | 连接同源策略与 CORS。 |

### 关系链

[[Browser]] → URL → [[HTTP Request]] → [[HTTP Response]]；URL 提供目标地址，HTTP 负责消息交换，服务器决定资源语义。

### 学习资料

- [MDN URL](https://developer.mozilla.org/en-US/docs/Web/API/URL)：浏览器 URL 对象与解析接口。
- [WHATWG URL Standard](https://url.spec.whatwg.org/)：URL 解析和序列化的规范定义。

### 学习记录

- 状态：seed
- 证据：已建立 URL 组成和请求边界，尚无用户的实际 Network 对照记录。
- 下一步：在 DevTools 中比较文档请求和后续资源请求的 URL。

</details>
