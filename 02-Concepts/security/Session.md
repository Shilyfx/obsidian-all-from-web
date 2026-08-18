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
  - "[[Cookie]]"
  - "[[Backend]]"
  - "[[HTTP Request]]"
  - "[[HTTP Response]]"
source_quality: mixed
---

# Session

## 一句话解释

Session 通常指服务器为一组连续请求保存的用户状态，客户端常通过 Cookie 携带 Session ID 与它关联。

## 它解决什么问题

服务器需要在无状态的 HTTP 请求之间识别登录用户、购物车或流程上下文，同时避免把全部状态直接暴露给客户端。

## 它在系统中的位置

```text
Login Request
→ Backend 创建 Session
→ Response Set-Cookie
→ 后续 Request Cookie
→ Backend 查找 Session
```

## 核心机制

Cookie 里通常只放不可预测的标识，真正状态在服务端 Session Store 中。服务器收到标识后查找状态，再决定用户身份和权限。Session Store 可以是内存、数据库或专门的共享存储。

## 一个最小例子

```text
sid=opaque-random-id
```

这个 ID 本身不应直接暴露密码或完整权限信息；服务端需要校验过期、撤销和绑定策略。

## 怎么观察到它

- 观察登录前后的 Set-Cookie；
- 复制或删除 Cookie 比较后续响应；
- 对照后端 Session Store 的状态；
- 检查退出登录后 Session 是否失效。

## 常见误区

- Session 不等于 Cookie；
- Session ID 泄露通常意味着会话接管风险；
- 多实例后端需要考虑 Session Store 共享和一致性。

## 进阶入口

- Session Fixation；
- Rotation、Revocation 与过期；
- 无状态 Token 与有状态 Session 的取舍；
- 分布式 Session；
- CSRF 防护。

## 与已有知识的关系

- [[Cookie]] 是常见的客户端关联方式；
- [[Backend]] 创建和验证 Session；
- [[HTTP Request]] / [[HTTP Response]] 承载登录流程。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| Session | Session 通常指服务器为一组连续请求保存的用户状态，客户端常通过 Cookie 携带 Session ID 与它关联。 | 当前笔记的核心概念 |
| Origin | 由 Scheme、Host、Port 共同定义的浏览器安全来源标识。 | 本笔记需要与它区分或建立连接 |
| Cookie | 浏览器按属性保存并在匹配请求中自动携带的状态数据。 | 本笔记需要与它区分或建立连接 |
| Session | 服务端为连续请求保存、通常由 Cookie ID 关联的状态。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 身份边界、最小权限、跨源读取、敏感状态和审计。 | 判断方案是否可靠 |

## 关系链

[[Cookie]] → [[Session]] → [[Backend]]；身份边界、最小权限、跨源读取、敏感状态和审计。

## 当前掌握状态

- 状态：seed
- 证据：已建立 Cookie、Session ID 和服务端状态的区分，尚未记录登录流程证据。
- 下一步：画出登录请求到后续身份识别的数据流。
