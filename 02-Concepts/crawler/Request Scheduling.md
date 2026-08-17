---
type: concept
domain: crawler
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - 请求调度
tags: []
related:
  - "[[Crawler Architecture]]"
  - "[[URL Frontier]]"
  - "[[Rate Limiting]]"
  - "[[Retry and Backoff]]"
  - "[[Async Crawler]]"
source_quality: mixed
---

# Request Scheduling

## 一句话解释

Request Scheduling 决定哪些待处理请求在什么时间、以什么优先级和并发度被送入下载器。

## 它解决什么问题

爬虫的吞吐、站点公平性、数据时效和恢复能力都受调度影响。只用一个线程顺序抓取或无限并发都无法满足复杂任务。

## 系统位置

```text
[[URL Frontier]]
→ Request Scheduling
→ [[HTTP Client]] / Browser
→ Response Event
→ New Requests
```

```mermaid
stateDiagram-v2
  [*] --> Ready
  Ready --> Running: priority + host window
  Running --> Success: response accepted
  Running --> RetryWait: retryable failure
  Running --> Failed: permanent failure
  RetryWait --> Ready: backoff elapsed
  Success --> Ready: new requests discovered
  Failed --> [*]
```

## 核心机制

调度维度包括优先级、深度、Host、下次允许时间、重试次数、资源预算和任务截止时间。调度器还要处理取消、超时、租约过期和崩溃恢复。

## 工程判断

“并发数”不是唯一性能参数。连接池、服务器响应时间、解析速度、数据库写入和下游限速共同决定端到端吞吐。

## 关键失败边界

- 高优先级任务饿死低优先级任务；
- 一个慢 Host 阻塞全局；
- 重试任务挤占新任务；
- 任务完成但新发现 URL 没有入队。

## 与已有知识的关系

- [[URL Frontier]] 保存可调度对象；
- [[Rate Limiting]] 和 [[Retry and Backoff]] 限制发送节奏；
- [[Async Crawler]] 提供并发执行模型。

## 进阶入口

- 优先级反转；
- Per-host fairness；
- 任务租约与可见性超时；
- 动态预算；
- 分布式调度和一致性。

## 学习资料

- [Scrapy Scheduler](https://docs.scrapy.org/en/latest/topics/scheduler.html)：作为请求队列、优先级和持久化调度的具体实现参照。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| Request Scheduling | Request Scheduling 决定哪些待处理请求在什么时间、以什么优先级和并发度被送入下载器。 | 当前笔记的核心概念 |
| URL Frontier | 保存待抓取目标、优先级、去重状态和调度元数据的组件。 | 本笔记需要与它区分或建立连接 |
| HTTP Client | 负责建立连接、发送请求、接收响应并处理超时的组件。 | 本笔记需要与它区分或建立连接 |
| HTML Parser | 把响应 Body 转换为结构并抽取字段的组件。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 范围授权、去重、限速、重试、背压和结果可信度。 | 判断方案是否可靠 |

## 关系链

[[Crawler Architecture]] → [[Request Scheduling]] → [[URL Frontier]]；范围授权、去重、限速、重试、背压和结果可信度。

## 当前掌握状态

- 状态：seed
- 证据：建立了调度决策维度，尚未记录实际队列行为。
- 下一步：画出一个请求从入队到完成/重试的状态机。
