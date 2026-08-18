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
  - "[[Backend]]"
  - "[[Route]]"
source_quality: mixed
---

# API

## 一句话解释

API（Application Programming Interface）是程序之间约定如何请求能力、提交数据和理解结果的接口；Web API 通常通过 HTTP 暴露。

## 它解决什么问题

Frontend、Crawler、移动端或其他服务需要使用后端能力时，不应该依赖后端内部实现。API 用稳定的输入、输出和错误约定隔离双方。

## 它在系统中的位置

```text
Client
→ [[HTTP Request]]
→ API Contract
→ [[Backend]] / [[Route]]
→ [[HTTP Response]]
```

## 核心机制

一个 Web API 契约至少需要说明：

- Method 和 URL；
- Path、Query、Headers、Body 参数；
- 成功响应的结构；
- 错误响应和状态码；
- 身份、权限、分页或速率限制规则。

API 不只是一个 URL。URL、Method、输入输出格式和行为约定共同组成接口。

## 一个最小例子

```text
GET /api/articles?limit=10
```

可能返回：

```json
{
  "items": [],
  "next_cursor": null
}
```

客户端真正依赖的是整个契约，而不只是路径名称。

## 怎么观察到它

1. 在浏览器 Network 中筛选 Fetch/XHR。
2. 记录 Method、URL、Payload、Status 和 Response。
3. 将请求输入和响应字段整理成一张小表。
4. 改变一个参数，观察接口的边界行为。

## 常见误区

- API 不等于后端全部功能；它是对外可使用的边界。
- 返回 JSON 不自动意味着这是设计良好的 API，错误结构和边界同样重要。
- 前端页面上的一个动作可能调用多个 API。

## 进阶入口

- REST 风格与资源建模；
- OpenAPI / Schema；
- 版本管理与兼容性；
- 幂等性、分页、过滤和排序；
- 认证、授权、速率限制和错误码设计。

## 与已有知识的关系

- [[HTTP]]：API 常用的通信协议；
- [[HTTP Request]]：API 的输入；
- [[HTTP Response]]：API 的输出；
- [[Backend]]：API 的服务端实现；
- [[Route]]：API 路径到处理函数的映射。

## 我的实验

- 待完成一个 API 请求契约拆解实验。

## 我的实际使用

- 待接入 Web-Lab Stage 2。

## 我的未解决问题

- [ ] 什么情况下应该新建 API，而不是扩展已有 API？
- [ ] 错误应该通过状态码表达，还是通过 JSON 字段表达？


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| API | API（Application Programming Interface）是程序之间约定如何请求能力、提交数据和理解结果的接口；Web API 通常通过 HTTP 暴露。 | 当前笔记的核心概念 |
| Request | 客户端发给服务端的协议消息，包含目标、方法、Headers 和可选 Body。 | 本笔记需要与它区分或建立连接 |
| Response | 服务端返回的状态码、Headers 和 Body 组成的协议消息。 | 本笔记需要与它区分或建立连接 |
| Route | 把 Method 与 Path 映射到后端处理逻辑的入口。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 接口兼容、身份权限、错误语义、超时和事务边界。 | 判断方案是否可靠 |

## 关系链

[[HTTP]] → [[API]] → [[HTTP Request]]；接口兼容、身份权限、错误语义、超时和事务边界。

## 当前掌握状态

- 状态：seed
- 证据：用户声明已有基础，尚未在本仓库记录一个具体 API 的完整契约。
- 下一步：拆解一个真实 Fetch/XHR 请求。
