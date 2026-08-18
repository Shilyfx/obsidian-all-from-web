---
type: concept
domain: security
status: seed
level: 2
created: 2026-08-17
updated: 2026-08-18
track: web-application
stage: 3
learning_state: later
aliases: []
tags: []
related:
  - "[[Same-Origin Policy]]"
  - "[[HTTP Headers]]"
  - "[[Fetch API]]"
  - "[[Backend]]"
prerequisites:
  - "[[Same-Origin Policy]]"
source_quality: mixed
---

# CORS

## 一句话解释

CORS（Cross-Origin Resource Sharing）是服务器通过 Response Headers 告诉浏览器哪些跨源读取可以被允许的机制。

## 它解决什么问题

浏览器默认限制跨源脚本读取响应，但前后端分离、API、CDN 和多个站点之间又需要合法跨源通信。CORS 提供可验证的放行声明。

## 它在系统中的位置

```text
Browser Fetch
→ [[Same-Origin Policy]]
→ CORS Request / Preflight
→ [[Backend]] Response Headers
→ Allow or Block Read
```

## 核心机制

简单请求可能直接发送；复杂请求先发送 `OPTIONS` Preflight，询问 Method、Headers 和 Origin 是否被允许。浏览器会检查 `Access-Control-Allow-Origin` 等响应头，服务器收到请求不代表浏览器允许页面读取结果。

## 一个最小例子

```http
Origin: https://frontend.example
Access-Control-Allow-Origin: https://frontend.example
```

允许的 Origin、Method、Headers 和 Credentials 必须与实际请求匹配。

## 怎么观察到它

- Network 查找 OPTIONS 和实际请求；
- Console 读取 CORS 错误；
- 比较 Response Headers 与 Fetch 的 `mode`、`credentials`；
- 在后端日志确认请求是否到达。

## 常见误区

- CORS 是浏览器执行的读取控制，不是后端拒绝请求的唯一机制；
- `Access-Control-Allow-Origin: *` 与 Credentials 有限制；
- 只在前端加 Header 通常不能解决服务器 CORS 配置问题。

## 进阶入口

- Preflight 缓存；
- Credentials 与 Cookie；
- Expose-Headers；
- 代理转发与开发环境配置；
- CORS、CSRF、SameSite 的边界。

## 与已有知识的关系

- [[Same-Origin Policy]] 提供安全背景；
- [[HTTP Headers]] 承载 CORS 声明；
- [[Fetch API]] 触发浏览器的跨源检查；
- [[Backend]] 负责返回允许策略。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| CORS | CORS（Cross-Origin Resource Sharing）是服务器通过 Response Headers 告诉浏览器哪些跨源读取可以被允许的机制。 | 当前笔记的核心概念 |
| Origin | 由 Scheme、Host、Port 共同定义的浏览器安全来源标识。 | 本笔记需要与它区分或建立连接 |
| Cookie | 浏览器按属性保存并在匹配请求中自动携带的状态数据。 | 本笔记需要与它区分或建立连接 |
| Session | 服务端为连续请求保存、通常由 Cookie ID 关联的状态。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 身份边界、最小权限、跨源读取、敏感状态和审计。 | 判断方案是否可靠 |

## 关系链

[[Same-Origin Policy]] → [[CORS]] → [[HTTP Headers]]；身份边界、最小权限、跨源读取、敏感状态和审计。

## 当前掌握状态

- 状态：seed
- 证据：已建立请求、预检、响应读取三段关系，尚未记录实际 CORS 失败现象。
- 下一步：对照一次带 OPTIONS 的跨源请求。
