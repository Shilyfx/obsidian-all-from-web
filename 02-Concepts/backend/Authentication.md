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
  - 认证
  - 身份认证
tags: []
related:
  - "[[Session]]"
  - "[[Cookie]]"
  - "[[Authorization]]"
  - "[[HTTP Request]]"
  - "[[Browser Automation]]"
  - "[[Crawler]]"
source_quality: mixed
---

# Authentication

## 一句话解释

Authentication（认证）回答“请求者是谁”，是登录、会话和受保护资源访问的身份确认过程。

## 核心流程

```text
Credentials / OAuth Callback
→ Identity Verification
→ Session / Token Issued
→ Client Stores State
→ Request Carries Credential
→ Backend Verifies
```

认证产生的结果通常不是“已经授权”，而是一个可被后续请求携带和验证的身份上下文。授权由 [[Authorization]] 继续判断。

## 浏览器和爬虫中的关键差异

- 浏览器会自动管理部分 Cookie、重定向和页面状态；
- HTTP 客户端需要显式保存并传递 Session、Token 或 Headers；
- Browser Automation 可能依赖真实登录流程、上下文和页面交互；
- 采集系统不应把真实账号凭据或长期会话值写入笔记、日志或代码仓库。

## 怎么观察到它

- Network：观察登录请求、重定向、`Set-Cookie` 和后续请求；
- Application：观察 Cookie、Storage 和 Service Worker 状态；
- Backend 日志：观察认证失败、会话查找和权限判定；
- 自动化 Trace：确认登录完成的业务条件，而不是只等待 URL 改变。

## 常见误区

- 登录成功不等于每个接口都有权限；
- 复制浏览器 Cookie 只能复现某个会话片段，不能替代认证机制理解；
- Token 失效、刷新、撤销和并发使用都需要明确策略；
- 认证失败不一定是爬虫“被反爬”，也可能是域、路径、过期时间或 CSRF 条件不满足。

## 进阶入口

- [[Session]]：服务器如何关联连续请求；
- [[Cookie]]：浏览器如何保存和携带状态；
- [[Authorization]]：身份确认后如何判断权限；
- [[Chrome Storage]]：浏览器端状态位置；
- [[Browser Automation]]：受控登录态的上下文管理。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| Authentication | Authentication（认证）回答“请求者是谁”，是登录、会话和受保护资源访问的身份确认过程。 | 当前笔记的核心概念 |
| Request | 客户端发给服务端的协议消息，包含目标、方法、Headers 和可选 Body。 | 本笔记需要与它区分或建立连接 |
| Response | 服务端返回的状态码、Headers 和 Body 组成的协议消息。 | 本笔记需要与它区分或建立连接 |
| Route | 把 Method 与 Path 映射到后端处理逻辑的入口。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 接口兼容、身份权限、错误语义、超时和事务边界。 | 判断方案是否可靠 |

## 关系链

[[Session]] → [[Authentication]] → [[Cookie]]；接口兼容、身份权限、错误语义、超时和事务边界。

## 当前掌握状态

- 状态：seed
- 证据：已建立 Credentials、Session/Token、请求携带和后端验证的链条。
- 下一步：在本地 Web-Lab 中对照匿名请求、登录请求和过期请求。
