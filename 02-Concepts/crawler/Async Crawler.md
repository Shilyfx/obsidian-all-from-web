---
type: concept
domain: crawler
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - 异步爬虫
tags: []
related:
  - "[[Crawler Architecture]]"
  - "[[HTTP Client]]"
  - "[[Request Scheduling]]"
  - "[[Rate Limiting]]"
  - "[[Data Pipeline]]"
source_quality: mixed
---

# Async Crawler

## 一句话解释

Async Crawler 使用异步 I/O 在等待网络响应时推进其他任务，以提高 I/O 密集型采集的资源利用率。

## 它解决什么问题

同步请求在等待网络时占住执行线程。异步模型可以用较少线程管理大量等待中的请求，但会把取消、背压、异常和共享状态变复杂。

## 系统位置

```text
Scheduler
→ Async Tasks
→ HTTP Client
→ Response Await
→ Parse / Pipeline
```

```mermaid
flowchart LR
  A["Scheduler"] --> B["Bounded Task Group"]
  B --> C["In-flight Requests"]
  C --> D["Responses"]
  D --> E["Parse / Pipeline"]
  E --> F["Ack / New Requests"]
  F --> A
  G["Semaphore + Per-host Limit"] -.-> B
  H["Backpressure"] -.-> E
```

## 核心机制

异步不是无限并发。必须有 Semaphore、Per-host limit、连接池、超时、取消和队列背压；解析或数据库写入等 CPU/阻塞工作可能需要线程或进程隔离。

## 工程判断

先测瓶颈再异步化。若瓶颈是解析、数据库或目标站点限速，单纯增加 async task 不会提高端到端性能。

## 关键失败边界

- 任务异常被吞掉；
- 取消时连接和文件句柄未释放；
- 队列无限增长；
- 异步代码调用阻塞库导致事件循环卡住。

## 与已有知识的关系

- [[HTTP Client]] 提供异步请求；
- [[Request Scheduling]] 控制任务产生；
- [[Rate Limiting]] 防止并发失控；
- [[Data Pipeline]] 需要背压和批量写入。

## 进阶入口

- Event Loop；
- TaskGroup 与结构化并发；
- Backpressure；
- Async DB Driver；
- CPU-bound 解析的进程模型。

## 学习资料

- [Scrapy Architecture overview](https://docs.scrapy.org/en/latest/topics/architecture.html)：理解事件驱动网络和组件之间的非阻塞数据流。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| Async Crawler | Async Crawler 使用异步 I/O 在等待网络响应时推进其他任务，以提高 I/O 密集型采集的资源利用率。 | 当前笔记的核心概念 |
| URL Frontier | 保存待抓取目标、优先级、去重状态和调度元数据的组件。 | 本笔记需要与它区分或建立连接 |
| HTTP Client | 负责建立连接、发送请求、接收响应并处理超时的组件。 | 本笔记需要与它区分或建立连接 |
| HTML Parser | 把响应 Body 转换为结构并抽取字段的组件。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 范围授权、去重、限速、重试、背压和结果可信度。 | 判断方案是否可靠 |

## 关系链

[[Crawler Architecture]] → [[Async Crawler]] → [[HTTP Client]]；范围授权、去重、限速、重试、背压和结果可信度。

## 当前掌握状态

- 状态：seed
- 证据：建立了异步 I/O、并发和背压关系，尚未记录基准测试。
- 下一步：对比同步、受控异步和无限并发的端到端指标。
