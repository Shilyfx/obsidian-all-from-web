---
type: concept
domain: crawler
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - 重试与退避
tags: []
related:
  - "[[HTTP Client]]"
  - "[[Request Scheduling]]"
  - "[[Rate Limiting]]"
  - "[[Crawl Observability]]"
source_quality: mixed
---

# Retry and Backoff

## 一句话解释

Retry and Backoff 是根据失败类型决定是否再次尝试，并逐渐拉长重试间隔的可靠性机制。

## 它解决什么问题

网络抖动、临时 5xx、连接超时和限流不应立刻让任务失败；但盲目重试会放大故障、重复写入和触发封禁。

## 核心机制

先分类错误，再决定策略：

```text
可重试：连接错误、部分超时、临时 5xx、429
谨慎重试：重定向循环、响应截断、解析失败
通常不重试：明确 400、权限错误、非法参数
```

退避可使用指数退避加随机抖动，并设置最大次数、最大延迟和总预算。

```mermaid
flowchart LR
  A["Request failed"] --> B{"Classify error"}
  B -- "retryable" --> C["attempt + 1"]
  C --> D["exponential backoff + jitter"]
  D --> E{"Budget left?"}
  E -- "yes" --> F["requeue"]
  E -- "no" --> G["dead letter / manual review"]
  B -- "permanent" --> G
```

## 工程判断

GET 通常比有副作用的 POST 更容易安全重试，但最终仍取决于 API 幂等性。重试必须携带 attempt、cause 和 correlation id，才能解释真实流量。

## 关键失败边界

- 429 任务同时醒来形成惊群；
- 连接超时但服务器已处理请求；
- 重试成功却重复写入；
- 达到上限后没有进入失败队列。

## 与已有知识的关系

- [[HTTP Client]] 产生底层错误；
- [[Rate Limiting]] 约束重试节奏；
- [[Crawl Observability]] 记录原因、次数和最终结果。

## 进阶入口

- Circuit Breaker；
- Retry Budget；
- Dead Letter Queue；
- 幂等键；
- 失败分级和人工复核。

## 学习资料

- [Scrapy Downloader Middleware](https://docs.scrapy.org/en/latest/topics/downloader-middleware.html)：观察请求、响应和异常处理点如何接入下载流程。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| Retry and Backoff | Retry and Backoff 是根据失败类型决定是否再次尝试，并逐渐拉长重试间隔的可靠性机制。 | 当前笔记的核心概念 |
| URL Frontier | 保存待抓取目标、优先级、去重状态和调度元数据的组件。 | 本笔记需要与它区分或建立连接 |
| HTTP Client | 负责建立连接、发送请求、接收响应并处理超时的组件。 | 本笔记需要与它区分或建立连接 |
| HTML Parser | 把响应 Body 转换为结构并抽取字段的组件。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 范围授权、去重、限速、重试、背压和结果可信度。 | 判断方案是否可靠 |

## 关系链

[[HTTP Client]] → [[Retry and Backoff]] → [[Request Scheduling]]；范围授权、去重、限速、重试、背压和结果可信度。

## 当前掌握状态

- 状态：seed
- 证据：建立了错误分类和退避边界，尚未记录一次重试时间序列。
- 下一步：为一个 API/页面请求定义可重试错误表。
