---
type: concept
domain: web
status: seed
level: 2
created: 2026-08-17
updated: 2026-08-18
aliases:
  - 统一资源定位符
tags: []
track: web-foundation
stage: 1
learning_state: next
primary_parent: "[[Browser]]"
prerequisites: []
next:
  - "[[HTTP]]"
related:
  - "[[Browser]]"
  - "[[HTTP]]"
  - "[[HTTP Request]]"
source_quality: mixed
---

# URL

## 一句话解释

URL（Uniform Resource Locator，统一资源定位符）是描述“通过什么方式，到哪个位置，访问什么资源”的地址。

## 它解决什么问题

没有 URL，浏览器和其他客户端无法用统一格式表达目标资源的位置、访问协议以及附加条件。

## 它在系统中的位置

```text
Web
→ Resource Address
→ URL
→ [[HTTP Request]] 的目标
```

## 核心机制

常见 URL：

```text
https://example.com:443/articles?id=42#comments
\___/   \_________/ \_/ \________/ \______/ \______/
scheme     host     port   path       query   fragment
```

- `scheme`：访问方式，例如 `https`；
- `host`：目标主机名，例如 `example.com`；
- `port`：端口，未写时通常使用协议默认端口；
- `path`：资源路径；
- `query`：发送给服务器的查询参数；
- `fragment`：页面内部位置，通常不会随 HTTP 请求发送给服务器。

## 一个最小例子

```text
https://example.com/search?q=obsidian
```

这里的 `q=obsidian` 是查询参数。服务器可以据此决定返回什么内容，但具体行为由服务器实现决定。

## 怎么观察到它

1. 在浏览器地址栏观察当前 URL。
2. 打开 DevTools → Network。
3. 选中一个请求，比较 Request URL 和地址栏 URL。
4. 修改查询参数后重新访问，观察服务器返回是否变化。

## 常见误区

- URL 不是只有域名；协议、路径、查询参数都可能改变请求含义。
- `#fragment` 通常用于客户端定位页面位置，不等于服务器收到的参数。
- 地址栏 URL 和页面后续通过 Fetch 发出的 URL 可能不同。

## 进阶入口

- 相对 URL 如何根据 Base URL 解析；
- URL 编码与特殊字符；
- Origin 如何由 scheme、host、port 组成；
- URL、同源策略与 CORS 的关系。

## 与已有知识的关系

- [[Browser]]：谁使用 URL 发起导航；
- [[HTTP]]：URL 如何进入请求过程；
- [[HTTP Request]]：请求中的目标 URL。

## 我的实验

- 待与第一次 Network 观察实验关联。

## 我的实际使用

- 待接入 Web-Lab。

## 我的未解决问题

- [ ] 地址栏 URL 与 Network 中的请求 URL 为什么可能不同？


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| URL | URL（Uniform Resource Locator，统一资源定位符）是描述“通过什么方式，到哪个位置，访问什么资源”的地址。 | 当前笔记的核心概念 |
| URL | 描述通过什么协议访问哪个资源的统一地址。 | 本笔记需要与它区分或建立连接 |
| HTTP | 客户端和服务端交换请求与响应的应用层协议。 | 本笔记需要与它区分或建立连接 |
| Origin | 由 Scheme、Host、Port 构成、用于浏览器安全判断的来源。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 地址解析、协议语义、浏览器运行时、编码和安全边界。 | 判断方案是否可靠 |

## 关系链

[[Browser]] → [[URL]] → [[HTTP]]；地址解析、协议语义、浏览器运行时、编码和安全边界。

## 当前掌握状态

- 状态：seed
- 证据：已建立基础笔记，尚未记录用户的实际观察。
- 下一步：在 DevTools 中比较文档请求和后续资源请求的 URL。
