---
type: concept
domain: crawler
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - 爬虫数据管道
tags: []
related:
  - "[[Crawler Architecture]]"
  - "[[HTML Parser]]"
  - "[[Deduplication]]"
  - "[[Database]]"
  - "[[SQL]]"
source_quality: mixed
---

# Data Pipeline

## 一句话解释

Data Pipeline 是把原始响应转成可验证、可去重、可保存和可重放数据的处理链。

## 它解决什么问题

解析出字段不等于数据可用。字段缺失、类型错误、结构漂移、重复记录和保存失败都会污染下游分析或 API。

## 系统位置

```text
Raw Response
→ Parse
→ Normalize
→ Validate
→ Deduplicate
→ Store / Export
```

```mermaid
flowchart LR
  A["Raw Response"] --> B["Parsed Fields"]
  B --> C["Normalized Record"]
  C --> D{"Valid?"}
  D -- "no" --> E["Quarantine / Dead Letter"]
  D -- "yes" --> F{"Duplicate?"}
  F -- "yes" --> G["Update / Skip"]
  F -- "no" --> H["Transaction / Store"]
  A -. "source evidence" .-> H
  H --> I["Metrics / Lineage"]
```

## 核心机制

每一步都应有输入输出和失败策略。原始响应、解析结果和规范化实体最好分层保存，避免只能依赖最终字段排查问题。

## 工程判断

清洗不是越多越好。不可逆转换应保留原值或版本；验证失败的记录应进入隔离区，而不是静默丢弃。

## 关键术语

| 术语 | 定义 | 处理边界 |
| --- | --- | --- |
| `Raw` | 未经业务转换的原始 Response、Body 或附件。 | 用于复现和审计，不应直接作为最终实体。 |
| `Parsed` | 从原始内容按结构提取出的字段集合。 | 可能仍包含空值、格式差异和语义错误。 |
| `Normalized` | 完成编码、日期、金额、URL 和枚举统一后的记录。 | 为校验、去重和查询提供稳定输入。 |
| `Schema` | 规定字段、类型、必填性和约束的数据结构。 | 是 OpenAPI、解析器和数据库之间的契约。 |
| `Quarantine` | 暂时隔离异常或不可信数据的区域。 | 保留失败样本，避免静默丢失。 |
| `Lineage` | 记录最终字段来自哪个 URL、响应、时间和处理版本。 | 让结果可以追溯和重放。 |

## 关系链

- [[HTML Parser]] 产生 Parsed Fields；
- Normalize 和 Schema Validation 形成可比较的实体；
- [[Deduplication]] 决定新建、更新或跳过；
- [[Transaction]] 和 [[Database]] 保证写入状态的一致性；
- [[Crawl Observability]] 记录每个阶段的数量、失败和质量指标。

## 关键失败边界

- 解析成功但字段语义错误；
- 日期、货币、编码转换错误；
- 去重键为空导致全量冲突；
- 数据库写入成功但原始证据丢失。

## 与已有知识的关系

- [[HTML Parser]] 负责结构提取；
- [[Deduplication]] 负责身份和重复；
- [[Database]] / [[SQL]] 负责持久化查询。

## 进阶入口

- Schema / Data Contract；
- 数据质量指标；
- Dead Letter / Quarantine；
- 版本化和血缘；
- 批量写入与幂等。

## 学习资料

- [Scrapy Item Pipeline](https://docs.scrapy.org/en/latest/topics/item-pipeline.html)：清洗、校验、丢弃和持久化的官方处理模型。

## 当前掌握状态

- 状态：seed
- 证据：建立了原始数据到实体的处理边界，尚未映射用户已有采集输出。
- 下一步：为一个爬虫定义 Raw、Parsed、Normalized、Stored 四种样本。
