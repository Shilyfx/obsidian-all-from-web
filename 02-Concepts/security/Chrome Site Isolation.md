---
type: concept
domain: security
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - Chrome 站点隔离
  - Site Isolation
tags: []
related:
  - "[[Chromium Architecture]]"
  - "[[Browser]]"
  - "[[Same-Origin Policy]]"
  - "[[CORS]]"
  - "[[Browser Automation]]"
source_quality: authoritative
---

# Chrome Site Isolation

## 一句话解释

Chrome Site Isolation 是把不同站点的页面执行尽量隔离到不同渲染进程的安全架构，用来降低跨站数据被错误读取或被同一进程影响的风险。

## 与同源策略的区别

- [[Same-Origin Policy]] 是 Web 平台对脚本访问资源能力的规则；
- Site Isolation 是浏览器内部的进程和执行边界；
- [[CORS]] 是服务器通过响应头参与放宽跨源读取的机制；
- 三者相关，但不是同一个层次，也不能互相替代。

## 对爬虫和自动化的影响

- 多站点页面、iframe 和登录态需要明确目标页面和上下文；
- “在浏览器里能看到”不等于某个页面脚本可以直接读取跨站响应；
- 自动化框架需要区分 Page、Frame、Browser Context 和权限配置；
- 采集跨站数据时，应优先从 Network 证据和目标接口判断数据边界，而不是尝试任意绕过隔离。

## 怎么观察到它

1. 打开包含跨站 iframe 的页面。
2. 用 DevTools 查看 Frames、Network 和 Console。
3. 对照页面脚本访问、CORS 响应和最终 DOM 的差异。
4. 在自动化日志中记录 Page、Frame、URL 和上下文。

## 常见误区

- 关闭某些安全设置只能用于受控本地实验，不能作为生产采集方案；
- CORS 报错不等于服务器没有返回数据，可能只是页面脚本不能读取；
- 进程隔离不代表 Cookie、网络和浏览器级存储的所有行为都简单地按进程分开；
- 研究隔离机制不等于学习绕过安全边界。

## 进阶入口

- [[Chrome DevTools Protocol]]：观察 Target、Frame 和 Network；
- [[Chrome Storage]]：理解站点相关的状态数据；
- [[Browser Automation]]：在合法授权范围内设计上下文隔离；
- [[Distributed Crawler]]：多任务浏览器实例的资源和安全边界。

## 来源

- Chromium：[Site Isolation](https://www.chromium.org/developers/design-documents/site-isolation/)


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| Chrome Site Isolation | Chrome Site Isolation 是把不同站点的页面执行尽量隔离到不同渲染进程的安全架构，用来降低跨站数据被错误读取或被同一进程影响的风险。 | 当前笔记的核心概念 |
| Origin | 由 Scheme、Host、Port 共同定义的浏览器安全来源标识。 | 本笔记需要与它区分或建立连接 |
| Cookie | 浏览器按属性保存并在匹配请求中自动携带的状态数据。 | 本笔记需要与它区分或建立连接 |
| Session | 服务端为连续请求保存、通常由 Cookie ID 关联的状态。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 身份边界、最小权限、跨源读取、敏感状态和审计。 | 判断方案是否可靠 |

## 关系链

[[Chromium Architecture]] → [[Chrome Site Isolation]] → [[Browser]]；身份边界、最小权限、跨源读取、敏感状态和审计。

## 当前掌握状态

- 状态：seed
- 证据：已区分 Web 规则、服务器协商和浏览器进程边界。
- 下一步：完成一次跨站 iframe 的 Network、Console 和 DOM 对照实验。
