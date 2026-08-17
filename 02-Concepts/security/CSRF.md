---
type: concept
domain: security
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - CSRF
  - 跨站请求伪造
tags: []
related:
  - "[[Cookie]]"
  - "[[Session]]"
  - "[[Same-Origin Policy]]"
  - "[[CORS]]"
  - "[[Authentication]]"
  - "[[Crawl Policy]]"
source_quality: mixed
---

# CSRF

## 一句话解释

CSRF（跨站请求伪造）利用浏览器可能自动携带的身份状态，诱导已登录用户向目标站点发起非预期的有副作用请求。

## 核心链条

```text
Browser Holds Session Cookie
→ Cross-Site Page Triggers Request
→ Cookie May Be Attached
→ Server Needs Request Intent Proof
```

常见防护包括 CSRF Token、SameSite Cookie、Origin/Referer 校验和避免用简单 GET 执行有副作用操作。具体组合取决于应用架构。

## 与爬虫的边界

学习 CSRF 的目标是理解浏览器、Cookie 和服务端请求校验，不是构造针对真实站点的攻击。采集自己的系统时，若接口要求 CSRF Token，应该把它当作合法客户端流程的一部分，并记录来源和生命周期。

## 怎么观察到它

- DevTools Network 查看页面表单、Header、Cookie 和响应；
- 对比缺少 Token、错误 Origin 和合法请求的响应；
- Backend 日志记录校验失败原因；
- 在本地 Web-Lab 中验证 GET 与有副作用方法的差异。

## 常见误区

- CORS 不是 CSRF 的完整防护；
- CSRF Token 与 Session Cookie 是不同的状态；
- 只看浏览器是否发出请求，不等于请求一定通过服务端校验；
- 不要在真实网站上测试未授权的有副作用请求。

## 进阶入口

- [[Cookie]] / [[Session]]：身份状态如何被浏览器携带；
- [[Same-Origin Policy]] / [[CORS]]：浏览器读取和发送边界；
- [[Authentication]]：建立会话身份；
- [[Crawl Policy]]：安全、授权和停止条件。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| CSRF | CSRF（跨站请求伪造）利用浏览器可能自动携带的身份状态，诱导已登录用户向目标站点发起非预期的有副作用请求。 | 当前笔记的核心概念 |
| Origin | 由 Scheme、Host、Port 共同定义的浏览器安全来源标识。 | 本笔记需要与它区分或建立连接 |
| Cookie | 浏览器按属性保存并在匹配请求中自动携带的状态数据。 | 本笔记需要与它区分或建立连接 |
| Session | 服务端为连续请求保存、通常由 Cookie ID 关联的状态。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 身份边界、最小权限、跨源读取、敏感状态和审计。 | 判断方案是否可靠 |

## 关系链

[[Cookie]] → [[CSRF]] → [[Session]]；身份边界、最小权限、跨源读取、敏感状态和审计。

## 当前掌握状态

- 状态：seed
- 证据：已建立 Cookie、跨站触发、请求校验和服务端拒绝的模型。
- 下一步：在本地实验中比较合法表单请求与缺少 Token 的请求。
