---
type: concept
domain: crawler
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases: []
tags: []
related:
  - "[[Crawler Architecture]]"
  - "[[URL Frontier]]"
  - "[[Request Scheduling]]"
  - "[[Middleware]]"
  - "[[Data Pipeline]]"
  - "[[Deduplication]]"
source_quality: official
---

# Scrapy

## 一句话解释

Scrapy 是一个把 Spider、Engine、Scheduler、Downloader、Middleware 和 Item Pipeline 组合起来的 Python 爬虫框架。

## 它解决什么问题

当采集任务需要大量请求、回调、队列、去重、中间件、导出和暂停恢复时，手写脚本会重复实现大量基础设施。Scrapy 提供可扩展的工程骨架。

## 核心架构

```text
Spider
→ Engine
→ Scheduler
→ Downloader Middleware
→ Downloader
→ Response
→ Spider Callback
→ Item Pipeline
```

```mermaid
flowchart LR
  S["Spider"] --> E["Engine"]
  E --> Q["Scheduler"]
  Q --> E
  E --> M1["Downloader Middleware"]
  M1 --> D["Downloader"]
  D --> M2["Downloader Middleware"]
  M2 --> E
  E --> S
  S --> P["Item Pipeline"]
  S -.-> Q
```

阅读这张图时重点看两个回路：Request 回到 Scheduler，Response 回到 Spider；Item 则从 Spider 进入 Pipeline。它解释了为什么“请求继续发现”和“数据保存”是两条不同的工程路径。

Scheduler 负责保存和返回待处理 Request；优先级队列与 DupeFilter 影响顺序和重复；Item Pipeline 顺序处理清洗、校验、去重和存储。

## 关键术语

| 术语 | 定义 | 在 Scrapy 中的职责 |
| --- | --- | --- |
| `Engine` | 协调各组件数据流和生命周期的执行核心。 | 在 Spider、Scheduler、Downloader 和 Pipeline 之间转发对象。 |
| `Spider` | 描述起始请求、Response 解析和后续请求发现的用户代码。 | 产生 Item 和新的 Request。 |
| `Scheduler` | 接收、保存并按策略返回 Request 的组件。 | 实现队列、优先级、持久化和部分去重逻辑。 |
| `Downloader` | 执行 Request 并生成 Response 的组件。 | 负责实际网络获取，不负责业务字段解析。 |
| `Downloader Middleware` | 位于 Engine 和 Downloader 之间的请求/响应钩子。 | 修改、过滤、重试或记录网络交互。 |
| `Item Pipeline` | 顺序处理 Spider 产出 Item 的组件链。 | 清洗、校验、去重、存储或丢弃 Item。 |

## 关系链

- Request 路径：Spider → Engine → Scheduler → Downloader Middleware → Downloader；
- Response 路径：Downloader → Middleware → Engine → Spider；
- 数据路径：Spider → Item Pipeline → Export 或 Database；
- 新请求和 Item 的处理是两条不同路径，不能把“抓到页面”和“数据已入库”当成同一个成功信号。

## 工程判断

Scrapy 不会替你决定数据模型、授权边界、选择器质量或最终存储一致性。框架组件的顺序和 settings 是运行机制的一部分。

## 关键失败边界

- Downloader Middleware 顺序改变请求/响应；
- Scheduler 队列不持久化导致中断丢失；
- Pipeline 未启用或未返回 item；
- DupeFilter 与业务实体去重不一致。

## 与已有知识的关系

- [[URL Frontier]] 对应调度和待处理请求；
- [[Middleware]] 与 Scrapy Downloader Middleware 有相似但不完全相同的边界；
- [[Data Pipeline]] 对应 Item Pipeline 的数据处理链。

## 进阶入口

- JOBDIR 与暂停恢复；
- Downloader Middleware；
- Spider Middleware；
- Signals、Extensions、Item Exporters；
- 自定义 Scheduler、DupeFilter 和 Download Handler。

## 官方来源

- [Scrapy Architecture overview](https://docs.scrapy.org/en/latest/topics/architecture.html)
- [Scrapy Scheduler](https://docs.scrapy.org/en/latest/topics/scheduler.html)
- [Scrapy Item Pipeline](https://docs.scrapy.org/en/latest/topics/item-pipeline.html)
- [Scrapy Downloader Middleware](https://docs.scrapy.org/en/latest/topics/downloader-middleware.html)

## 当前掌握状态

- 状态：seed
- 证据：建立了 Scrapy 组件与通用爬虫架构的映射，尚未审计用户已有 Scrapy 项目。
- 下一步：画出一个 Scrapy 项目的 Request 和 Item 生命周期。
