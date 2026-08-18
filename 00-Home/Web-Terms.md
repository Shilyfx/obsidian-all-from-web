---
type: glossary
domain: web
status: active
learning_state: reference
created: 2026-08-17
updated: 2026-08-18
aliases:
  - Web 术语索引
  - Web Glossary
tags: []
related:
  - "[[Web-MOC]]"
  - "[[Official Web Teaching Sources]]"
  - "[[Crawler Architecture]]"
  - "[[Chromium Architecture]]"
source_quality: mixed
---

# Web-Terms

> **Reference / Glossary：这是查阅型术语表，不代表学习顺序，不建议从头阅读。** 学习入口请从 [[Start-Here]] 开始，学习顺序请看 [[Learning-Path]]。

这里集中解释学习路线中反复出现的专业术语。术语本身如果有独立机制，就跳转到对应 Concept；只有作为组成部分或实现细节时，才在这里给出定义并链接到上游和下游。

<details>
<summary>Reference 关系图（不是学习路径）</summary>

> 这是术语之间的 Reference 关系图，不是学习路径；不要按图中箭头顺序推进课程。

```mermaid
flowchart TD
  A["URL / DNS"] --> B["HTTP Request"]
  B --> C["HTTP Response"]
  C --> D["HTML / JSON / Event Stream"]
  D --> E["Browser Rendering or Parser"]
  E --> F["Data Pipeline"]
  F --> G["Database / API"]
  H["Cookie / Session / Auth"] -.-> B
  I["Scheduler / Rate Limit / Retry"] -.-> B
  J["DevTools / CDP / Observability"] -.-> E
```

</details>

## 1. HTTP 与网络术语

| 术语 | 精确定义 | 在系统中的关系 |
| --- | --- | --- |
| [[URL]] | 定位资源或服务入口的统一资源定位符，通常包含 Scheme、Host、Port、Path、Query 和 Fragment。 | 是 [[HTTP Request]] 的目标；进入爬虫后还要做规范化和去重。 |
| [[DNS]] | 把域名解析到 IP 地址或其他记录的命名系统。 | 位于 URL 和连接建立之间；失败时请求尚未到达 HTTP 层。 |
| [[HTTP]] | 客户端与服务器交换资源和数据的应用层协议。 | 定义消息语义，不等同于浏览器渲染或后端业务成功。 |
| [[HTTP Request]] | 客户端发送的请求消息，包含 Method、Target、Headers 和可选 Body。 | 由 Browser、[[HTTP Client]] 或 [[Fetch API]] 产生。 |
| [[HTTP Response]] | 服务器返回的响应消息，包含 Status、Headers 和可选 Body。 | 进入 [[HTML Parser]]、浏览器渲染或 API 解码。 |
| `Header` | 描述请求或响应元数据的键值字段，例如 Content-Type、Cache-Control、Cookie。 | 由 [[HTTP Headers]] 统一解释，并影响缓存、认证、CORS 等行为。 |
| `Body` | 请求或响应承载的实际内容，例如 HTML、JSON、图片或事件流。 | 是解析器、Data Pipeline 和浏览器渲染的主要输入。 |
| `JSON` | 一种以对象、数组、字符串、数字、布尔值和 null 表示结构化数据的文本交换格式。 | 常见于 Fetch/API Response，也常作为 [[Data Pipeline]] 的输入。 |
| `Status Code` | 表示 HTTP 处理结果类别和具体状态的数字，例如 2xx、4xx、5xx。 | 用于初步判断成功、客户端错误、服务器错误和重试边界。 |
| [[HTTPS]] | 在 HTTP 之下增加 TLS 保护的通信方式，提供加密、完整性和服务器身份验证。 | 保护传输链路，但不自动保证业务授权正确。 |
| [[HTTP Caching]] | 根据缓存策略复用已有响应，减少重复传输和服务器处理。 | 会改变爬虫和浏览器看到的请求时机、状态码和数据新鲜度。 |
| `Connection Pool` | 复用已建立的网络连接以降低连接建立成本的资源池。 | 属于 [[HTTP Client]] 的工程机制，必须配合并发和超时上限。 |
| `Idempotency` | 同一操作重复执行时，外部可观察结果保持不变或可控。 | 决定 [[Retry and Backoff]] 是否安全，也影响 Data Pipeline 写入。 |

## 2. 浏览器与 Chrome 术语

| 术语 | 精确定义 | 在系统中的关系 |
| --- | --- | --- |
| [[Browser]] | 集成导航、网络、脚本执行、渲染、存储和用户交互的 Web 客户端。 | 同时是 HTTP 客户端和 JavaScript 执行环境。 |
| [[Chromium Architecture]] | Chromium 将浏览器控制、页面渲染、网络、存储等职责拆分为进程或服务的架构。 | 解释 Browser、Renderer、Network Service 和自动化资源边界。 |
| `Browser Process` | 负责浏览器级控制面的进程，例如窗口、导航、权限和协调。 | 不等于页面脚本执行所在的 Renderer。 |
| `Renderer Process` | 执行页面解析、布局、绘制和 JavaScript 的页面执行进程。 | 是 [[Chrome Rendering Pipeline]] 与 [[JavaScript Runtime]] 的主要执行面。 |
| [[DOM]] | HTML 文档在运行时形成的节点树对象模型。 | 由 HTML 解析产生，可被脚本修改，也可被自动化读取。 |
| `CSSOM` | CSS 规则被解析后形成的样式对象模型。 | 与 DOM 一起形成 Render Tree。 |
| [[Chrome Rendering Pipeline]] | 把 HTML、CSS、JavaScript 转换为 DOM/CSSOM、布局、绘制和像素的过程。 | 决定数据何时出现在最终页面以及何时适合读取。 |
| `Render Tree` | 综合 DOM 内容和 CSS 样式、只保留可见内容的渲染结构。 | 是 Layout 和 Paint 的输入。 |
| `Layout` | 计算页面元素尺寸和位置的阶段。 | DOM 或样式变化可能触发重新布局。 |
| `Paint` | 把布局结果绘制成图形层的阶段。 | 之后还可能通过 Composite 合成到屏幕。 |
| [[Chrome DevTools]] | 观察 Network、DOM、Console、Storage、Performance 和 Sources 的工具界面。 | 为 Concept、自动化和爬虫提供浏览器侧证据。 |
| [[Chrome DevTools Protocol]] | 用 Domain、Command 和 Event 程序化控制和观察 Chrome Target 的协议。 | 是 Chrome DevTools 与自动化客户端之间的协议层。 |
| `Target` | CDP 中可连接的 Browser、Page、Frame 或 Worker 等对象。 | 决定命令和事件作用于哪个执行上下文。 |
| `Domain` | CDP 对能力的分组，例如 Network、Page、Runtime、DOM。 | 先启用所需 Domain，再接收对应事件。 |
| `BrowserContext` | 自动化框架中的隔离浏览器上下文，包含页面、Cookie 和部分存储状态。 | 用于隔离任务、复现登录态和限制数据串扰。 |
| `Playwright` | 提供 Page、BrowserContext、Locator、等待、网络监听和 Trace 的高层浏览器自动化框架。 | 适合现代多浏览器页面流程；具体采集边界见 [[Browser Automation]]。 |
| `Puppeteer` | 以 Chrome/Chromium 为核心的高层浏览器自动化框架。 | 适合 Chrome 主线的页面操作、调试和产出截图/PDF。 |
| `WebDriver` | 通过标准化浏览器控制接口驱动页面导航和交互的自动化模型。 | 常见实现是 Selenium；适合跨浏览器和既有 Grid 体系。 |
| `WebDriver BiDi` | W3C 定义的双向浏览器控制协议，可持续接收浏览器事件并发送命令。 | 连接 Selenium 的标准化控制与 Network、Console、Script 等事件流。 |
| `Frame` | 页面中的文档执行上下文，顶层页面和 iframe 都可能对应 Frame。 | 解释跨站 iframe、DOM 读取和等待定位的边界。 |
| [[Chrome Storage]] | Cookie、Cache、Local Storage、IndexedDB 和扩展存储等状态机制的总称。 | 影响登录态、页面复现、缓存命中和自动化隔离。 |

## 3. 爬虫工程术语

| 术语 | 精确定义 | 在系统中的关系 |
| --- | --- | --- |
| [[Crawler]] | 自动发现、请求、解析、规范化和保存 Web 数据的程序或流程。 | 是这些组件和策略的整体，而不是某个框架名称。 |
| [[Crawler Architecture]] | 将爬虫拆成发现、Frontier、调度、获取、解析、管道、存储和观测阶段的设计。 | 负责定义组件边界、状态和恢复方式。 |
| `Seed` | 爬虫开始运行时已知的初始 URL 或任务。 | 进入 [[URL Frontier]]，随后发现更多 URL。 |
| [[URL Frontier]] | 保存、筛选、去重、排序和分发待抓任务的动态集合。 | 连接发现、Policy、调度和限速。 |
| [[Request Scheduling]] | 决定哪个请求何时、以何优先级和并发度执行。 | 消费 Frontier，调用 [[HTTP Client]] 或 Browser。 |
| [[HTTP Client]] | 负责连接、请求、响应、超时、连接池和读取限制的客户端组件。 | 是静态 HTML/API 采集的低成本获取层。 |
| `Data Path` | 数据从 Document、内嵌状态、Network 响应或运行时 DOM 到实体结果的实际路径。 | 决定获取适配器和解析器，而不是先决定自动化框架。 |
| `Request Profile` | 描述可复现请求所需的 URL、Method、Headers、Body、State 和请求策略。 | 将 [[Chrome DevTools]] 的 Network 证据转换为 [[HTTP Client]] 输入。 |
| `Hybrid Acquisition` | 先用浏览器完成登录/初始化，再用 HTTP Client 批量请求可复现接口的采集方式。 | 兼顾浏览器运行时能力与 HTTP 请求吞吐。 |
| `Downloader` | 负责实际获取页面或资源的执行组件。 | 在 Scrapy 中由 Engine 调用，返回 Response。 |
| `Spider` | Scrapy 中定义起始请求、解析响应和继续发现请求的用户代码。 | 把 Response 转为 Item 或新 Request。 |
| [[HTML Parser]] | 将 HTML 文本解析为可查询节点结构的组件。 | 连接 Response、选择器和字段提取。 |
| `Item` | 一条结构化的采集结果，代表待清洗或保存的实体数据。 | 在 Scrapy 中从 Spider 流入 Item Pipeline。 |
| [[Data Pipeline]] | 清洗、规范化、校验、去重和持久化数据的处理链。 | 把解析结果变成可查询、可追踪的实体。 |
| `DupeFilter` | 根据请求指纹判断请求是否重复的过滤机制。 | 解决请求级去重，不等同于实体级去重。 |
| [[Deduplication]] | 防止 URL、请求或实体被重复处理和保存的策略集合。 | 分布在 Frontier、Scheduler 和 Data Pipeline。 |
| [[Rate Limiting]] | 限制单位时间内请求数量、并发或带宽的机制。 | 保护目标站点，也保护自身连接和解析资源。 |
| [[Retry and Backoff]] | 对可重试失败重新调度，并通过等待时间降低故障放大。 | 依赖错误分类、幂等性和 Retry Budget。 |
| `Backpressure` | 下游处理不过来时限制上游继续产生任务的反馈机制。 | 连接 Async Crawler、Queue、Parser 和 Data Pipeline。 |
| `Lease` | 任务被 Worker 临时占有的时间窗口，过期后可以恢复或重新分配。 | 是 Distributed Crawler 处理崩溃和重复执行的基础。 |
| `Ack` | 消费者向队列确认任务已经完成或进入下一状态的信号。 | 决定任务何时从队列中移除以及是否重试。 |
| `Dead Letter` | 无法继续处理或超过预算的任务隔离区。 | 保留失败证据，避免无限重试污染主队列。 |
| [[Crawl Policy]] | 定义允许访问的范围、授权、速率、数据边界和停止条件。 | 是爬虫的合规和运行约束，不是单纯的过滤器。 |
| [[Crawl Observability]] | 用日志、指标、Trace 和样本回答采集是否成功和数据是否可信。 | 横跨请求、队列、解析和存储阶段。 |

## 4. Backend、数据与安全术语

| 术语 | 精确定义 | 在系统中的关系 |
| --- | --- | --- |
| [[API]] | 为程序提供可调用能力和数据交换契约的接口。 | 通常通过 [[Route]]、HTTP 和 Schema 暴露。 |
| [[Route]] | 把 HTTP Method、Path 和请求交给后端处理函数的路由规则。 | 是 API 请求进入 Backend 的入口。 |
| [[Middleware]] | 位于请求进入业务处理前或响应返回后的可组合处理层。 | 可实现认证、日志、限流、CORS 和错误处理。 |
| [[Authentication]] | 确认请求者身份的过程。 | 产生 Session 或 Token，但不决定全部权限。 |
| [[Authorization]] | 判断已识别主体能否对资源执行某操作的过程。 | 位于 Authentication 之后，必须由 Backend 强制执行。 |
| [[OpenAPI]] | 描述路径、参数、认证、响应和 Schema 的机器可读 API 契约。 | 连接后端实现、客户端生成和爬虫解析校验。 |
| [[Queue]] | 在生产者和消费者之间暂存任务或消息的异步协调机制。 | 支撑调度、削峰、重试和分布式执行。 |
| [[Database]] | 持久化、查询和维护结构化或非结构化数据的系统。 | 接收 Data Pipeline 结果，并由 SQL、Transaction、Index 支撑。 |
| [[Transaction]] | 将多个数据库操作组织成满足一致性边界的原子工作单元。 | 保护任务状态、去重约束和实体写入。 |
| [[Index]] | 为加速特定查询建立的辅助数据结构。 | 用空间和写入成本换取查询性能。 |
| [[Cookie]] | 浏览器按域、路径和安全条件保存并发送的小型状态数据。 | 常用于关联 [[Session]]，也会影响 CSRF 风险。 |
| [[Session]] | 服务器或客户端用来关联连续请求的会话状态。 | 通常通过 Cookie、Token 或上下文传递。 |
| [[Same-Origin Policy]] | 限制一个 Origin 的脚本读取其他 Origin 资源的浏览器安全规则。 | 是 [[CORS]]、Storage、iframe 和站点隔离理解的前置。 |
| [[CORS]] | 服务器通过 HTTP 响应头声明跨源读取条件的机制。 | 放宽浏览器读取边界，不等于业务授权。 |
| [[CSRF]] | 利用浏览器自动携带身份状态诱导非预期有副作用请求的风险。 | 连接 Cookie、Session、Origin 检查和请求 Token。 |
| [[Observability]] | 用日志、指标、Trace 从外部行为推断系统内部状态的能力。 | 是 Backend 和 Crawl Observability 的共同工程基础。 |

## 术语使用规则

- Concept 正文第一次出现专业词时，必须写“中文解释 + 英文术语”，例如“请求调度（Request Scheduling）”；
- 有独立机制的术语必须使用对应 Concept 的双链；
- 只是实现细节的术语，必须在当前笔记的“关键术语”表中解释；
- 不允许连续出现三个以上没有解释、没有双链、没有来源的专业名词；
- 一个术语如果跨越多个层次，必须说明它在当前笔记中属于哪个层次。

## 使用边界

- 本页只负责术语定义、层次区分和查阅关系；
- 当前学习位置以 [[Start-Here]]、[[Current-Stage]] 和 [[Learning-Path]] 为准；
- 每次修订 Concept 时，从本索引检查首次出现的术语是否已经解释和关联。
