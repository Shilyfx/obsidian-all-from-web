---
type: concept
domain: crawler
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - 爬虫可观测性
tags: []
related:
  - "[[Crawler Architecture]]"
  - "[[HTTP Client]]"
  - "[[Retry and Backoff]]"
  - "[[Data Pipeline]]"
  - "[[HTTP Response]]"
source_quality: mixed
---

# Crawl Observability

## 一句话解释

Crawl Observability 是通过日志、指标、追踪和样本证据回答“抓了什么、为什么失败、数据是否可信”的能力。

## 它解决什么问题

爬虫最危险的失败不是崩溃，而是安静地产生空数据、重复数据或过期数据。没有可观测性，吞吐数字无法证明结果正确。

## 核心机制

至少记录四组指标：

- 请求：成功率、状态码、延迟、大小、重试；
- 队列：深度、积压、年龄、丢弃和重复；
- 解析：字段缺失、结构版本、异常率；
- 数据：新增、更新、去重、写入失败和质量抽样。

每个请求和实体都应有可关联的 ID 或 URL Key，方便从最终记录回到原始响应。

```mermaid
flowchart LR
  A["Task ID"] --> B["Request Log"]
  A --> C["Queue Metrics"]
  A --> D["Parse Metrics"]
  A --> E["Storage Result"]
  B --> F["Trace Timeline"]
  C --> F
  D --> F
  E --> F
  F --> G["Failure Diagnosis / Quality Decision"]
```

## 关键术语

| 术语 | 定义 | 观测意义 |
| --- | --- | --- |
| `Log` | 记录单次事件上下文的结构化或文本记录。 | 解释某个 Request、Parse 或 Store 为什么失败。 |
| `Metric` | 随时间聚合的数值，例如成功率、延迟和积压。 | 判断趋势、SLO 和资源瓶颈。 |
| `Trace` | 将跨组件事件按 Trace ID 串成时间线。 | 连接 Queue、HTTP、Chrome、Parser 和 Database。 |
| `Cardinality` | 一个字段可能出现的不同值数量。 | URL、错误消息等高基数字段需要避免直接做指标标签。 |
| `Quality Signal` | 反映数据是否可信的信号，例如空结果率、字段缺失率。 | 防止只看 HTTP 成功率而误判采集成功。 |
| `Replay Evidence` | 可用于重新运行解析或定位问题的原始响应、截图和事件。 | 支持结果审计和结构变化排查。 |

## 关系链

- [[HTTP Client]] / [[HTTP Response]] 提供请求级事实；
- [[Chrome DevTools Protocol]] 提供浏览器级 Network、DOM、Runtime 事件；
- [[Data Pipeline]] 提供字段、校验、去重和写入质量；
- [[Observability]] 提供跨 Backend、Queue 和 Crawler 的统一日志、指标和 Trace 模型；
- 可观测性不是“记录更多日志”，而是让失败能回到具体阶段和证据。

## 关键失败边界

- 只监控请求成功率，不监控字段质量；
- 日志没有 URL、任务或请求 ID；
- 重试掩盖了真实失败率；
- 只保存最终数据，无法复现解析错误。

## 与已有知识的关系

- [[HTTP Client]] 和 [[HTTP Response]] 产生请求证据；
- [[Retry and Backoff]] 产生失败轨迹；
- [[Data Pipeline]] 产生字段和写入质量指标。

## 进阶入口

- OpenTelemetry；
- Crawl SLO；
- 数据质量断言；
- 采样原始响应；
- 告警去噪和失败聚类。

## 学习资料

- [Playwright Network](https://playwright.dev/docs/network)：浏览器请求、响应、路由和 WebSocket 事件可作为页面级观测来源。

## 当前掌握状态

- 状态：seed
- 证据：建立了请求、队列、解析和数据质量指标，尚未接入真实爬虫日志。
- 下一步：为一个采集任务列出最小指标和失败样本。
