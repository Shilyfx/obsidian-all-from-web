---
type: concept
domain: crawler
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
track: web-application
stage: 4
learning_state: later
aliases:
  - HTTP 客户端
tags: []
related:
  - "[[Crawler]]"
  - "[[HTTP Request]]"
  - "[[HTTP Response]]"
  - "[[Retry and Backoff]]"
  - "[[Cookie]]"
  - "[[Browser]]"
  - "[[Chrome DevTools]]"
  - "[[Browser Automation]]"
source_quality: mixed
---

# HTTP Client

## 一句话解释

HTTP Client 是负责建立连接、发送 Request、接收 Response、管理超时和连接资源的客户端组件。

## 它解决什么问题

爬虫需要稳定、可控制地请求大量资源，而不是每个解析函数临时调用一个请求库。HTTP Client 把连接、超时、代理、Cookie、重试边界和响应读取集中管理。

## 系统位置

```text
[[Request Scheduling]]
→ HTTP Client
→ [[HTTP Request]]
→ Network
→ [[HTTP Response]]
```

```mermaid
sequenceDiagram
  participant S as Scheduler
  participant C as HTTP Client
  participant P as Pool / DNS / TLS
  participant W as Web Server
  S->>C: Request + timeout + policy
  C->>P: Acquire connection
  P->>W: HTTP Request
  W-->>P: HTTP Response
  P-->>C: Response / error
  C-->>S: Result + timing + retry decision
```

## 核心机制

需要明确区分：连接超时、读取超时、总超时、连接池上限、响应大小上限和重定向上限。Session/连接池可复用连接，但不能把所有 Cookie 和认证状态无边界共享。

## 从浏览器 Network 请求迁移到 HTTP Client

当 [[Chrome DevTools]] 中发现 Fetch、XHR、GraphQL 或 Document 请求时，可以尝试把它从浏览器执行迁移为直接请求。但“复制 URL”通常不够，必须保存完整的 **Request Profile**：

| 字段 | 需要确认的内容 |
| --- | --- |
| Target | URL、Method、Query 参数、Path 参数和重定向链。 |
| Headers | `Content-Type`、`Accept`、`Origin`、`Referer`、授权头以及会影响协商的字段。 |
| Body | JSON、Form、Multipart、GraphQL Query/Variables 或空 Body。 |
| State | Cookie、Session、Bearer Token、CSRF Token、设备或租户上下文。 |
| Policy | 代理、TLS、超时、限速、幂等性和分页/游标规则。 |

### 可复现性检查

```text
Network 取证
→ 固化 Request Profile
→ HTTP Client 单次复现
→ 对比 Status / Content-Type / Schema / 业务字段
→ 明确认证刷新、分页、重试和限速
→ 才能扩大并发并接入 Data Pipeline
```

迁移的目标不是让 HTTP Client“伪装成浏览器”，而是确认服务端接口的最小有效请求。若请求依赖浏览器运行时生成的签名、WebAuthn、不可导出的密钥或必须经过交互才能得到的状态，就保留浏览器步骤；如果浏览器只负责登录和初始化状态，则可以采用“浏览器引导 → 提取 Session/Token/接口 → HTTP Client 批量采集”的混合路径。浏览器工具的选择归 [[Browser Automation]]，这里仅负责请求的可复现性和工程约束。

## 工程判断

requests/httpx/aiohttp 等库是实现选项。选择依据应包括同步/异步模型、连接池、HTTP/2、代理、流式读取、超时和可观测性，而不是只看 API 是否简单。

## 关键术语

| 术语 | 定义 | 工程影响 |
| --- | --- | --- |
| `Connect Timeout` | 建立连接或完成握手允许等待的最长时间。 | 过短会误判慢网络，过长会占住任务。 |
| `Read Timeout` | 等待响应数据继续到达允许的最长间隔。 | 区分服务器慢和连接已断。 |
| `Total Timeout` | 从请求开始到整体结束的总时间预算。 | 防止分阶段超时叠加造成任务无限等待。 |
| `Connection Pool` | 复用连接并限制同时占用连接数的资源池。 | 影响吞吐、内存和 Host 公平性。 |
| `Response Size Limit` | 对可读取响应体设置的上限。 | 防止异常大响应耗尽内存。 |
| `Request Profile` | 描述一次请求能够被复现所需的目标、消息、状态和策略集合。 | 让浏览器 Network 证据可以转成可测试的 HTTP Client 请求。 |
| `Session Context` | 与一组请求关联的 Cookie、Token、CSRF、代理和租户等状态。 | 决定请求能否连续执行，也决定并发时是否发生状态串扰。 |
| `Replayability` | 在脱离浏览器后，使用相同输入稳定重现目标响应的程度。 | 是判断能否从 Browser Automation 降级到 HTTP Client 的依据。 |

## 关系链

- [[Request Scheduling]] 提供任务和预算；
- HTTP Client 生成 [[HTTP Request]]，接收并分类 [[HTTP Response]]；
- [[Chrome DevTools]] 提供 Network 证据，形成 Request Profile 后再判断 Replayability；
- [[Browser Automation]] 可以负责登录或初始化 Session Context，HTTP Client 承担可扩展的批量请求；
- 连接、超时和响应限制决定是否交给 [[Retry and Backoff]]；
- 状态 Cookie 应由明确的 Context/Session 管理，不能把所有任务共享到同一个隐式状态中。

## 关键失败边界

- DNS/连接/TLS 失败；
- 服务器返回 4xx/5xx；
- Body 截断或格式异常；
- 重试导致非幂等操作重复；
- 响应过大造成内存压力。

## 与已有知识的关系

- [[HTTP Request]] / [[HTTP Response]] 是协议消息；
- [[Retry and Backoff]] 管理失败后的再次尝试；
- [[Cookie]] 和 Session 决定状态是否跨请求保存。

## 进阶入口

- 连接池与并发；
- HTTP/2 Multiplexing；
- 流式下载；
- 指纹与 TLS/HTTP 行为差异；
- 代理和出口管理。

## 学习资料

- [MDN Overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview)：请求、响应、代理、缓存和客户端角色。

## 当前掌握状态

- 状态：seed
- 证据：建立了 HTTP 客户端的工程边界，尚未对用户已有请求层做审计。
- 下一步：列出一个爬虫 HTTP Client 的超时、连接池和状态策略。
