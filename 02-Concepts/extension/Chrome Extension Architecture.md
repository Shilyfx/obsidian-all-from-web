---
type: concept
domain: extension
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
track: web-application
stage: 6
learning_state: later
aliases:
  - Chrome 扩展架构
  - Chrome Extension
tags: []
related:
  - "[[Browser]]"
  - "[[DOM]]"
  - "[[Chrome Storage]]"
  - "[[Chrome DevTools Protocol]]"
  - "[[Browser Automation]]"
  - "[[Same-Origin Policy]]"
source_quality: authoritative
---

# Chrome Extension Architecture

## 一句话解释

Chrome Extension Architecture 是由 Manifest、扩展 Service Worker、Content Script、扩展页面和权限共同组成的浏览器内应用架构。

## 核心结构

```text
User / Chrome UI
├─ Popup / Options / DevTools Page
├─ Extension Service Worker
│  ├─ Browser Events
│  ├─ Storage / Tabs / Scripting APIs
│  └─ Message Routing
└─ Content Script
   ├─ Read / Modify Page DOM
   └─ Message to Service Worker
```

Content Script 运行在网页相关上下文中，可以读取或修改页面 DOM；Service Worker 负责事件驱动的后台逻辑，但不能直接访问页面 DOM。两者通常通过消息传递协作。

## 为什么放进 Web 和爬虫主线

扩展可以作为页面观察器、数据标注器、请求证据采集器或 Chrome 操作入口。它连接了 DOM、浏览器权限、页面状态、消息通信和网络观察，是理解“浏览器内应用”的重要分支。

## 与爬虫的边界

- 扩展适合用户正在浏览的页面和交互式采集；
- 后台爬虫适合可调度、可重试、可审计的大规模任务；
- 扩展可以把页面观察结果发送给后端，但必须明确权限、隐私和数据范围；
- 不应把扩展的用户会话或敏感 Cookie 自动上传到服务器。

## 怎么观察到它

1. 开发者模式加载一个最小扩展。
2. 在匹配页面注入 Content Script，读取一个明确的 DOM 节点。
3. 通过消息发送给 Extension Service Worker。
4. 在 Chrome Extensions 页面和 DevTools 中查看生命周期、权限和错误。

## 常见误区

- Content Script、页面脚本和 Service Worker 不是同一个 JavaScript 执行环境；
- 能读取 DOM 不代表拥有任意网络或浏览器权限；
- Service Worker 可能休眠和重新唤醒，不能只依赖内存状态；
- 扩展权限越大，数据泄露和发布审核风险越高。

## 进阶入口

- [[Chrome Storage]]：扩展配置和页面状态；
- [[Chrome Site Isolation]]：页面、扩展和跨站边界；
- [[Chrome DevTools Protocol]]：扩展调试和浏览器级观察；
- [[Browser Automation]]：扩展与自动化框架的职责分工；
- [[Crawl Observability]]：将页面观察结果转成采集证据。

## 来源

- Chrome for Developers：[Extensions](https://developer.chrome.com/docs/extensions)
- Chrome for Developers：[Message passing](https://developer.chrome.com/docs/extensions/develop/concepts/messaging)
- Chrome for Developers：[Content scripts](https://developer.chrome.com/docs/extensions/reference/manifest/content-scripts)


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| Chrome Extension Architecture | Chrome Extension Architecture 是由 Manifest、扩展 Service Worker、Content Script、扩展页面和权限共同组成的浏览器内应用架构。 | 当前笔记的核心概念 |
| Manifest | 声明扩展权限、入口脚本、匹配范围和资源的配置文件。 | 本笔记需要与它区分或建立连接 |
| Content Script | 在匹配网页上下文运行、可以观察页面 DOM 的扩展脚本。 | 本笔记需要与它区分或建立连接 |
| Extension Service Worker | 处理扩展消息、后台事件和生命周期的后台入口。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 权限、消息边界、页面生命周期、站点隔离和凭据保护。 | 判断方案是否可靠 |

## 关系链

[[Browser]] → [[Chrome Extension Architecture]] → [[DOM]]；权限、消息边界、页面生命周期、站点隔离和凭据保护。

## 当前掌握状态

- 状态：seed
- 证据：已建立 Manifest、Content Script、Service Worker、扩展页面和消息通信的关系。
- 下一步：制作一个只读取公开 DOM 并在本地显示结果的最小扩展，不接触真实 Cookie。
