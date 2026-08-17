---
type: concept
domain: backend
status: seed
level: 2
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - 中间件
tags: []
related:
  - "[[Backend]]"
  - "[[HTTP Request]]"
  - "[[HTTP Response]]"
  - "[[CORS]]"
  - "[[Session]]"
source_quality: mixed
---

# Middleware

## 一句话解释

Middleware（中间件）是位于请求进入业务处理前、响应返回客户端前的可组合处理层。

## 它解决什么问题

日志、认证、CORS、限流、异常处理等逻辑会被很多 Route 共用。中间件把横切关注点从每个业务处理函数中抽离出来。

## 它在系统中的位置

```text
[[HTTP Request]]
→ Middleware Chain
→ [[Route]] / Business Logic
→ Middleware Chain
→ [[HTTP Response]]
```

## 核心机制

中间件通常可以读取或修改请求、决定是否继续、捕获下游异常、修改响应，或直接短路返回。顺序很重要：认证、日志、异常和 CORS 的排列会改变结果。

## 一个最小例子

```text
Request
→ Request ID
→ Access Log
→ Auth Check
→ Route Handler
→ Error Handler
→ Response
```

## 怎么观察到它

- 在后端日志中比较中间件前后的字段；
- 为某个请求生成 Request ID；
- 故意触发认证失败或异常，观察响应是否经过统一处理；
- 对照 CORS Response Headers。

## 常见误区

- Middleware 不是普通业务函数，关键在于它包围或拦截请求链；
- 中间件顺序可能造成认证绕过、日志缺失或错误响应不一致；
- 把所有逻辑都塞进中间件会降低业务边界的可读性。

## 进阶入口

- Onion / Pipeline 模型；
- 异步中间件与异常传播；
- 认证与授权边界；
- Trace Context；
- 性能和短路策略。

## 与已有知识的关系

- [[Backend]] 组织整体请求生命周期；
- [[Route]] 是中间件之后的业务入口；
- [[CORS]]、[[Session]] 常通过中间件实现。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| Middleware | Middleware（中间件）是位于请求进入业务处理前、响应返回客户端前的可组合处理层。 | 当前笔记的核心概念 |
| Request | 客户端发给服务端的协议消息，包含目标、方法、Headers 和可选 Body。 | 本笔记需要与它区分或建立连接 |
| Response | 服务端返回的状态码、Headers 和 Body 组成的协议消息。 | 本笔记需要与它区分或建立连接 |
| Route | 把 Method 与 Path 映射到后端处理逻辑的入口。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 接口兼容、身份权限、错误语义、超时和事务边界。 | 判断方案是否可靠 |

## 关系链

[[Backend]] → [[Middleware]] → [[HTTP Request]]；接口兼容、身份权限、错误语义、超时和事务边界。

## 当前掌握状态

- 状态：seed
- 证据：已建立请求链和横切逻辑边界，尚未记录具体后端中间件顺序。
- 下一步：画出一个 API 请求经过的 Middleware Chain。
