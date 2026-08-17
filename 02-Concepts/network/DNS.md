---
type: concept
domain: network
status: seed
level: 2
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases: []
tags: []
related:
  - "[[URL]]"
  - "[[Browser]]"
  - "[[HTTP]]"
  - "[[HTTPS]]"
source_quality: mixed
---

# DNS

## 一句话解释

DNS（Domain Name System）把人类可读的域名解析为网络连接所需的 IP 地址等信息。

## 它解决什么问题

用户和代码使用稳定的域名，网络连接则需要 IP。DNS 在两者之间提供可缓存、可分层委托的解析系统。

## 它在系统中的位置

```text
[[URL]] Host
→ DNS Resolution
→ IP Address
→ TCP / TLS / [[HTTP]]
```

## 核心机制

解析结果可能来自浏览器、操作系统、本地网络或递归 DNS 缓存。域名还可能通过 CNAME 等记录指向其他名称；解析到 IP 不代表后续连接和 HTTP 请求一定成功。

## 一个最小例子

访问 `https://example.com` 时，浏览器需要先获得 `example.com` 的解析结果，再决定连接目标。

## 怎么观察到它

- DevTools Network 的 Timing；
- 系统 `dig` / `nslookup`；
- 比较不同网络环境下的解析结果和耗时；
- 观察缓存命中与 TTL。

## 常见误区

- DNS 不是 HTTP，也不返回网页正文；
- 域名解析成功不代表端口可达、TLS 成功或服务器返回 200；
- 修改 Hosts 或 DNS 只改变解析路径，不自动改变应用层权限。

## 进阶入口

- TTL 与缓存失效；
- CNAME、A、AAAA、TXT；
- DoH / DoT；
- DNS 负载均衡与故障切换；
- DNS 污染、劫持与安全边界。

## 与已有知识的关系

- [[URL]] 提供 Host；
- [[HTTPS]] 在解析后建立安全连接；
- [[HTTP]] 使用连接交换应用数据。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| DNS | DNS（Domain Name System）把人类可读的域名解析为网络连接所需的 IP 地址等信息。 | 当前笔记的核心概念 |
| URL | 描述访问方案、目标主机、路径、查询和片段的资源地址。 | 本笔记需要与它区分或建立连接 |
| HTTP Request | 客户端发送给服务端的请求消息。 | 本笔记需要与它区分或建立连接 |
| HTTP Response | 服务端返回的状态码、Headers 和 Body 组成的响应消息。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 协议语义、连接生命周期、编码、缓存、代理和失败分类。 | 判断方案是否可靠 |

## 关系链

[[URL]] → [[DNS]] → [[Browser]]；协议语义、连接生命周期、编码、缓存、代理和失败分类。

## 当前掌握状态

- 状态：seed
- 证据：已建立域名、解析和 HTTP 的层次边界，尚未记录实际解析证据。
- 下一步：比较 DNS 解析成功与 HTTP 访问成功的区别。
