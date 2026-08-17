---
type: concept
domain: crawler
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - 增量抓取
tags: []
related:
  - "[[Crawler Architecture]]"
  - "[[Data Pipeline]]"
  - "[[Deduplication]]"
  - "[[HTTP Caching]]"
  - "[[Database]]"
source_quality: mixed
---

# Incremental Crawling

## 一句话解释

Incremental Crawling 只抓取自上次成功检查以来可能新增、修改或删除的数据，而不是每次全量重跑。

## 它解决什么问题

全量抓取成本高、重复多、失败恢复慢。增量策略可以减少请求和写入，但需要可靠的变化判断和状态记录。

## 核心机制

变化信号可能来自更新时间、版本号、ETag、Last-Modified、列表游标、内容哈希或站点业务状态。抓取系统需要保存上次检查点和结果版本。

## 一个最小例子

```text
保存 last_seen_id / last_modified
→ 下次只请求新范围
→ 对已有实体执行 upsert
→ 对消失实体执行明确状态处理
```

## 关键失败边界

- 来源排序变化导致漏项；
- 更新时间不可靠；
- 删除记录无法被发现；
- 检查点在保存前更新导致数据缺口。

## 与已有知识的关系

- [[Data Pipeline]] 保存版本和状态；
- [[Deduplication]] 避免重复实体；
- [[HTTP Caching]] 提供部分变更信号；
- [[Database]] 保存检查点和历史。

## 进阶入口

- CDC 与事件驱动；
- Snapshot + Delta；
- 游标分页一致性；
- Upsert 与幂等；
- 删除检测和 tombstone。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| Incremental Crawling | Incremental Crawling 只抓取自上次成功检查以来可能新增、修改或删除的数据，而不是每次全量重跑。 | 当前笔记的核心概念 |
| URL Frontier | 保存待抓取目标、优先级、去重状态和调度元数据的组件。 | 本笔记需要与它区分或建立连接 |
| HTTP Client | 负责建立连接、发送请求、接收响应并处理超时的组件。 | 本笔记需要与它区分或建立连接 |
| HTML Parser | 把响应 Body 转换为结构并抽取字段的组件。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 范围授权、去重、限速、重试、背压和结果可信度。 | 判断方案是否可靠 |

## 关系链

[[Crawler Architecture]] → [[Incremental Crawling]] → [[Data Pipeline]]；范围授权、去重、限速、重试、背压和结果可信度。

## 当前掌握状态

- 状态：seed
- 证据：建立了全量、增量和检查点关系，尚未记录实际数据源的变化信号。
- 下一步：为一个数据源选择可验证的增量键。
