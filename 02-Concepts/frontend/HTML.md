---
type: concept
domain: frontend
status: seed
level: 2
created: 2026-08-17
updated: 2026-08-18
learning_state: later
aliases: []
tags: []
related:
  - "[[Browser]]"
  - "[[DOM]]"
  - "[[Crawler]]"
source_quality: mixed
---

# HTML

## 一句话解释

HTML 是描述网页文档结构和语义的标记语言，浏览器会把它解析成 DOM。

## 它解决什么问题

浏览器需要一种稳定格式表达标题、段落、链接、表单、图片和文档层级。HTML 提供结构，但不负责完整的视觉样式和业务逻辑。

## 它在系统中的位置

```text
[[HTTP Response]] Body
→ HTML Parser
→ DOM
→ Browser Rendering
```

## 核心机制

HTML 源码是文本，DOM 是浏览器解析后的对象树。标签、属性和嵌套关系会影响 DOM 结构；无效标记可能被浏览器修正，因此源码和最终 DOM 不一定相同。

## 一个最小例子

```html
<article id="post-1">
  <h1>Title</h1>
  <a href="/next">Next</a>
</article>
```

## 怎么观察到它

- DevTools → Elements 查看最终 DOM；
- View Source 或 Network → Response 查看原始 HTML；
- 比较两者，确认 JavaScript 是否修改了结构。

## 常见误区

- HTML 不是 DOM；HTML 是输入文本，DOM 是浏览器构建的运行时结构。
- 页面上看到的元素不一定来自初始 HTML，可能由 JavaScript 后续创建。
- 爬虫能否直接解析 HTML，取决于数据是否已经出现在 Response 中。

## 进阶入口

- 语义化标签与可访问性；
- 表单提交与默认行为；
- `defer`、`async` 与脚本加载；
- HTML Parser 容错和结构修正；
- SSR、CSR 与 Hydration。

## 与已有知识的关系

- [[Browser]] 解析和渲染 HTML；
- [[DOM]] 是 HTML 在浏览器中的结构表示；
- [[Crawler]] 需要判断目标数据是否存在于 HTML Response。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| HTML | HTML 是描述网页文档结构和语义的标记语言，浏览器会把它解析成 DOM。 | 当前笔记的核心概念 |
| HTML | 描述文档结构和语义的标记语言，浏览器据此构造 DOM。 | 本笔记需要与它区分或建立连接 |
| DOM | HTML 解析后的运行时文档树，脚本可以读取和修改它。 | 本笔记需要与它区分或建立连接 |
| JavaScript Runtime | 解析、执行 JavaScript 并调度异步任务的运行环境。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 源代码与运行时结果的差异、事件顺序、性能和可访问性。 | 判断方案是否可靠 |

## 关系链

[[Browser]] → [[HTML]] → [[DOM]]；源代码与运行时结果的差异、事件顺序、性能和可访问性。

## 当前掌握状态

- 状态：seed
- 证据：建立基础与渲染边界，尚未记录用户对源码和 DOM 的对照观察。
- 下一步：比较一个页面的原始 HTML 与 Elements 中的 DOM。
