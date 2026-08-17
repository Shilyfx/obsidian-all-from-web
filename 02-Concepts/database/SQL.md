---
type: concept
domain: database
status: seed
level: 2
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases: []
tags: []
related:
  - "[[Database]]"
  - "[[Transaction]]"
  - "[[Index]]"
  - "[[Backend]]"
source_quality: mixed
---

# SQL

## 一句话解释

SQL 是与关系型数据库声明式交互的语言，用于查询、插入、修改和组织结构化数据。

## 它解决什么问题

应用需要表达复杂的数据筛选、连接、聚合和修改逻辑。SQL 描述“需要什么结果”，数据库负责选择执行计划。

## 它在系统中的位置

```text
[[Backend]]
→ SQL Query
→ [[Database]]
→ Rows / Aggregate
→ API Response
```

## 核心机制

常见层次包括 SELECT 查询、WHERE 过滤、JOIN 关联、GROUP BY 聚合、INSERT/UPDATE/DELETE 写入。参数应通过参数化查询传入，而不是字符串拼接。

## 一个最小例子

```sql
SELECT author_id, COUNT(*) AS total
FROM articles
WHERE published = true
GROUP BY author_id;
```

## 怎么观察到它

- 对照 API 输入和 SQL 参数；
- 查看执行计划；
- 比较有无 Index 时的查询耗时；
- 用边界数据验证 NULL、重复和空结果。

## 常见误区

- ORM 不是 SQL 的替代概念，最终通常仍会生成 SQL；
- 查询返回结果不代表写入已经提交；
- 只看代码不看执行计划，容易误判性能。

## 进阶入口

- JOIN 与 NULL 语义；
- CTE、Window Function；
- SQL Injection 与参数化；
- Query Planner；
- 分页和大数据量查询。

## 与已有知识的关系

- [[Database]] 提供执行环境；
- [[Transaction]] 决定多条 SQL 的提交边界；
- [[Index]] 影响查询计划和性能。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| SQL | SQL 是与关系型数据库声明式交互的语言，用于查询、插入、修改和组织结构化数据。 | 当前笔记的核心概念 |
| Schema | 描述表、字段、关系和约束的数据库结构定义。 | 本笔记需要与它区分或建立连接 |
| Query | 描述读取、修改、过滤或聚合数据的操作语句。 | 本笔记需要与它区分或建立连接 |
| Transaction | 把多个读写操作组织成一致性边界的机制。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 一致性、并发、索引成本、迁移和恢复。 | 判断方案是否可靠 |

## 关系链

[[Database]] → [[SQL]] → [[Transaction]]；一致性、并发、索引成本、迁移和恢复。

## 当前掌握状态

- 状态：seed
- 证据：已建立 SQL、数据库和后端的关系，尚未记录执行计划或边界查询。
- 下一步：将一个 API 查询拆成输入、SQL 和输出。
