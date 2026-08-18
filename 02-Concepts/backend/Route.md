---
type: concept
domain: backend
status: seed
level: 2
created: 2026-08-17
updated: 2026-08-18
track: web-application
stage: 2
learning_state: later
aliases:
  - 路由
tags: []
related:
  - "[[Backend]]"
  - "[[API]]"
  - "[[HTTP Request]]"
  - "[[HTTP Response]]"
source_quality: mixed
---

# Route

## 一句话解释

Route（路由）是把请求的 Method、路径和其他匹配条件映射到具体处理逻辑的规则。

## 它解决什么问题

后端收到请求后，需要知道由哪段代码处理 `/api/articles`、`/api/users/42` 等不同请求。Route 提供这层分发。

## 它在系统中的位置

```text
[[HTTP Request]]
→ Route Matching
→ Handler / Controller
→ [[Backend]] Logic
→ [[HTTP Response]]
```

## 核心机制

路由匹配通常考虑：

```text
HTTP Method + Path Pattern + 参数
```

例如：

```text
GET  /api/articles      → 列出文章
GET  /api/articles/:id  → 查询单篇文章
POST /api/articles      → 创建文章
```

同一路径使用不同 Method，可以代表不同操作；路径参数还需要经过解析和校验。

## 一个最小例子

请求：

```http
GET /api/articles/42
```

路由层提取 `id=42`，交给处理函数查询数据，再由后端组装响应。

## 怎么观察到它

- 对照 Network 中的 Request URL 和 Method；
- 修改路径或 Method，观察 `404`、`405` 等结果；
- 查看后端路由表或启动日志；
- 在处理函数入口记录匹配到的参数。

## 常见误区

- Route 只是分发规则，不等于完整业务逻辑。
- `404` 可能是路径没有匹配，也可能是业务数据不存在，需结合响应和后端日志判断。
- 路由参数、查询参数和 Body 参数是不同位置的数据。

## 进阶入口

- 路由优先级和冲突；
- Middleware 链与认证；
- Nested Router；
- 参数校验与类型转换；
- 版本前缀和兼容性。

## 与已有知识的关系

- [[HTTP Request]]：Route 读取请求中的 Method 和 URL；
- [[API]]：API 契约需要具体 Route 落地；
- [[Backend]]：Route 进入后端处理链；
- [[HTTP Response]]：匹配失败也需要返回响应。

## 我的实验

- 待比较同一路径的 GET、POST 和不存在路径的响应。

## 我的实际使用

- 待接入 Web-Lab Backend。

## 我的未解决问题

- [ ] 路由匹配失败和业务查询不到数据，如何从证据上区分？


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| Route | Route（路由）是把请求的 Method、路径和其他匹配条件映射到具体处理逻辑的规则。 | 当前笔记的核心概念 |
| Request | 客户端发给服务端的协议消息，包含目标、方法、Headers 和可选 Body。 | 本笔记需要与它区分或建立连接 |
| Response | 服务端返回的状态码、Headers 和 Body 组成的协议消息。 | 本笔记需要与它区分或建立连接 |
| Route | 把 Method 与 Path 映射到后端处理逻辑的入口。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 接口兼容、身份权限、错误语义、超时和事务边界。 | 判断方案是否可靠 |

## 关系链

[[Backend]] → [[Route]] → [[API]]；接口兼容、身份权限、错误语义、超时和事务边界。

## 当前掌握状态

- 状态：seed
- 证据：用户声明已有后端基础，尚未记录一个具体后端的路由分发证据。
- 下一步：用一组不同 Method/Path 的请求画出匹配结果。
