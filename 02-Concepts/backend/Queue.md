---
type: concept
domain: backend
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - 消息队列
  - 任务队列
tags: []
related:
  - "[[Crawler Architecture]]"
  - "[[Request Scheduling]]"
  - "[[Distributed Crawler]]"
  - "[[Retry and Backoff]]"
  - "[[Transaction]]"
  - "[[Observability]]"
source_quality: mixed
---

# Queue

## 一句话解释

Queue 是在生产者和消费者之间暂存任务或消息的异步协调机制，用来解耦速度、削峰、重试和水平扩展。

## 爬虫中的位置

```text
URL Discovery
→ Queue / URL Frontier
→ Worker
→ HTTP Client / Chrome
→ Data Pipeline
→ Ack / Retry / Dead Letter
```

Queue 不是简单的“列表”。需要定义可见性、确认、重复投递、顺序、优先级、延迟、失败转移和持久化。

## 与爬虫调度的区别

- [[Request Scheduling]] 关注下一项任务何时、以什么优先级执行；
- Queue 提供跨进程或跨机器的传递和持久化能力；
- [[URL Frontier]] 还需要处理 URL 规范化、域范围和去重；
- [[Distributed Crawler]] 需要在队列、限速、幂等和状态之间建立一致边界。

## 常见误区

- 消息被取出不代表业务成功；
- 自动重试可能造成重复请求和重复写入；
- “恰好一次”通常需要业务幂等和持久化约束共同实现；
- 没有死信、可观测性和停止机制的队列会把故障放大。

## 进阶入口

- [[Retry and Backoff]]：失败任务的再次投递；
- [[Transaction]]：任务状态与数据写入的一致性；
- [[Observability]]：积压、延迟、失败和消费结果；
- [[Distributed Crawler]]：多 Worker 的分片和恢复。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| Queue | Queue 是在生产者和消费者之间暂存任务或消息的异步协调机制，用来解耦速度、削峰、重试和水平扩展。 | 当前笔记的核心概念 |
| Request | 客户端发给服务端的协议消息，包含目标、方法、Headers 和可选 Body。 | 本笔记需要与它区分或建立连接 |
| Response | 服务端返回的状态码、Headers 和 Body 组成的协议消息。 | 本笔记需要与它区分或建立连接 |
| Route | 把 Method 与 Path 映射到后端处理逻辑的入口。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 接口兼容、身份权限、错误语义、超时和事务边界。 | 判断方案是否可靠 |

## 关系链

[[Crawler Architecture]] → [[Queue]] → [[Request Scheduling]]；接口兼容、身份权限、错误语义、超时和事务边界。

## 当前掌握状态

- 状态：seed
- 证据：已区分队列传递、调度策略、URL Frontier 和业务幂等。
- 下一步：在本地实现带 ack、重试和死信的最小任务队列。
