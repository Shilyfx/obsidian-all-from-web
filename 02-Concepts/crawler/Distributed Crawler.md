---
type: concept
domain: crawler
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - 分布式爬虫
tags: []
related:
  - "[[Crawler Architecture]]"
  - "[[URL Frontier]]"
  - "[[Request Scheduling]]"
  - "[[Rate Limiting]]"
  - "[[Database]]"
source_quality: mixed
---

# Distributed Crawler

## 一句话解释

Distributed Crawler 将 Frontier、下载、解析或数据处理拆到多个执行节点，以扩大吞吐或隔离资源。

## 它解决什么问题

单机 CPU、网络、连接数、磁盘或任务时限成为瓶颈时，可以通过分片和并行扩展。但分布式会引入重复、租约、顺序、失败恢复和一致性问题。

## 核心机制

```text
Central / Sharded Frontier
→ Worker Lease
→ Fetch / Parse
→ Idempotent Store
→ Ack / Retry / Dead Letter
```

分布式系统必须定义任务所有权、租约过期、重复执行、消息确认和幂等写入，而不是简单启动多个进程。

```mermaid
flowchart LR
  A["Shared / Sharded Frontier"] --> B["Lease Task"]
  B --> C["Worker A"]
  B --> D["Worker B"]
  C --> E["Fetch / Parse"]
  D --> E
  E --> F["Idempotent Store"]
  F --> G["Ack"]
  F --> H["Retry / Dead Letter"]
  I["Global Host Rate Limit"] -.-> C
  I -.-> D
```

## 工程判断

先解决单机架构的状态、可观测性和恢复，再决定是否分布式。很多采集任务真正的瓶颈是目标站点限速或数据质量，不是 CPU。

## 关键失败边界

- worker 崩溃导致任务永久丢失；
- 租约过期造成重复抓取；
- 分片规则让同一 Host 失去限速；
- 最终写入不幂等造成重复实体。

## 与已有知识的关系

- [[URL Frontier]] 需要分片或共享；
- [[Request Scheduling]] 管理 worker 任务；
- [[Rate Limiting]] 必须在全局或 Host 维度保持一致；
- [[Database]] 承担状态和幂等约束。

## 进阶入口

- Kafka / Redis Streams / 队列；
- Lease 与 Visibility Timeout；
- Exactly-once 的现实边界；
- 分片再平衡；
- 跨节点数据血缘。

## 学习资料

- [Scrapy Architecture overview](https://docs.scrapy.org/en/latest/topics/architecture.html)：先理解单个 Engine 的职责，再判断哪些状态值得拆到分布式组件。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| Distributed Crawler | Distributed Crawler 将 Frontier、下载、解析或数据处理拆到多个执行节点，以扩大吞吐或隔离资源。 | 当前笔记的核心概念 |
| URL Frontier | 保存待抓取目标、优先级、去重状态和调度元数据的组件。 | 本笔记需要与它区分或建立连接 |
| HTTP Client | 负责建立连接、发送请求、接收响应并处理超时的组件。 | 本笔记需要与它区分或建立连接 |
| HTML Parser | 把响应 Body 转换为结构并抽取字段的组件。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 范围授权、去重、限速、重试、背压和结果可信度。 | 判断方案是否可靠 |

## 关系链

[[Crawler Architecture]] → [[Distributed Crawler]] → [[URL Frontier]]；范围授权、去重、限速、重试、背压和结果可信度。

## 当前掌握状态

- 状态：seed
- 证据：建立了分布式爬虫的新增复杂度，尚未进行成本收益判断。
- 下一步：先画单机状态，再标出需要分布式的瓶颈。
