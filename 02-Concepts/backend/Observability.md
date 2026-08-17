---
type: concept
domain: backend
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - 可观测性
  - Observability
tags: []
related:
  - "[[Backend]]"
  - "[[HTTP Request]]"
  - "[[HTTP Response]]"
  - "[[Queue]]"
  - "[[Crawl Observability]]"
  - "[[Chrome DevTools Protocol]]"
source_quality: mixed
---

# Observability

## 一句话解释

Observability 是通过日志、指标、Trace 和结构化事件，从系统外部行为推断系统内部状态的工程能力。

## 爬虫和 Web 系统需要观察什么

```text
Request
→ Queue Wait
→ Network / Browser Time
→ Parse
→ Validation
→ Storage
→ Final Outcome
```

至少要能回答：任务在哪里、当前状态是什么、耗时在哪里、失败原因是什么、是否可以安全重试、结果是否写入。

## 三类信号

- Logs：单次任务的上下文和错误原因；
- Metrics：成功率、延迟、吞吐、队列积压、解析空结果率；
- Traces：跨 Queue、Backend、HTTP Client、Chrome 和 Database 的时间线。

## 与 Chrome 的连接

CDP、DevTools、自动化 Trace 和截图可以提供页面级证据；后端 Trace ID 则把浏览器请求、接口响应和数据落库串起来。没有关联 ID，前端看到的错误和后端日志往往无法对齐。

## 常见误区

- 打印大量文本不等于可观测；
- 只记录异常，不记录成功路径，无法计算失败率；
- 日志中写入 Cookie、Token 或个人数据会制造新的安全问题；
- 指标没有定义窗口、分母和采样范围，容易产生错误结论。

## 进阶入口

- [[Crawl Observability]]：爬虫专用采集证据；
- [[Queue]]：积压和消费延迟；
- [[Chrome DevTools Protocol]]：浏览器级事件；
- [[Transaction]]：写入和状态转换的审计边界。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| Observability | Observability 是通过日志、指标、Trace 和结构化事件，从系统外部行为推断系统内部状态的工程能力。 | 当前笔记的核心概念 |
| Request | 客户端发给服务端的协议消息，包含目标、方法、Headers 和可选 Body。 | 本笔记需要与它区分或建立连接 |
| Response | 服务端返回的状态码、Headers 和 Body 组成的协议消息。 | 本笔记需要与它区分或建立连接 |
| Route | 把 Method 与 Path 映射到后端处理逻辑的入口。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 接口兼容、身份权限、错误语义、超时和事务边界。 | 判断方案是否可靠 |

## 关系链

[[Backend]] → [[Observability]] → [[HTTP Request]]；接口兼容、身份权限、错误语义、超时和事务边界。

## 当前掌握状态

- 状态：seed
- 证据：已建立日志、指标、Trace 与爬虫阶段的映射。
- 下一步：为一个本地采集任务定义任务 ID、阶段耗时、失败原因和结果计数。
