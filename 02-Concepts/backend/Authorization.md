---
type: concept
domain: backend
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
track: web-application
stage: 3
learning_state: later
aliases:
  - 授权
  - 权限控制
tags: []
related:
  - "[[Authentication]]"
  - "[[Backend]]"
  - "[[API]]"
  - "[[Session]]"
  - "[[Crawl Policy]]"
  - "[[CORS]]"
source_quality: mixed
---

# Authorization

## 一句话解释

Authorization（授权）回答“这个已识别的请求者能做什么”，通常发生在认证之后，也可以作用于资源、操作、租户和数据字段。

## 核心模型

```text
Authenticated Principal
→ Resource + Action
→ Policy Evaluation
→ Allow / Deny
→ Audit Event
```

常见实现包括角色权限、资源所有权、Scope、租户边界和策略引擎。真正需要记录的是“谁在什么条件下对什么资源执行什么动作”。

## 对爬虫的意义

爬虫拿到一个有效 Session，也不代表可以访问所有页面或接口。采集范围必须同时由目标授权、账号权限、站点条款和 [[Crawl Policy]] 限定。

## 怎么观察到它

- 对比同一接口的匿名、普通用户和管理员响应；
- 观察 `401` 与 `403` 的差别；
- 在后端记录 principal、resource、action、decision 和 reason；
- 检查列表接口是否因为权限只返回部分数据。

## 常见误区

- `401` 通常表达认证上下文缺失或无效，`403` 通常表达已识别但不允许；
- 前端隐藏按钮不是授权；
- CORS 允许读取不等于后端允许执行所有操作；
- 用高权限账号采集会放大数据泄露和审计风险。

## 进阶入口

- [[Authentication]]：建立身份上下文；
- [[API]] / [[Route]]：权限判定通常落在接口和路由边界；
- [[CORS]]：浏览器读取边界与服务器授权的区别；
- [[Crawl Policy]]：采集系统的授权与停止边界。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| Authorization | Authorization（授权）回答“这个已识别的请求者能做什么”，通常发生在认证之后，也可以作用于资源、操作、租户和数据字段。 | 当前笔记的核心概念 |
| Request | 客户端发给服务端的协议消息，包含目标、方法、Headers 和可选 Body。 | 本笔记需要与它区分或建立连接 |
| Response | 服务端返回的状态码、Headers 和 Body 组成的协议消息。 | 本笔记需要与它区分或建立连接 |
| Route | 把 Method 与 Path 映射到后端处理逻辑的入口。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 接口兼容、身份权限、错误语义、超时和事务边界。 | 判断方案是否可靠 |

## 关系链

[[Authentication]] → [[Authorization]] → [[Backend]]；接口兼容、身份权限、错误语义、超时和事务边界。

## 当前掌握状态

- 状态：seed
- 证据：已区分 Authentication 和 Authorization，并建立 API 请求中的判定位置。
- 下一步：在本地服务中实现角色和资源所有权两种判定。
