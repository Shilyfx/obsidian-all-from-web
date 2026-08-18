---
type: concept
domain: database
status: seed
level: 2
created: 2026-08-17
updated: 2026-08-18
track: web-application
stage: 2
learning_state: later
aliases: []
tags: []
related:
  - "[[Backend]]"
  - "[[API]]"
source_quality: mixed
---

# Database

## 一句话解释

Database（数据库）是用于持久化保存、查询、修改和组织数据的系统。

## 它解决什么问题

仅把数据放在进程内存中，服务重启后就会丢失，也无法可靠地支持多个请求和多个用户。数据库提供持久化、查询和并发访问能力。

## 它在系统中的位置

```text
Client
→ [[API]]
→ [[Backend]]
→ Database
→ Backend
→ [[HTTP Response]]
```

## 核心机制

后端通常不会把数据库直接暴露给浏览器，而是：

```text
接收请求
→ 校验输入
→ 执行查询或写入
→ 将数据转换为应用对象
→ 返回 API 响应
```

关系型数据库常见概念包括 Table、Row、Column、Schema、Query、Index 和 Transaction。具体数据库产品只是这些能力的不同实现。

## 一个最小例子

```sql
SELECT id, title
FROM articles
WHERE published = true
ORDER BY id DESC;
```

后端可以把查询结果转换为 API 的 JSON，而不是让浏览器直接执行 SQL。

## 怎么观察到它

- 对照一个 API 请求和后端查询日志；
- 修改数据库中的一条记录，重新请求 API；
- 观察不存在记录、重复写入和非法输入时的响应；
- 比较查询前后的数据变化。

## 常见误区

- 数据库不是后端；后端负责控制访问、业务规则和数据转换。
- API 返回的数据结构不必等于数据库表结构。
- 查询成功不代表业务操作完整成功，写入可能还涉及事务和后续步骤。

## 进阶入口

- Index 与查询计划；
- Transaction 与隔离级别；
- Schema Migration；
- ORM 与原生 SQL 的边界；
- 连接池、锁和并发写入；
- N+1 查询与分页。

## 与已有知识的关系

- [[Backend]]：数据库通常由后端访问；
- [[API]]：数据库数据经过 API 暴露给客户端。

## 我的实验

- 待完成 Backend → Database → API 的最小读写实验。

## 我的实际使用

- 待接入 Web-Lab Stage 2。

## 我的未解决问题

- [ ] API 数据结构和数据库表结构为什么通常不完全相同？
- [ ] 哪些操作必须放在同一个事务中？


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| Database | Database（数据库）是用于持久化保存、查询、修改和组织数据的系统。 | 当前笔记的核心概念 |
| Schema | 描述表、字段、关系和约束的数据库结构定义。 | 本笔记需要与它区分或建立连接 |
| Query | 描述读取、修改、过滤或聚合数据的操作语句。 | 本笔记需要与它区分或建立连接 |
| Transaction | 把多个读写操作组织成一致性边界的机制。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 一致性、并发、索引成本、迁移和恢复。 | 判断方案是否可靠 |

## 关系链

[[Backend]] → [[Database]] → [[API]]；一致性、并发、索引成本、迁移和恢复。

## 当前掌握状态

- 状态：seed
- 证据：用户声明已有后端基础，尚未记录本仓库中的数据库读写证据。
- 下一步：将一个具体 API 的输入、查询和输出串起来。
