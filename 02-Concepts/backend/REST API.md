---
type: concept
domain: backend
status: seed
level: 2
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - REST 风格 API
tags: []
related:
  - "[[API]]"
  - "[[Route]]"
  - "[[HTTP]]"
  - "[[HTTP Headers]]"
  - "[[Backend]]"
source_quality: mixed
---

# REST API

## 一句话解释

REST API 是以资源、统一接口和 HTTP 语义组织 Web API 的一种常见设计风格，不是一个必须安装的框架。

## 它解决什么问题

当 API 数量增长时，需要统一资源命名、Method 语义、状态码、表示格式和无状态交互，避免每个接口都使用独特约定。

## 它在系统中的位置

```text
Resource Model
→ [[API]] Contract
→ [[Route]]
→ [[Backend]]
→ HTTP Representation
```

## 核心机制

常见设计会使用名词资源路径：

```text
GET    /articles       → 列表
GET    /articles/42    → 单个资源
POST   /articles       → 创建
PATCH  /articles/42    → 部分修改
DELETE /articles/42   → 删除
```

真正重要的是一致的语义、幂等性、错误结构和兼容性，而不是路径是否长得像 REST。

## 一个最小例子

为列表 API 定义分页、排序、过滤、错误响应和字段结构，再让前端与爬虫都按同一契约使用。

## 怎么观察到它

- 从 Network 整理资源、Method、状态码和 JSON 结构；
- 比较同一资源的 GET、POST、PATCH 行为；
- 测试重复提交和非法资源 ID。

## 常见误区

- 使用 JSON 不等于 REST；
- REST 不要求所有系统都严格遵守一套固定 URL；
- Method 语义和真实后端副作用需要同时检查。

## 进阶入口

- OpenAPI 与 Schema；
- 幂等性 Key；
- 版本管理；
- HATEOAS；
- GraphQL / RPC 的对比。

## 与已有知识的关系

- [[API]] 是接口契约；
- [[Route]] 把资源操作落到后端；
- [[HTTP Headers]] 和 [[HTTP]] 提供交互语义。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| REST API | REST API 是以资源、统一接口和 HTTP 语义组织 Web API 的一种常见设计风格，不是一个必须安装的框架。 | 当前笔记的核心概念 |
| Request | 客户端发给服务端的协议消息，包含目标、方法、Headers 和可选 Body。 | 本笔记需要与它区分或建立连接 |
| Response | 服务端返回的状态码、Headers 和 Body 组成的协议消息。 | 本笔记需要与它区分或建立连接 |
| Route | 把 Method 与 Path 映射到后端处理逻辑的入口。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 接口兼容、身份权限、错误语义、超时和事务边界。 | 判断方案是否可靠 |

## 关系链

[[API]] → [[REST API]] → [[Route]]；接口兼容、身份权限、错误语义、超时和事务边界。

## 当前掌握状态

- 状态：seed
- 证据：已建立 API 设计和 HTTP 语义的关系，尚未记录一个完整资源契约。
- 下一步：把现有 API 整理成资源、Method、输入、输出、错误表。
