---
type: concept
domain: crawler
status: seed
level: 2
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - 去重
tags: []
related:
  - "[[Crawler]]"
  - "[[URL]]"
  - "[[HTML Parser]]"
  - "[[Database]]"
source_quality: mixed
---

# Deduplication

## 一句话解释

Deduplication 是判断多个 URL、页面或记录是否代表同一对象，并避免重复抓取或重复保存的过程。

## 它解决什么问题

同一内容可能有不同查询参数、追踪参数、重定向 URL 或重复列表入口。没有去重，爬虫会浪费请求并污染数据。

## 它在系统中的位置

```text
URL Normalize
→ Crawl Key
→ Fetch / Parse
→ Record Identity
→ [[Database]] Unique Constraint
```

## 核心机制

至少要区分 URL 去重和实体去重。URL 规范化可以处理协议、大小写、尾斜杠和追踪参数；实体去重需要业务键、规范化字段或内容指纹。

## 一个最小例子

```text
/article/42?utm_source=a
/article/42?utm_source=b
```

如果 `utm_source` 不影响内容，两个 URL 可以映射到同一个抓取键，但不能未经验证就删除所有查询参数。

## 怎么观察到它

- 记录原始 URL、规范化 URL 和实体 ID；
- 构造同一页面的多个入口；
- 检查重复请求和数据库唯一约束；
- 对比字段变化是否真的代表新版本。

## 常见误区

- URL 相同不一定内容永远相同；
- 内容相似不一定是同一实体；
- 去重过强会丢数据，去重过弱会制造重复。

## 进阶入口

- Canonical URL；
- Bloom Filter；
- 内容哈希与近似去重；
- 增量抓取；
- 唯一键冲突和幂等写入。

## 与已有知识的关系

- [[URL]] 提供规范化对象；
- [[HTML Parser]] 提取实体字段；
- [[Database]] 负责唯一约束和持久化。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| Deduplication | Deduplication 是判断多个 URL、页面或记录是否代表同一对象，并避免重复抓取或重复保存的过程。 | 当前笔记的核心概念 |
| URL Frontier | 保存待抓取目标、优先级、去重状态和调度元数据的组件。 | 本笔记需要与它区分或建立连接 |
| HTTP Client | 负责建立连接、发送请求、接收响应并处理超时的组件。 | 本笔记需要与它区分或建立连接 |
| HTML Parser | 把响应 Body 转换为结构并抽取字段的组件。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 范围授权、去重、限速、重试、背压和结果可信度。 | 判断方案是否可靠 |

## 关系链

[[Crawler]] → [[Deduplication]] → [[URL]]；范围授权、去重、限速、重试、背压和结果可信度。

## 当前掌握状态

- 状态：seed
- 证据：已建立 URL 去重和实体去重的区别，尚未记录具体数据键。
- 下一步：为一个采集对象定义 URL Key 和 Entity Key。
