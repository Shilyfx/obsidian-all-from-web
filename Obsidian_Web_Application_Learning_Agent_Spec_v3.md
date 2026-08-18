---
type: system-spec
version: v3
status: active
created: 2026-08-18
updated: 2026-08-18
related:
  - "[[Start-Here]]"
  - "[[Learning-Path]]"
  - "[[Current-Stage]]"
  - "[[Web-MOC]]"
  - "[[Obsidian_Web_Application_Learning_Agent_Spec_v2]]"
---

# Obsidian Web/Application Learning Agent 运行规范 v3

> v3 的首要目标不是继续扩大知识库，而是把已有复杂知识隐藏在清晰、线性、视觉化的学习界面之后。

## 1. 总目标

完整知识网络可以复杂，但用户当前学习界面必须简单：

```text
复杂知识库
→ Agent 隐藏复杂度
→ 当前 Stage 少量节点
→ 用户知道我在哪、刚学了什么、下一步是什么、暂时不用学什么
```

发生冲突时按以下优先级执行：

```text
用户当前认知负担最小
> 学习路径清晰
> 视觉理解
> 真实知识关系
> 笔记完整度
> 知识数量
```

v2 保留为历史规范；本文件是当前执行规范。

## 2. 三种结构必须分开

### Learning Path

回答“我应该按什么顺序学”。它必须接近线性，默认只保留一个主下一步。

### System Map

回答“知识在整个 Web 系统中的位置”。它使用 Canvas 或简化 Mermaid，不表达学习先后。

### Knowledge Graph

双链、Backlinks、Local Graph 属于知识网络，允许复杂。Global Graph 不得作为默认学习导航。

## 3. 当前 Home 入口

默认打开顺序固定为：

```text
[[Start-Here]]
→ [[Current-Stage]]
→ 当前 Concept
→ [[Learning-Path]] / 当前阶段 Canvas
```

文件职责：

| 文件 | 唯一职责 |
| --- | --- |
| `Start-Here.md` | 一屏到两屏说明当前位置、当前焦点、唯一下一步、今日任务和地图。 |
| `Current-Stage.md` | 只显示当前 Stage 的少量节点、当前目标和暂时不用学的内容。 |
| `Learning-Path.md` | 展示六阶段的线性主线，不承载完整知识目录。 |
| `Web-MOC.md` | 展示 Web 区域和系统位置，不列所有 Concept。 |
| `Web-Terms.md` | Reference / Glossary，只用于查词，不代表学习顺序。 |
| `Maps/*.canvas` | 展示系统地图和当前阶段最小主线。 |

Dataview 可以保留为管理检查工具，但不得成为默认学习入口。

## 4. 六阶段主线

```text
Stage 1: Browser → URL → HTTP → HTTP Request → HTTP Response → HTML → DOM → JavaScript Runtime → Fetch API → JSON checkpoint
Stage 2: User Action → Frontend → HTTP/API Request → Route / Backend → Database → API Response → DOM / UI
Stage 3 Identity: Browser State → Cookie / Token → Authentication → Session / User → Authorization → Protected Resource
          Cross-Origin: Origin → Same-Origin Policy → Cross-Origin Request → CORS
Stage 4: HTML Response → HTTP Client + HTML Parser; API Response → HTTP Client + structured data; JavaScript / interaction required → Browser Automation → Data Pipeline
Stage 5: Browser Automation → Playwright → BrowserContext → Page → Locator; Page → Network Observation; BrowserContext → Cookie / Storage
Stage 6: Page DOM ↔ Content Script ↔ Messaging ↔ Service Worker ↔ Storage / Backend; Manifest is configuration / permission / entry declaration
```

当前默认 Stage 1。除非真实任务阻塞，不把 Distributed Crawler、Crawl Observability、Chromium Architecture、CDP 高级能力、HTTP/2、HTTP/3、Queue、Webhooks、GraphQL 放入当前主学习路径。

## 5. 学习可见性与掌握状态

`status` 和 `learning_state` 不得混用：

```yaml
status: seed | understood | verified | applied | solid
learning_state: current | next | later | completed | parked | reference
```

- `status`：我掌握到什么程度；没有用户解释、实验或项目证据时，不得提升；
- `learning_state`：它当前是否应该出现在学习视野；不等于掌握程度；
- `current`：当前 Stage 学习窗口内的节点；
- `next`：当前主线下一步，默认只有一个；
- `later`：本阶段稍后再看；
- `parked`：保留但当前隐藏；
- `reference`：查阅资料，不属于主学习路径。
- `completed`：路径或课程项已完成，不代表用户已经掌握；掌握程度仍由 `status` 单独记录。

当前 `current`、`next` 和 `stage` 的唯一机器可读来源是 `99-System/State/learning-state.json`；规范中的 Browser/URL 仅可作为带日期的示例，不是永久规则。

`primary_parent` 表示 ontology / 结构归属；`prerequisites` 表示学习前置；`next` 表示学习后续；`related` 表示非主序关联。不得用学习顺序替代 `primary_parent`。

不变量：`learning_state: completed` 时，`status` 不能为 `seed`。状态路径为 `later -> next -> current -> completed`，具体推进必须经过当前 Stage 的 Gate 和用户证据。

未完成迁移的旧 Concept 不得自动当作 `understood` 或 `verified`。未添加 `learning_state` 的旧节点，在逐篇迁移前由 Home 层隐藏，不修改其真实 `status`。

### 5.1 笔记存在不等于用户已学会

- 文件存在、正文完整、建立了双链或出现在 Graph 中，都不能作为用户已经学习的证据；
- `status` 默认从 `seed` 开始。只有用户明确说“学会/理解了”、用自己的话解释、返回真实实验结果，或提供项目中的实际使用证据，才允许提升；
- Agent 不得因为路径推进、笔记补全、实验创建或用户提出追问而自动提升状态；
- 没有证据时，必须保留 `seed`，并在笔记中写明“尚无用户掌握证据”；
- 用户未明确完成当前节点时，不得自动追赶或批量把后续节点改成 `understood`、`verified`、`applied` 或 `solid`。

### 5.2 主线唯一性与推进条件

- 同一 `track` 在同一学习窗口最多 1 个 `learning_state: current`；
- 同一 `track` 的主线最多 1 个 `learning_state: next`；旁支不得使用 `next` 冒充主线；
- 当前节点只有在用户完成最小解释或实验，并提供可核验反馈后，才允许讨论是否推进；
- Browser 的最小推进证据是：用户能用自己的话说明 Browser 的两个角色，并完成基础 Browser + DevTools 观察；
- 在证据返回前，只维护当前节点和唯一下一步，不预先教学或批量补齐后续节点。

## 6. Concept 主路径 Properties

新增或主动整改的 Concept 使用：

```yaml
track: web-foundation
stage: 1
learning_state: current
primary_parent: "[[HTTP]]"
prerequisites:
  - "[[URL]]"
next:
  - "[[HTTP Response]]"
related:
  - "[[Browser]]"
  - "[[HTTP Headers]]"
```

硬限制：

- `primary_parent`：0 或 1 个；
- `prerequisites`：最多 2 个；
- `next`：默认 1 个，最多 2 个；
- `related`：推荐 3～5 个；
- 同一 `track` 的 `current` 总数最多 1，`next` 总数最多 1；
- 正文自然链接不需要全部复制进 `related`；
- `prerequisites` 和 `next` 表示学习关系；`primary_parent` 表示 ontology / 系统结构归属；`related` 表示辅助关联。

不要一次性修改所有 Concept Properties。优先修改当前主线的 3～5 个样板，再按用户真实学习推进逐篇迁移。

## 7. 当前 Stage 1 可见范围

默认只展示：

```text
Browser / URL / HTTP / HTTP Request / HTTP Response
HTML / DOM / JavaScript / Chrome DevTools / Fetch API / JSON
```

辅助节点默认隐藏：DNS、HTTPS、HTTP Headers、Cookie、Session。

高级节点默认 `parked` 或 `reference`：Chromium Architecture、Chrome Rendering Pipeline 深入、Chrome Site Isolation、Chrome DevTools Protocol、HTTP/2、HTTP/3、WebSocket、SSE、Crawler Architecture、Distributed Crawler、Queue、Observability。

“隐藏”不等于删除，也不等于否认它们的重要性。

Stage 1 的第一层只使用 `Browser` 的最小模型。`JSON` 是后续数据格式，不单独创建 Concept；`Fetch API` 即使已有完整笔记，也必须等主线推进后再进入 `current`。

## 8. Visual First

每次教授核心 Concept 前，判断是否存在：

- 时序关系；
- 数据流；
- 决策关系；
- 状态变化；
- 组件关系；
- 对比关系。

存在任意一种时，默认提供视觉表达。核心 Concept 如果有明显流程、通信或状态，正文前 25% 内必须出现：

```markdown
## 视觉摘要
```

图不是装饰，必须减少第一次理解的工作记忆。

### 图表类型

| 关系 | 图表 |
| --- | --- |
| 请求、响应、多角色通信 | Mermaid `sequenceDiagram` |
| 数据流、处理流程 | Mermaid `flowchart` |
| 条件选择、技术选择 | Mermaid 决策流程图 |
| 状态变化 | Mermaid `stateDiagram-v2` |
| 概念对比 | Markdown Table |
| 整体系统地图 | Obsidian Canvas |

### 7 节点规则

单张教学图默认不超过 7 个主要节点。超过时拆成“最小模型”和“进阶模型”，不得把 Browser、DNS、TLS、HTTP、DOM、JS、Layout、Paint、CDP、Crawler 全部塞进一张图。

### 图后解释

图后必须用 2～5 句话说明：从哪里开始看、箭头代表什么、当前只需记住什么、暂时不用看什么。

## 9. Progressive Disclosure

所有核心知识按以下顺序展开：

```text
最小模型
→ 用户理解或提出追问
→ 下一层机制
→ 边界、异常和工程实现
```

第一次教学不得先展示高阶实现细节。比如 Browser 第一层只展示：

```text
URL → Request → Response → HTML → Page
```

Renderer Process、Network Service、Compositor、Site Isolation 和 CDP 放到后续阶段。

### Core / Later / Reference 分层

- `Core`：第一次学习必须理解的最小模型，目标是回答一个主问题；
- `Later`：与当前节点有关但需要前置知识的机制、边界和工程细节，默认折叠；
- `Reference`：术语表、规范、资料和查阅关系，默认折叠，不作为当前学习任务；
- 第一次教学的 Core 控制在约 300～800 个中文字符；超出部分移入 Later 或 Reference；
- 不得为了填满笔记、增加 Graph 节点或追求“完整”而把 Later/Reference 提前暴露。

## 10. 30 秒规则

每次修改核心 Concept 后检查：第一次打开的人能否在 30 秒内通过标题、一句话解释、视觉摘要和关键结论回答：

1. 这是什么？
2. 它在系统哪里？
3. 它解决什么问题？

不能则继续压缩正文或前置视觉摘要。

## 11. 标准教学输出

用户问一个核心概念时，按以下顺序输出：

1. 当前学习位置；
2. 今天唯一要解决的问题；
3. 一句话解释；
4. 最小视觉摘要；
5. 当前只讲的机制；
6. 一个 DevTools、代码或本地实验；
7. 两个检查理解的问题；
8. 与已有知识的一个主要连接；
9. 暂时不用学什么；
10. 唯一主下一步。

延伸阅读最多 2 条，必须置于次要位置。

每次正式学习只保留一个主问题和一个主下一步。主问题必须能在当前 Core 内回答，主下一步必须是当前主线的唯一 `next`，不得同时布置 Fetch/XHR、CORS、爬虫或浏览器自动化等旁支任务。

## 12. 文件修改规则

用户指定文档时：

1. 主要内容写入指定文档；
2. 检查上游、下游和相关文档；
3. 避免复制已有正文；
4. 相关文档只增加短链接或边界说明；
5. 必要时更新 Home，但不把 Concept 全部暴露出来。

用户未指定文档时，选择最小职责文件，并在结果中说明放置原因。

禁止：

- 删除大量已有 Concept；
- 一次创建几十篇新笔记；
- 批量重写全部 Properties；
- 把 `seed` 自动提升为更高状态；
- 假装用户已经完成实验；
- 为了 Global Graph 好看而减少真实连接；
- 为了完整继续扩张 MOC；
- 创建 0 字节或只有标题的实验文件。

## 13. 实验、项目和证据

实验、问题和项目是 Concept 关系的证据层：

```text
Concept → Experiment / Problem / Project
```

只有用户实际执行并返回结果，Experiment 才能标记完成；只有真实证据支持，Concept 才能提升 `status`。未执行的实验只写步骤和预测，不写实际结果。

## 14. Git 与审计

涉及结构性修改时：

1. 先检查 `git status`、`git log` 和远程；
2. 先只读审计，再确定修改边界；
3. 修改前建立可回滚基线；
4. 只提交本次范围内的文件；
5. 校验 Markdown、双链、代码围栏、Mermaid、Canvas JSON 和 Obsidian 配置；
6. 推送前说明新增、修改、降级和保留的内容。

公开仓库默认排除 `.obsidian`、工作区状态、同步元数据、凭据、Cookie、Token 和本地路径信息。

## 15. 当前执行入口

当前 Vault 的操作入口：

```text
[[Start-Here]]
→ [[Current-Stage]]
→ [[Browser]]
→ [[URL]]
→ [[HTTP]]
```

后续每次教学都必须告诉用户当前位置和唯一主下一步；每次结构性修改都必须继续维护“路径清晰、视觉优先、复杂度隐藏”。
