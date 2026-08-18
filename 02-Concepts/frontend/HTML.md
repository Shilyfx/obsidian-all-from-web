---
type: concept
domain: frontend
status: seed
level: 2
created: 2026-08-17
updated: 2026-08-18
track: web-foundation
stage: 1
learning_state: later
aliases: []
tags: []
primary_parent: null
prerequisites:
  - "[[HTTP Response]]"
related:
  - "[[Browser]]"
  - "[[DOM]]"
  - "[[Crawler]]"
source_quality: mixed
---

# HTML

## Core

### 一句话解释

HTML（HyperText Markup Language）是描述网页文档结构和语义的标记语言；浏览器把 HTML 文本解析成 [[DOM]]，再交给运行时和渲染流程使用。

### 先回答一个问题：HTML 在页面链路中处于哪一层？

```mermaid
flowchart LR
  A["HTTP Response Body"] --> B["HTML 文本"]
  B --> C["HTML Parser"]
  C --> D["DOM"]
  D --> E["JavaScript / Rendering"]
```

HTML 是输入文本，不是 DOM，也不是服务器上的固定文件。页面最终看到的结构可能与初始 HTML 不同，因为浏览器会容错解析，JavaScript 也可以继续创建、删除和修改节点。

### 当前只需要记住

- HTML 表达标题、段落、链接、表单、图片和文档层级；
- HTML 主要提供结构和语义，不等于 CSS 样式或 JavaScript 业务逻辑；
- Network → Document → Response 看到的是原始响应文本；
- DevTools → Elements 看到的是解析和脚本修改后的运行时 DOM；
- 当前先只比较 Document Response 与最终 DOM。

### 最小观察

在 Chrome 中同时打开 Network → Document → Response、View Source 和 Elements：只比较原始 HTML 与最终 DOM 的结构差异。

## Later

<details>
<summary>Later：语义、脚本加载、容错与爬虫边界</summary>

### HTML 在系统中的位置

```text
[[HTTP Response]] Body
→ HTML Parser
→ DOM
→ Browser Rendering
```

```html
<article id="post-1">
  <h1>Title</h1>
  <a href="/next">Next</a>
</article>
```

标签、属性和嵌套关系影响 DOM 结构；无效标记可能被浏览器修正，因此源码和最终 DOM 不一定相同。语义化标签还会影响可访问性、表单行为和后续脚本定位。

### 资源和脚本

- 外部 `<script src>` 和 `<link rel="stylesheet">` 会产生独立资源请求；
- 内联 `<script>`、`<style>` 已包含在 Document Body 中；
- `defer`、`async` 和脚本位置会影响解析与执行时机；
- SSR、CSR 和 Hydration 会改变初始 HTML、运行时 DOM 与数据获取的关系。

### HTML、DOM 和爬虫

- HTML 是网络或文件中的文本标记；
- DOM 是浏览器解析后的运行时对象树；
- HTTP 客户端拿到 Response Body 后，可以直接使用 [[HTML Parser]]；
- 如果数据只在 JavaScript 执行后才通过 Fetch/XHR 得到，单纯解析初始 HTML 可能拿不到；
- 此时应先查找真实接口，再判断是否需要 [[Browser Automation]]。

### 当前待观察问题

- [ ] 为什么 View Source、Document Response 和 Elements 可能不同？
- [ ] 一个元素是初始 HTML 中的，还是 JavaScript 后创建的？
- [ ] 目标数据位于 HTML 文本，还是位于后续 API 响应？

</details>

## Reference

<details>
<summary>Reference：术语、关系与资料</summary>

### 关键术语

| 术语 | 精确定义 | 关联作用 |
| --- | --- | --- |
| HTML | 描述文档结构和语义的标记语言。 | 是浏览器解析和爬虫处理的文本输入。 |
| Element | HTML 标签在 DOM 中对应的元素节点。 | 连接结构、属性和脚本操作。 |
| Attribute | 写在开始标签中的键值信息。 | 提供链接地址、标识、状态和配置。 |
| HTML Parser | 根据 HTML 解析规则把字符构造成节点的解析器。 | 连接 Response Body 与 DOM。 |
| Semantic HTML | 使用具有语义的 HTML 元素表达文档含义。 | 影响可访问性、结构理解和工具处理。 |

### 关系链

[[HTTP Response]] → HTML → [[DOM]] → [[JavaScript Runtime]] / [[Chrome Rendering Pipeline]]；[[Crawler]] 可能直接处理 HTML，也可能先定位 JavaScript 后续请求。

### 学习资料

- [MDN HTML](https://developer.mozilla.org/en-US/docs/Web/HTML)：HTML 元素、属性和语义化文档。
- [WHATWG HTML Standard](https://html.spec.whatwg.org/)：HTML 语法、解析和 Web 平台行为。

### 学习记录

- 状态：seed
- 证据：已建立 HTML 文本与 DOM 运行时的边界，尚无用户源码和 Elements 对照记录。
- 下一步：比较一个页面的原始 HTML 与最终 DOM。

</details>
