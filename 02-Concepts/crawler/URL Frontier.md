---
type: concept
domain: crawler
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - URL Frontier
  - URL 前沿队列
tags: []
related:
  - "[[Crawler Architecture]]"
  - "[[URL]]"
  - "[[Request Scheduling]]"
  - "[[Deduplication]]"
  - "[[Rate Limiting]]"
source_quality: mixed
---

# URL Frontier

## 一句话解释

URL Frontier 是爬虫保存、筛选、排序和分发待抓 URL 的动态集合。

## 它解决什么问题

爬虫不是发现一个 URL 就立即请求。需要控制优先级、域名公平性、重复、延迟、失败重试、预算和暂停恢复。

## 系统位置

```text
Parser / Seed
→ Normalize URL
→ Deduplicate
→ URL Frontier
→ Scheduler
→ Downloader
```

```mermaid
flowchart LR
  A["Seed / Parser"] --> B["Normalize URL"]
  B --> C{"Duplicate?"}
  C -- "yes" --> X["Drop / Record"]
  C -- "no" --> D["Policy Check"]
  D -- "deny" --> Y["Reject / Audit"]
  D -- "allow" --> E["Per-host Queue"]
  E --> F["Global Priority"]
  F --> G["Rate Limit Window"]
  G --> H["Downloader"]
  H -. "retry / new links" .-> B
```

## 核心机制

Frontier 通常至少包含：

- URL 或规范化 Crawl Key；
- 优先级、发现时间、来源页面；
- Host / Domain 分组；
- 下次可请求时间；
- 尝试次数和上次错误；
- 状态和租约信息。

## 工程判断

全局 FIFO 不能解决站点公平性；全局优先级也可能让单一域名占满连接。实际设计经常需要“全局优先级 + 域名级限速 + 每域名队列”。

## 关键术语

| 术语 | 定义 | 与 Frontier 的关系 |
| --- | --- | --- |
| `Crawl Key` | 用于判断一个待抓任务身份的规范化键。 | 比原始 URL 更适合去重和恢复。 |
| `Host Fairness` | 避免一个 Host 占满全局请求资源的公平调度原则。 | 通常通过 Per-host Queue 和限速实现。 |
| `Retry Window` | 任务允许再次尝试的时间范围。 | 防止失败任务立即形成请求风暴。 |
| `Lease` | Worker 临时占有任务的时间窗口。 | 支持崩溃后恢复和重复执行控制。 |
| `Budget` | 对 URL 数量、深度、时间或资源消耗设定的上限。 | 决定 Frontier 何时停止接收或发出任务。 |

## 关系链

- [[URL]] 提供原始地址，规范化过程生成 Crawl Key；
- [[Deduplication]] 判断是否已经处理或排队；
- [[Crawl Policy]] 决定范围与 Budget；
- [[Request Scheduling]] 消费 Frontier，[[Rate Limiting]] 决定 Host 当前是否可发送；
- 失败任务通过 [[Retry and Backoff]] 返回 Frontier，而不是直接绕过调度器。

## 关键失败边界

- URL 规范化过强会漏抓；
- 去重键设计错误会重复抓或误删；
- 重试请求没有回到正确时间窗口会造成请求风暴；
- 只存内存队列会无法断点恢复。

## 与已有知识的关系

- [[URL]] 提供地址语义；
- [[Deduplication]] 决定是否加入；
- [[Request Scheduling]] 决定何时取出；
- [[Rate Limiting]] 决定是否允许发送。

## 进阶入口

- 优先级队列和深度优先/广度优先；
- 持久化队列与租约；
- Host fairness；
- Robots / Policy 过滤；
- 大规模 Frontier 的分片。

## 学习资料

- [Scrapy Scheduler](https://docs.scrapy.org/en/latest/topics/scheduler.html)：观察请求如何进入队列、按优先级返回，并与持久化和去重结合。

## 当前掌握状态

- 状态：seed
- 证据：建立了 URL 集合和调度状态的区别，尚未映射到具体队列实现。
- 下一步：为一个采集任务定义 URL Key、优先级、重试和暂停状态。
