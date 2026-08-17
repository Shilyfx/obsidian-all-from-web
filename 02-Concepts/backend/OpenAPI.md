---
type: concept
domain: backend
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - OpenAPI
  - API Schema
tags: []
related:
  - "[[API]]"
  - "[[REST API]]"
  - "[[HTTP Request]]"
  - "[[HTTP Response]]"
  - "[[Data Pipeline]]"
  - "[[Crawler]]"
source_quality: mixed
---

# OpenAPI

## 一句话解释

OpenAPI 是描述 HTTP API 的机器可读契约，用来表达路径、方法、参数、认证、响应和数据 Schema。

## 为什么爬虫和后端都需要它

对后端，它能减少接口实现、测试和客户端之间的歧义；对爬虫，它可以把“从 Network 里猜接口”转成“根据明确契约构造请求并校验响应”。现实项目中仍需核对实际行为，因为文档可能滞后于部署代码。

## 核心结构

```text
OpenAPI Document
├─ Servers
├─ Paths + HTTP Methods
├─ Parameters / Request Body
├─ Responses
├─ Security Schemes
└─ Schemas
```

## 怎么观察到它

- 查找服务暴露的 OpenAPI 文档或规范文件；
- 对照 `paths` 与 DevTools Network 的实际请求；
- 用 Schema 校验 Request、Response 和字段类型；
- 将接口变更与爬虫解析器、数据管道测试关联。

## 常见误区

- OpenAPI 描述的是契约，不保证线上所有行为都符合；
- Schema 校验通过不代表业务语义正确；
- 只看路径而不看认证、分页、限流和错误响应，仍不足以写可靠客户端；
- 私有接口文档和真实数据仍受权限、授权和合规边界约束。

## 进阶入口

- [[REST API]]：常见 HTTP API 组织方式；
- [[HTTP Request]] / [[HTTP Response]]：契约落到协议消息；
- [[Data Pipeline]]：响应 Schema 到数据质量；
- [[Crawl Observability]]：记录契约漂移和字段异常。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| OpenAPI | OpenAPI 是描述 HTTP API 的机器可读契约，用来表达路径、方法、参数、认证、响应和数据 Schema。 | 当前笔记的核心概念 |
| Request | 客户端发给服务端的协议消息，包含目标、方法、Headers 和可选 Body。 | 本笔记需要与它区分或建立连接 |
| Response | 服务端返回的状态码、Headers 和 Body 组成的协议消息。 | 本笔记需要与它区分或建立连接 |
| Route | 把 Method 与 Path 映射到后端处理逻辑的入口。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 接口兼容、身份权限、错误语义、超时和事务边界。 | 判断方案是否可靠 |

## 关系链

[[API]] → [[OpenAPI]] → [[REST API]]；接口兼容、身份权限、错误语义、超时和事务边界。

## 当前掌握状态

- 状态：seed
- 证据：已建立 API 契约、实际 Network 请求和数据管道之间的连接。
- 下一步：选一个本地 API，为分页、错误和响应 Schema 写最小契约。
