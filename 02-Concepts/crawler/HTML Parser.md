---
type: concept
domain: crawler
status: seed
level: 2
created: 2026-08-17
updated: 2026-08-18
track: web-application
stage: 4
learning_state: later
aliases:
  - HTML 解析器
tags: []
related:
  - "[[Crawler]]"
  - "[[HTML]]"
  - "[[DOM]]"
  - "[[HTTP Response]]"
source_quality: mixed
---

# HTML Parser

## 一句话解释

HTML Parser 把 HTML 文本解析成可查询的结构，供爬虫提取链接、文本、属性和表格数据。

## 它解决什么问题

字符串切割无法可靠处理嵌套、实体、属性和格式错误。解析器提供结构化节点和选择器。

## 它在系统中的位置

```text
[[HTTP Response]] Body
→ HTML Parser
→ Node Tree
→ Extract / Normalize
→ [[Crawler]] Storage
```

```mermaid
flowchart LR
  A["Response Body"] --> B["Decode / Tokenize"]
  B --> C["Node Tree"]
  C --> D["CSS Selector / XPath"]
  D --> E["Raw Fields"]
  E --> F["Normalize / Schema Validate"]
  F --> G["Data Pipeline"]
```

## 核心机制

解析、选择、清洗和业务映射是不同步骤。CSS Selector、XPath 或 DOM API 负责定位；规范化负责空白、编码、日期和链接；业务映射负责字段含义。

## 一个最小例子

对列表页先选择 `article` 节点，再分别提取标题、链接和时间，不要直接用一个正则表达式猜整个 HTML 结构。

## 怎么观察到它

- 保存原始 Response；
- 在浏览器 Elements 中确认选择器；
- 用解析器运行同一选择器；
- 对缺失字段、嵌套结构和编码异常做测试。

## 常见误区

- 浏览器最终 DOM 可能不是爬虫收到的 HTML；
- 选择器能匹配当前页面不代表结构长期稳定；
- 解析成功不代表字段语义正确。

## 进阶入口

- 容错解析与结构漂移；
- XPath 与 CSS Selector；
- 编码、实体和相对 URL；
- Schema 校验；
- 解析失败监控。

## 学习资料

- [MDN How browsers work](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/How_browsers_work)：理解浏览器解析 HTML 形成 DOM 的过程，并与爬虫侧解析结果对照。

## 与已有知识的关系

- [[HTML]] 定义被解析的文档结构；
- [[DOM]] 是浏览器侧相近的结构模型；
- [[Crawler]] 负责请求、解析、去重和保存。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| HTML Parser | HTML Parser 把 HTML 文本解析成可查询的结构，供爬虫提取链接、文本、属性和表格数据。 | 当前笔记的核心概念 |
| URL Frontier | 保存待抓取目标、优先级、去重状态和调度元数据的组件。 | 本笔记需要与它区分或建立连接 |
| HTTP Client | 负责建立连接、发送请求、接收响应并处理超时的组件。 | 本笔记需要与它区分或建立连接 |
| HTML Parser | 把响应 Body 转换为结构并抽取字段的组件。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 范围授权、去重、限速、重试、背压和结果可信度。 | 判断方案是否可靠 |

## 关系链

[[Crawler]] → [[HTML Parser]] → [[HTML]]；范围授权、去重、限速、重试、背压和结果可信度。

## 当前掌握状态

- 状态：seed
- 证据：已建立 Response、解析和字段映射的边界，尚未记录真实页面选择器。
- 下一步：保存一个页面 Response 并完成三字段提取。
