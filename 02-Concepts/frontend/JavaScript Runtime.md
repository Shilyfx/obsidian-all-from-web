---
type: concept
domain: frontend
status: seed
level: 2
created: 2026-08-17
updated: 2026-08-18
learning_state: later
aliases:
  - JavaScript 运行时
tags: []
related:
  - "[[Browser]]"
  - "[[DOM]]"
  - "[[Fetch API]]"
  - "[[Chrome DevTools]]"
source_quality: mixed
---

# JavaScript Runtime

## 一句话解释

JavaScript Runtime 是执行 JavaScript 代码并提供对象、事件和异步能力的运行环境；浏览器运行时还提供 DOM、Fetch 等 Web API。

## 它解决什么问题

JavaScript 语言本身不包含网页、网络请求或定时器。运行时把语言执行器与宿主环境能力连接起来，使脚本能够响应事件、修改页面和发起请求。

## 它在系统中的位置

```text
Browser
→ JavaScript Runtime
→ DOM / Web APIs / Event System
→ Page Behavior
```

## 核心机制

需要区分三层：

- JavaScript 语言：变量、函数、对象、Promise；
- Runtime Engine：执行代码和管理内存；
- Browser Web APIs：DOM、Fetch、Timers、Storage 等。

异步 API 通常先登记任务，完成后把回调或 Promise continuation 放回事件循环可处理的队列。

## 一个最小例子

```js
console.log('A');
setTimeout(() => console.log('B'), 0);
console.log('C');
```

通常先看到 `A`、`C`，再看到 `B`。重点不是记顺序，而是理解定时器回调不会插入当前同步执行栈。

## 怎么观察到它

- Console 执行同步和异步代码；
- Sources 设置断点；
- Performance 观察任务和长任务；
- Network 关联 Fetch 调用与响应完成时间。

## 常见误区

- JavaScript 语言和 Browser Web API 不是同一层。
- `async/await` 改变代码写法，但不会把网络请求变成同步阻塞。
- 页面卡顿可能来自长时间同步任务，而不是网络慢。

## 进阶入口

- Event Loop、Microtask 与 Macrotask；
- Promise 链和异常传播；
- Garbage Collection；
- Web Worker；
- Module、Bundler 与 Source Map。

## 与已有知识的关系

- [[DOM]] 是运行时操作页面的主要对象；
- [[Fetch API]] 连接 JavaScript 与 HTTP；
- [[Chrome DevTools]] 用于断点和性能观察。


## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| JavaScript Runtime | JavaScript Runtime 是执行 JavaScript 代码并提供对象、事件和异步能力的运行环境；浏览器运行时还提供 DOM、Fetch 等 Web API。 | 当前笔记的核心概念 |
| HTML | 描述文档结构和语义的标记语言，浏览器据此构造 DOM。 | 本笔记需要与它区分或建立连接 |
| DOM | HTML 解析后的运行时文档树，脚本可以读取和修改它。 | 本笔记需要与它区分或建立连接 |
| JavaScript Runtime | 解析、执行 JavaScript 并调度异步任务的运行环境。 | 本笔记需要与它区分或建立连接 |
| 工程约束 | 源代码与运行时结果的差异、事件顺序、性能和可访问性。 | 判断方案是否可靠 |

## 关系链

[[Browser]] → [[JavaScript Runtime]] → [[DOM]]；源代码与运行时结果的差异、事件顺序、性能和可访问性。

## 当前掌握状态

- 状态：seed
- 证据：已建立语言、运行时和 Web API 的边界，尚未记录事件循环实验。
- 下一步：解释同步代码、Promise 和 Fetch 的执行顺序。
