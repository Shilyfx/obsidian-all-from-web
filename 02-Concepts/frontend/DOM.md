---
type: concept
domain: frontend
status: seed
level: 2
created: 2026-08-17
updated: 2026-08-18
aliases: []
tags: []
track: web-foundation
stage: 1
learning_state: later
primary_parent: "[[HTML]]"
prerequisites:
  - "[[HTML]]"
next:
  - "[[JavaScript Runtime]]"
related:
  - "[[HTML]]"
  - "[[Browser]]"
  - "[[JavaScript Runtime]]"
  - "[[Chrome Rendering Pipeline]]"
  - "[[Chrome DevTools]]"
source_quality: mixed
---

# DOM

## Core

### 一句话解释

DOM（Document Object Model，文档对象模型）是 Web 文档的标准化对象模型和编程接口。浏览器把 HTML 文本解析成由 `Document`、`Element`、`Text` 等节点组成的运行时树，JavaScript 和 DevTools 可以通过这套接口读取、修改节点。

DOM 不只是“HTML 的树形副本”：它还规定了节点对象之间的关系、属性和方法。

### 先回答一个问题：DOM 和 HTML 到底是什么关系？

DOM 是浏览器把 HTML 文本解析后建立的运行时对象树；它不是服务器上的文件，也不是原始响应文本。

### 视觉摘要

```mermaid
flowchart LR
  A["HTML 文本"] --> B["HTML Parser"]
  B --> C["DOM Tree"]
  C --> D["JavaScript / DevTools"]
```

从 HTML 文本开始，解析器创建运行时 DOM，脚本和 DevTools 再读取或修改它。当前只需要记住 DOM 是运行时对象，不是服务器原始 HTML；CSSOM、Render Tree 和 Layout 暂时只作为后续关联。

### 最小闭环

```text
[[HTTP Response]] Body（HTML 文本）
→ HTML Parser
→ DOM runtime tree
→ JavaScript / DevTools 读取和修改
```

### Console 最小实验

在页面 Console 执行 `document.querySelector('h1').textContent = 'Changed'`，观察 Elements 中的节点文字变化。这个实验只验证 DOM 是运行时对象，不讨论事件传播或渲染流水线。

## Later

<details>
<summary>Later：节点模型、事件、渲染与自动化边界</summary>

### DOM 的构建过程

浏览器导航得到 HTML 后，大致经历以下过程：

1. **字节解码**：根据响应和文档声明把网络字节转换为字符；
2. **HTML Tokenization**：把字符识别为开始标签、结束标签、属性、文本等 Token；
3. **Tree Construction**：根据 HTML 解析规则创建节点并建立父子关系；
4. **形成 `Document`**：得到代表当前页面的根文档对象，通常包含 `html`、`head` 和 `body`；
5. **脚本参与**：解析过程中遇到会阻塞解析的脚本时，浏览器可能先执行脚本；脚本也可以在解析完成后继续创建或删除节点。

HTML 解析具有容错和修正行为，因此最终 DOM 不一定逐字对应 Network Response 中的原始 HTML。

### 图示：HTML 如何变成 DOM 并继续影响页面

```mermaid
flowchart LR
  A["HTTP Response Body<br/>HTML 文本"] --> B["HTML Parser<br/>Tokenizer + Tree Builder"]
  B --> C["DOM<br/>Document / Element / Text"]
  C --> D["JavaScript Runtime<br/>Query / Mutate / Events"]
  D --> C
  C --> E["Style Calculation"]
  F["CSSOM<br/>CSS 规则对象"] --> E
  E --> G["Render Tree
可参与绘制的对象"]
  G --> H["Layout<br/>几何位置和尺寸"]
  H --> I["Paint + Composite<br/>屏幕像素"]
  D --> J["Fetch / XHR<br/>请求更多数据"]
  J --> K["HTTP Request"]
  K --> D
```

这张图中的几个对象不在同一层：DOM 描述文档结构，CSSOM 描述样式规则，Render Tree 是结合结构和样式后用于显示的结果，Layout 和 Paint 才逐步走向屏幕像素。

### DOM 的节点模型

DOM 使用节点（Node）表达文档中的不同对象。常见节点包括：

| 节点类型               | 作用                             | 示例                                  |
| ------------------ | ------------------------------ | ----------------------------------- |
| `Document`         | 当前文档的根对象，提供查询、创建和文档级事件能力       | `document`                          |
| `Element`          | 表示 HTML 元素，拥有标签名、属性、子节点和样式相关接口 | `div`、`a`、`button`                  |
| `Text`             | 表示元素中的文字内容                     | `Hello`                             |
| `Comment`          | 表示 HTML 注释                     | `<!-- note -->`                     |
| `DocumentType`     | 表示文档类型声明                       | `<!doctype html>`                   |
| `DocumentFragment` | 临时的轻量节点容器，适合批量构造后一次性插入         | `document.createDocumentFragment()` |

一个简化的 DOM 树可以表示为：

```text
Document
└── html (Element)
    ├── head (Element)
    │   └── title (Element)
    │       └── Text
    └── body (Element)
        └── main (Element)
            ├── h1 (Element)
            │   └── Text
            └── p (Element)
                └── Text
```

`Element` 的属性、子节点和事件监听器属于运行时对象状态；它们不一定都能在原始 HTML 文本中找到对应的字面内容。

### 查询、修改与事件

```js
const title = document.querySelector('h1');
title.textContent = 'Changed';
title.setAttribute('data-source', 'runtime');
title.classList.add('highlight');
```

这些操作的含义不同：

- `querySelector`：在当前 DOM 子树中按选择器查找节点；
- `textContent`：修改文字节点内容，不把字符串当 HTML 解析；
- `setAttribute`：修改元素属性；
- `classList`：通过 DOM API 操作 `class` 属性；
- `innerHTML`：把字符串作为 HTML 解析并替换或插入节点，处理不可信输入时可能造成 XSS 风险。

事件也属于 DOM 编程模型的一部分。事件通常经历捕获（capture）、目标（target）和冒泡（bubble）阶段，因此事件委托可以把监听器放在共同祖先节点上，而不是为每个子元素分别注册。

如果需要观察节点变化，可以使用 `MutationObserver`；它观察的是 DOM 变化，不等于观察所有屏幕绘制变化。

### DOM、HTML、CSSOM 与 Render Tree 的区别

| 对象 | 本质 | 主要回答的问题 |
| --- | --- | --- |
| HTML | 网络或文件中的文本标记 | 初始文档内容是什么？ |
| DOM | HTML 解析后的运行时对象树 | 当前文档结构和节点状态是什么？ |
| CSSOM | CSS 规则解析后的对象模型 | 样式规则如何作用于文档？ |
| Render Tree | 结合 DOM 和 CSSOM 的显示相关结构 | 哪些对象参与显示？ |
| Layout | 为显示对象计算几何位置和尺寸 | 每个对象放在哪里、占多大？ |
| Paint / Composite | 将绘制结果生成并合成像素 | 用户最终看到什么？ |

因此：

- 修改 DOM 不等于修改服务器上的 HTML 文件；
- 修改 DOM 也不一定立刻改变像素，例如节点可能被 `display: none` 隐藏；
- 页面最终显示的结构通常应在 Elements 面板观察，而不是只看 View Source；
- 浏览器自动补全的 `html`、`head`、`body` 或修正的嵌套结构，可能使 DOM 与源码不同。

### 与浏览器、爬虫和自动化的关系

- **浏览器**：DOM 是导航得到的 HTML 进入运行时后的结构表示；
- **Chrome DevTools**：Elements 面板展示当前 DOM，DOM Breakpoint 可以帮助定位修改来源；
- **爬虫**：HTTP 客户端拿到的只是 Response Body；如果目标数据由 JavaScript 运行后才写入 DOM，需要进一步检查 API 或使用 [[Browser Automation]]；
- **自动化**：自动化框架通过 Locator、Frame 和等待条件读取 DOM，但 DOM 出现不一定代表数据已经稳定；
- **Shadow DOM**：部分组件把内部 DOM 放在封装边界内，普通选择器未必可以直接穿透。

### 一个可复现的观察实验

1. 在 Chrome 中打开一个页面，分别保存 Network → Document → Response 和 Elements 面板内容；
2. 在 Console 执行 `document.querySelector('body').append('runtime text')`；
3. 比较 View Source、Document Response、Elements 和页面显示结果；
4. 在 Network 中确认后续 Fetch/XHR 是否返回了页面数据；
5. 用 Elements 的 DOM Breakpoint 或 `MutationObserver` 观察哪个脚本修改了节点。

### 常见误区

- DOM 不是 HTML 源码，也不是服务器上的文件；
- Network 中的 `Document` 是文档请求类型，JavaScript 中的 `document` 是 DOM 文档对象；
- Elements 面板看到的是运行时 DOM，不等于初始 HTML；
- DOM 节点存在不代表节点可见、可点击或数据已经加载完成；
- 爬虫解析初始 HTML 与浏览器读取最终 DOM 是两条不同的数据路径；
- 修改 DOM 不会自动持久化到服务器，刷新页面后可能恢复原始状态。

### 进阶入口

- [[HTML]]：DOM 的文本输入和解析来源；
- [[JavaScript Runtime]]：脚本如何查询、修改 DOM 并处理事件；
- [[Chrome Rendering Pipeline]]：DOM 和 CSSOM 如何走向 Layout、Paint；
- [[Chrome DevTools]]：如何观察运行时 DOM 和修改来源；
- [[Browser Automation]]：如何等待、定位和操作动态 DOM；
- [[HTML Parser]]：爬虫如何在没有浏览器渲染时解析 Response Body。

### 学习资料

- [MDN: Document Object Model](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model)：DOM 的对象模型和 Web API 入口。
- [WHATWG DOM Standard](https://dom.spec.whatwg.org/)：DOM 接口、节点和事件等标准定义。

</details>

## Reference

<details>
<summary>Reference：术语、关系与学习记录</summary>

## 关键术语

| 术语 | 中文解释 | 关联作用 |
| --- | --- | --- |
| DOM | Web 文档的标准化对象模型和编程接口，不只是 HTML 的树形副本。 | 当前笔记的核心概念 |
| Document | 当前页面的根文档对象，JavaScript 通常通过全局 `document` 访问它。 | 连接文档级查询、创建和事件 |
| Element | 表示 HTML 元素的节点对象，包含标签、属性、子节点和相关方法。 | 页面结构和自动化定位的主要对象 |
| Mutation | 对节点、属性或文本进行创建、删除、移动和修改的运行时变化。 | 连接 JavaScript、框架更新和观察机制 |
| Render Tree | 结合 DOM 与 CSSOM 后形成、用于后续布局和绘制的显示结构。 | 解释 DOM 与屏幕像素之间的差异 |

## 关系链

[[HTML]] / [[HTTP Response]] → HTML Parser → DOM → [[JavaScript Runtime]] / Events → CSSOM + [[Chrome Rendering Pipeline]] → Layout / Paint；[[Chrome DevTools]]、[[Browser Automation]] 和 [[HTML Parser]] 分别负责观察、操作和非浏览器解析。

## 当前掌握状态

- 状态：seed
- 证据：已建立 HTML 与 DOM 的区分，尚未记录用户实际 Console 操作。
- 下一步：用 Console 修改一个元素并解释修改路径。

</details>
