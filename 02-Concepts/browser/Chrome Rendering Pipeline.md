---
type: concept
domain: browser
status: seed
level: 3
created: 2026-08-17
updated: 2026-08-18
learning_state: parked
aliases:
  - Chrome 渲染流水线
  - 浏览器渲染流程
tags: []
related:
  - "[[Browser]]"
  - "[[HTML]]"
  - "[[DOM]]"
  - "[[JavaScript Runtime]]"
  - "[[Chrome DevTools]]"
  - "[[Browser Automation]]"
  - "[[Crawler Architecture]]"
  - "[[HTTP Client]]"
source_quality: mixed
---

# Chrome Rendering Pipeline

## 一句话解释

Chrome Rendering Pipeline 是把网络资源、HTML、CSS 和 JavaScript 转化为可布局、可绘制、可合成页面的过程。

## 核心路径

```text
Navigation
→ HTML / CSS 解析
→ DOM / CSSOM
→ Style
→ Layout
→ Paint
→ Composite
→ Pixels
```

```mermaid
flowchart LR
  A["HTML Bytes"] --> B["DOM"]
  C["CSS Bytes"] --> D["CSSOM"]
  B --> E["Render Tree"]
  D --> E
  E --> F["Style"]
  F --> G["Layout"]
  G --> H["Paint"]
  H --> I["Composite"]
  I --> J["Pixels"]
  K["JavaScript"] -. "mutates DOM / Style" .-> B
  K -.-> F
```

**JavaScript 可能在任意关键阶段读取或修改 DOM 和样式**，从而触发重新计算样式、布局或绘制。图片、字体、iframe、动画和 GPU 合成也会使实际路径更复杂。

## 关键术语

| 术语 | 定义 | 在渲染流水线中的作用 |
| --- | --- | --- |
| [[DOM]] | HTML 解析产生的文档节点树。 | 提供页面内容和结构。 |
| `CSSOM` | CSS 解析产生的样式规则对象模型。 | 提供节点如何显示的规则。 |
| `Render Tree` | 将 DOM 内容和 CSSOM 样式合并后的可见渲染结构。 | 是布局阶段的输入。 |
| `Style` | 为节点计算最终适用样式的阶段。 | 处理继承、层叠和选择器匹配。 |
| `Layout` | 计算元素尺寸和位置的阶段。 | 形成几何布局。 |
| `Paint` | 将布局结果绘制为图形内容的阶段。 | 产生可合成的绘制结果。 |
| `Composite` | 将不同图层合并后提交到屏幕的阶段。 | 连接 GPU/图层和最终像素。 |

## 关系链

- [[HTML]] 经过解析形成 DOM，CSS 形成 CSSOM；
- DOM 和 CSSOM 一起形成 Render Tree，再进入 Style、Layout、Paint 和 Composite；
- [[JavaScript Runtime]] 可以修改 DOM、样式或请求状态，从而触发后续阶段；
- [[Chrome DevTools]] 的 Elements、Performance 和 Network 面板分别观察不同阶段；
- [[Browser Automation]] 必须等待业务条件，而不能只等待某个渲染事件。

## 为什么爬虫需要理解渲染

“页面没有数据”可能对应多种情况：数据未请求、请求失败、脚本尚未执行、DOM 尚未更新、内容在 iframe 中，或数据只存在于 JS 状态而没有渲染成文本。不同原因需要不同的采集策略。

## 对采集的影响

渲染管线只提供两个采集证据：数据是在初始 Document 中，还是在脚本执行后的 Network/DOM 状态中；以及页面是否已经达到可以读取的业务稳定条件。拿到这两个证据后，转到 [[Crawler Architecture]] 选择 Data Path，不在这里重复采集方案。

> **职责边界**：本笔记解释“数据在浏览器的哪个阶段出现、页面何时接近稳定”。采集路径的决策归 [[Crawler Architecture]]，Network 请求的复现归 [[HTTP Client]]，浏览器执行与工具选择归 [[Browser Automation]]。

## 怎么观察到它

- DevTools Elements：观察最终 DOM；
- Network：观察资源和数据请求；
- Performance：观察加载、脚本、布局和绘制时间线；
- Sources / Console：确认脚本错误和执行路径；
- 自动化 Trace：把动作、请求、截图和 DOM 放在同一条时间线上。

## 常见误区

- DOM 是运行时结果，不等于服务器返回的 HTML；
- 页面出现文字不代表数据已经完成稳定加载；
- 只等待 `load` 事件可能早于业务数据加载完成；
- 用固定 sleep 掩盖渲染竞态，会导致爬虫偶发空结果。

## 进阶入口

- [[JavaScript Runtime]]：脚本如何影响 DOM 和请求；
- [[Chrome DevTools Protocol]]：监听渲染相关的 Page、DOM 和 Runtime 事件；
- [[Crawl Policy]]：决定何时升级到浏览器渲染；
- [[Crawl Observability]]：记录渲染失败、空结果和性能指标。

## 学习资料

- [MDN Critical rendering path](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Critical_rendering_path)：DOM、CSSOM、Render Tree、Layout 和 Paint 的教学说明。
- [MDN How browsers work](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/How_browsers_work)：浏览器如何把网络数据转换为 DOM 和像素。

## 当前掌握状态

- 状态：seed
- 证据：已建立从文档到像素以及从页面证据反推采集方式的模型。
- 下一步：对同一页面保存初始 HTML、最终 DOM 和关键 Fetch/XHR 响应进行对照。
