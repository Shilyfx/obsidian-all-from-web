---
type: path
status: active
learning_state: current
related:
  - "[[Start-Here]]"
  - "[[Current-Stage]]"
  - "[[00-Home/Maps/Stage-01-Web-Foundation.canvas]]"
---

# Learning Path

> 这是学习顺序，不是知识图谱。动态 `current`、`next` 和 `stage` 以 `99-System/State/learning-state.json` 为机器可读真值；本页只负责展示。

## 当前主线：Stage 1 — Web Foundation

```text
Browser
→ URL
→ HTTP
→ HTTP Request
→ HTTP Response
→ HTML
→ DOM
→ JavaScript Runtime
→ Fetch API
→ JSON（数据格式 checkpoint，不单独建档）
```

当前展示状态由 State 文件驱动，当前焦点仍为 `Browser`，唯一下一步仍为 `URL`。用户尚未完成 Browser 实验，因此不自动推进。

### Stage 1 Gate

- [ ] 能用自己的话解释 Browser、URL、HTTP、Request/Response、HTML、DOM、JavaScript Runtime 的边界；
- [ ] 能在 DevTools 找到 Document、Method、Status、Request/Response Headers；
- [ ] 完成 `https://example.com/` 的 Document/Elements 观察实验；
- [ ] 只有通过当前 Gate，才考虑进入 URL 之后的下一学习窗口。

## Stage 2 — Full-Stack Data Flow

```text
User Action
→ Frontend
→ HTTP/API Request
→ Route / Backend
→ Database
→ API Response
→ DOM / UI
```

这一阶段回答“用户操作如何经过前端、后端和数据库，再回到页面”，不是把 API、Backend、Route 和 Database 串成无条件的单向课程顺序。

## Stage 3 — State and Auth

### Identity

```text
Browser State
→ Cookie / Token
→ Authentication
→ Session / User
→ Authorization
→ Protected Resource
```

### Cross-Origin

```text
Origin
→ Same-Origin Policy
→ Cross-Origin Request
→ CORS
```

Identity 解决“请求者是谁、能做什么”；Cross-Origin 解决“浏览器是否允许跨源读取”，两者不能强行串成一条线。

## Stage 4 — Crawler

```text
目标数据在哪里？
├─ HTML Response
│  → HTTP Client + HTML Parser
├─ API Response
│  → HTTP Client + structured data
└─ 必须运行 JavaScript / 交互
   → Browser Automation

最终
→ Data Pipeline
```

这是采集路径决策，不是“Crawler → HTTP Client → HTML Parser → API Crawling”的固定流水线。

## Stage 5 — Browser Automation

```text
Browser Automation
→ Playwright
→ BrowserContext
→ Page
→ Locator
```

旁支：`Page → Network Observation`；`BrowserContext → Cookie / Storage`。这些未来节点当前只在地图中表达，不自动创建 Concept 文件。

## Stage 6 — Browser Extension

```text
Page DOM
↔ Content Script
↔ Messaging
↔ Service Worker
↔ Storage / Backend
```

`Manifest` 是旁侧配置入口，不是必须插入主数据流的运行时节点。

## 路径规则

- 每次只推进一个主问题；
- 每次教学结束只给一个主下一步；
- 用户真实任务可以提前引入后置知识，但必须补回最低前置；
- `status` 表示掌握程度，`learning_state` 表示当前是否出现在学习视野；两者不能互换；
- `learning_state: completed` 只有在通过当前 Stage Gate 且 `status != seed` 后才允许使用。
