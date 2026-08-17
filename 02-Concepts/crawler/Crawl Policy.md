---
type: concept
domain: crawler
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - 抓取策略
  - 抓取边界
tags: []
related:
  - "[[Crawler]]"
  - "[[URL Frontier]]"
  - "[[Rate Limiting]]"
  - "[[HTTP Client]]"
source_quality: mixed
---

# Crawl Policy

## 一句话解释

Crawl Policy 是规定爬虫可以访问什么、何时访问、访问多少、如何保存和何时停止的规则集合。

## 它解决什么问题

采集不仅是技术问题，还涉及权限、服务条款、robots.txt、隐私、速率、数据保留和用户代理声明。没有策略，系统无法解释“为什么抓”和“为什么停”。

## 核心机制

策略可以按域名、路径、资源类型、身份、时间和预算表达：

```text
Allow / Deny
→ Rate / Concurrency
→ Data Scope
→ Retention / Deletion
```

robots.txt 是一个输入信号，不自动等于全部法律授权；还要检查条款、授权范围和敏感数据边界。

## 工程判断

把策略写成代码中的显式决策，并记录命中规则。不要把合规判断隐藏在一个“绕过限制”的工具开关里。

## 关键失败边界

- 规则匹配错误导致越界抓取；
- robots 更新后任务仍使用旧策略；
- 登录态把私人数据带入公开采集；
- 失败重试绕过了原有限速。

## 与已有知识的关系

- [[URL Frontier]] 在入队前执行范围判断；
- [[Rate Limiting]] 执行频率边界；
- [[HTTP Client]] 应保留 User-Agent、审计和停止信号。

## 进阶入口

- robots.txt RFC 9309；
- 授权抓取与凭据隔离；
- 敏感字段脱敏；
- 数据删除和保留周期；
- 多租户策略。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| Crawl Policy | Crawl Policy 是规定爬虫可以访问什么、何时访问、访问多少、如何保存和何时停止的规则集合。 | 当前笔记的核心概念 |
| URL Frontier | 保存待抓取目标、优先级、去重状态和调度元数据的组件。 | 本笔记需要与它区分或建立连接 |
| HTTP Client | 负责建立连接、发送请求、接收响应并处理超时的组件。 | 本笔记需要与它区分或建立连接 |
| HTML Parser | 把响应 Body 转换为结构并抽取字段的组件。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 范围授权、去重、限速、重试、背压和结果可信度。 | 判断方案是否可靠 |

## 关系链

[[Crawler]] → [[Crawl Policy]] → [[URL Frontier]]；范围授权、去重、限速、重试、背压和结果可信度。

## 当前掌握状态

- 状态：seed
- 证据：建立了技术策略与合规边界，尚未绑定到具体目标站点。
- 下一步：为一个授权采集任务写 Allow/Deny、速率和数据范围。
