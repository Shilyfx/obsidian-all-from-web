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
aliases: []
tags: []
related:
  - "[[HTTP]]"
  - "[[HTTP Request]]"
  - "[[HTTP Response]]"
  - "[[API]]"
  - "[[Route]]"
  - "[[Database]]"
source_quality: mixed
---

# Backend

## 一句话解释

Backend（后端）是运行在服务器或服务端环境中的应用部分，负责接收请求、执行业务逻辑、访问数据，并返回响应。

## 它解决什么问题

浏览器中的 JavaScript 不应该独自承担所有业务逻辑和数据持久化。后端提供统一的业务处理、权限控制、数据访问和对外接口。

## 它在系统中的位置

```text
Frontend / Crawler / Other Client
→ [[HTTP Request]]
→ [[API]] / [[Route]]
→ Backend Logic
→ [[Database]]
→ [[HTTP Response]]
```

## 核心机制

一个最小后端请求链通常是：

```text
接收请求
→ 路由匹配
→ 参数校验
→ 业务逻辑
→ 数据访问
→ 组装响应
→ 返回客户端
```

后端不是单独的框架名称。FastAPI、Django、Spring Boot、Node.js 等只是实现后端的不同工具。

## 一个最小例子

客户端请求：

```http
GET /api/articles/42
```

后端可能依次完成：匹配 Route、读取文章 ID、查询 Database、将记录转换为 JSON，再返回 `200` 或明确的错误响应。

## 怎么观察到它

- 在浏览器 Network 中观察请求和响应；
- 对照后端日志中的请求路径、状态码和耗时；
- 修改一个后端返回字段，观察客户端显示的变化；
- 为异常输入测试不同的状态码和错误 Body。

## 常见误区

- 后端不等于 Database；后端还包括路由、业务逻辑、校验、权限和响应处理。
- API 是后端对外暴露的契约，不等于后端内部所有代码。
- 返回 `200` 不代表业务一定成功，响应 Body 仍需要解释。

## 进阶入口

- Middleware 与请求生命周期；
- 身份认证、授权和 Session；
- 并发、异步与连接池；
- 事务边界和错误处理；
- 日志、指标、追踪与部署边界。

## 与已有知识的关系

- [[HTTP]]：后端通过 HTTP 对外通信；
- [[API]]：后端对客户端暴露的接口契约；
- [[Route]]：请求如何进入具体处理逻辑；
- [[Database]]：后端如何持久化和查询数据。

## 我的实验

- 待建立 Frontend → HTTP → Backend → Database → JSON 的最小闭环实验。

## 我的实际使用

- 待接入 Web-Lab Stage 2。

## 我的未解决问题

- [ ] 一个请求中的参数校验、业务逻辑和数据访问应如何分层？
- [ ] 后端返回错误时，HTTP 状态码和业务错误字段如何配合？


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| Backend | Backend（后端）是运行在服务器或服务端环境中的应用部分，负责接收请求、执行业务逻辑、访问数据，并返回响应。 | 当前笔记的核心概念 |
| Request | 客户端发给服务端的协议消息，包含目标、方法、Headers 和可选 Body。 | 本笔记需要与它区分或建立连接 |
| Response | 服务端返回的状态码、Headers 和 Body 组成的协议消息。 | 本笔记需要与它区分或建立连接 |
| Route | 把 Method 与 Path 映射到后端处理逻辑的入口。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 接口兼容、身份权限、错误语义、超时和事务边界。 | 判断方案是否可靠 |

## 关系链

[[HTTP]] → [[Backend]] → [[HTTP Request]]；接口兼容、身份权限、错误语义、超时和事务边界。

## 当前掌握状态

- 状态：seed
- 证据：用户声明已有基础，本笔记先建立统一系统位置；尚未记录本仓库中的解释或项目证据。
- 下一步：用一个真实 API 请求画出后端处理链。
