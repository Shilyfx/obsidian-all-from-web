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
aliases:
  - 同源策略
tags: []
related:
  - "[[Browser]]"
  - "[[URL]]"
  - "[[CORS]]"
  - "[[Cookie]]"
source_quality: mixed
---

# Same-Origin Policy

## 一句话解释

Same-Origin Policy 是浏览器隔离不同 Origin 资源和脚本访问权限的安全边界。

## 它解决什么问题

如果任意网页都能读取其他网站的登录数据，用户打开一个恶意页面就可能泄露银行、邮箱或内部系统信息。浏览器需要限制跨源读取。

## 它在系统中的位置

```text
[[URL]]: Scheme + Host + Port
→ Origin
→ Browser Access Decision
→ [[CORS]] / Cookie / Storage 行为
```

## 核心机制

同源由 scheme、host、port 共同决定。浏览器可能允许某些跨源资源嵌入或发送，但不代表脚本可以读取响应。CORS 是服务器向浏览器声明允许读取的机制，不是关闭同源策略。

## 一个最小例子

`https://a.example` 和 `https://b.example` 不是同源；`http://a.example` 和 `https://a.example` 也不是同源。

## 怎么观察到它

- 从不同 Origin 的页面发起 Fetch；
- 观察 Console 的 CORS 错误；
- 对比请求是否发出与响应是否可被 JavaScript 读取；
- 检查 Cookie 的 Domain、Path、SameSite 和 Secure 属性。

## 常见误区

- 跨源请求发出不等于脚本能读取响应；
- CORS 不是服务器防火墙，也不是请求认证；
- 同源判断不只看域名，还看协议和端口。

## 进阶入口

- Site 与 Origin 的区别；
- iframe、postMessage 与隔离；
- Storage Partitioning；
- COOP、COEP、CORP；
- CSRF 与 CORS 的关系。

## 与已有知识的关系

- [[CORS]] 是跨源读取的协商机制；
- [[Cookie]] 的发送和读取受浏览器边界影响；
- [[URL]] 决定 Origin。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| Same-Origin Policy | Same-Origin Policy 是浏览器隔离不同 Origin 资源和脚本访问权限的安全边界。 | 当前笔记的核心概念 |
| Origin | 由 Scheme、Host、Port 共同定义的浏览器安全来源标识。 | 本笔记需要与它区分或建立连接 |
| Cookie | 浏览器按属性保存并在匹配请求中自动携带的状态数据。 | 本笔记需要与它区分或建立连接 |
| Session | 服务端为连续请求保存、通常由 Cookie ID 关联的状态。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 身份边界、最小权限、跨源读取、敏感状态和审计。 | 判断方案是否可靠 |

## 关系链

[[Browser]] → [[Same-Origin Policy]] → [[URL]]；身份边界、最小权限、跨源读取、敏感状态和审计。

## 当前掌握状态

- 状态：seed
- 证据：已建立 Origin 与浏览器访问控制边界，尚未记录跨源请求对照。
- 下一步：区分“请求已发出”和“脚本可读取响应”。
