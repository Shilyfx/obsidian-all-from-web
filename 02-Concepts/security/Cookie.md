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
  - "[[HTTP Headers]]"
  - "[[Browser]]"
  - "[[Session]]"
  - "[[Same-Origin Policy]]"
  - "[[HTTPS]]"
source_quality: mixed
---

# Cookie

## 一句话解释

Cookie 是浏览器按服务器和属性规则保存、并在后续匹配请求中自动发送的小型状态数据。

## 它解决什么问题

HTTP 请求本身没有天然的跨请求记忆。Cookie 让服务器可以通过一个后续请求识别浏览器之前保存的状态。

## 它在系统中的位置

```text
Response: Set-Cookie
→ Browser Cookie Store
→ Request: Cookie
→ [[Session]] / Server State
```

## 核心机制

Cookie 是否发送取决于 Domain、Path、Secure、HttpOnly、SameSite、过期时间和请求上下文。JavaScript 能否读取还取决于 HttpOnly；能发送不等于能被脚本读取。

## 一个最小例子

```http
Set-Cookie: sid=abc; Path=/; HttpOnly; Secure; SameSite=Lax
```

后续满足匹配条件的 HTTPS 请求可能带上：

```http
Cookie: sid=abc
```

## 怎么观察到它

- DevTools → Application → Cookies；
- Network 查看 Set-Cookie 和 Cookie；
- 删除 Cookie 后刷新，比较服务器看到的请求；
- 对比不同 Path、Domain 和 SameSite 设置。

## 常见误区

- Cookie 不等于 Session；Cookie 是客户端传递机制，Session 通常是服务端状态；
- Cookie 不一定每个请求都发送；
- HttpOnly Cookie 不能被 `document.cookie` 读取，但浏览器仍可能自动发送。

## 进阶入口

- SameSite 与 CSRF；
- 第三方 Cookie 和 Partitioning；
- Cookie 前缀；
- 登录态刷新与过期；
- Cookie 与 CORS Credentials。

## 与已有知识的关系

- [[HTTP Headers]] 承载 Set-Cookie / Cookie；
- [[Session]] 使用 Cookie 作为常见关联标识；
- [[Same-Origin Policy]] 和 [[HTTPS]] 影响 Cookie 边界。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| Cookie | Cookie 是浏览器按服务器和属性规则保存、并在后续匹配请求中自动发送的小型状态数据。 | 当前笔记的核心概念 |
| Origin | 由 Scheme、Host、Port 共同定义的浏览器安全来源标识。 | 本笔记需要与它区分或建立连接 |
| Cookie | 浏览器按属性保存并在匹配请求中自动携带的状态数据。 | 本笔记需要与它区分或建立连接 |
| Session | 服务端为连续请求保存、通常由 Cookie ID 关联的状态。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 身份边界、最小权限、跨源读取、敏感状态和审计。 | 判断方案是否可靠 |

## 关系链

[[HTTP Headers]] → [[Cookie]] → [[Browser]]；身份边界、最小权限、跨源读取、敏感状态和审计。

## 当前掌握状态

- 状态：seed
- 证据：已建立 Cookie 的保存、匹配和发送机制，尚未记录用户实际操作。
- 下一步：执行一次“保存 Cookie → 下一请求自动携带”的实验。
