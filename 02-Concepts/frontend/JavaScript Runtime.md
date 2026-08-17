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

## Core

### 一句话解释

JavaScript Runtime 是执行 JavaScript 代码并提供对象、事件和异步能力的运行环境；在浏览器中，它还连接 DOM、Fetch 等 Web API。

### 先回答一个问题：脚本为什么能改变页面并发起请求？

```mermaid
flowchart LR
  A["JavaScript Code"] --> B["Runtime Engine"]
  B --> C["Browser Web APIs"]
  C --> D["DOM"]
  C --> E["Fetch / Events"]
  D --> F["Page Behavior"]
  E --> F
```

JavaScript 语言本身只提供语言能力；浏览器宿主通过 Web APIs 把 DOM、Fetch、定时器和事件接入运行时，所以脚本才能读取页面、修改节点或请求数据。

### 当前只需要记住

- JavaScript 语言、Runtime Engine 和 Browser Web APIs 是三个层次；
- DOM 是脚本操作页面的主要对象；
- Fetch API 是脚本调用浏览器网络能力的接口；
- `async/await` 改变写法，不会把网络请求变成同步阻塞；
- 页面卡顿可能来自长时间同步任务，而不是网络慢。

### 最小观察

在 Chrome DevTools Console 中先执行同步代码，再调用一个定时器或 `fetch()`，通过 Console、Sources 和 Network 对照“脚本调用—Web API—页面/网络结果”。

## Later

<details>
<summary>Later：执行模型、异步任务和调试入口</summary>

### Runtime 在系统中的位置

```text
Browser
→ JavaScript Runtime
→ DOM / Web APIs / Event System
→ Page Behavior
```

需要区分三层：

| 层次 | 负责什么 | 例子 |
| --- | --- | --- |
| JavaScript 语言 | 语法、变量、函数、对象和 Promise | `const`、函数、`await` |
| Runtime Engine | 执行代码、管理内存和当前执行上下文 | JavaScript 引擎 |
| Browser Web APIs | 由浏览器宿主提供的页面、网络和计时能力 | DOM、Fetch、Timers、Storage |

异步 API 通常先登记任务；完成后把回调或 Promise continuation 交给事件循环处理。当前只需用它解释“为什么网络结果不会插入当前同步代码中”，不在本笔记展开完整 Event Loop 教程。

### 一个最小例子

```js
console.log('A');
setTimeout(() => console.log('B'), 0);
console.log('C');
```

通常先看到 `A`、`C`，再看到 `B`。重点是定时器回调不会插入当前同步执行栈，而不是死记一个输出顺序。

### 调试与工程边界

- Console 适合验证对象和调用结果；
- Sources 可以设置断点、查看调用栈和变量；
- Performance 可以观察任务和长任务；
- Network 可以把 Fetch 调用与请求/响应时间关联起来；
- Module、Bundler、Source Map、Web Worker 和 Garbage Collection 属于后续主题。

### 当前待观察问题

- [ ] 一段脚本修改 DOM 时，修改发生在什么运行时对象上？
- [ ] Fetch 返回后，哪个步骤读取 Response Body？
- [ ] 页面卡顿时，如何区分长任务和网络等待？

</details>

## Reference

<details>
<summary>Reference：术语、关系与资料</summary>

### 关键术语

| 术语 | 精确定义 | 关联作用 |
| --- | --- | --- |
| JavaScript | 浏览器中执行的脚本语言。 | 提供语言层的表达和控制逻辑。 |
| Runtime Engine | 执行 JavaScript、管理内存和执行上下文的实现层。 | 把语言代码变成运行中的任务。 |
| Web API | 浏览器宿主暴露给脚本的接口集合。 | 连接 DOM、Fetch、事件、存储和计时器。 |
| Event | 浏览器或页面行为产生的通知对象。 | 连接用户输入、网络完成和脚本响应。 |
| Promise | 表示异步操作未来完成或失败的对象。 | 连接 Fetch 与 JavaScript 异步控制流。 |

### 关系链

[[Browser]] → JavaScript Runtime → [[DOM]] / [[Fetch API]] / Events；[[Chrome DevTools]] 负责观察执行、网络和页面变化。

### 学习资料

- [MDN JavaScript Guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide)：JavaScript 语言和异步编程基础。
- [MDN Web APIs](https://developer.mozilla.org/en-US/docs/Web/API)：浏览器宿主提供的 DOM、Fetch 和其他接口。

### 学习记录

- 状态：seed
- 证据：已建立语言、运行时和 Web API 的边界，尚无用户的异步或调试实验记录。
- 下一步：解释同步代码、Promise 和 Fetch 的调用关系。

</details>
