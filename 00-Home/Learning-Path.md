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

> 这是学习顺序，不是知识图谱。每个阶段只保留一条主线；旁支进入 `later`、`parked` 或 `reference`。

## 当前主线：Stage 1 — Web Foundation

```text
Browser → URL → HTTP → HTTP Request → HTTP Response → HTML → DOM → JavaScript → Fetch API → JSON
```

当前焦点：[[Fetch API]]

当前阶段只要求能解释：浏览器如何发出请求、收到响应、获得 HTML/JSON，并由 JavaScript 或 DOM 继续处理。

### Stage 1 Gate

- [ ] 能用自己的话解释 URL 到页面显示的大致过程；
- [ ] 能在 DevTools 找到 Document、Fetch/XHR、Method、Status、Request/Response Headers；
- [ ] 能解释 HTML、DOM、JavaScript 和 Fetch API 的边界；
- [ ] 完成至少一次观察实验后，再考虑进入下一阶段。

## 后续阶段主线

### Stage 2 — Full-Stack Data Flow

```text
Frontend → API → Backend → Route → Database → JSON → DOM
```

### Stage 3 — State and Auth

```text
Cookie → Session → Authentication → Authorization → CORS
```

### Stage 4 — Crawler

```text
Crawler → HTTP Client → HTML Parser → API Crawling → Browser vs HTTP 判断
```

### Stage 5 — Browser Automation

```text
Playwright → Locator → BrowserContext → Network Observation
```

### Stage 6 — Browser Extension

```text
Manifest → Content Script → Messaging → Service Worker → Storage → Backend
```

## 不进入当前主线的内容

以下内容保留在知识库中，但不出现在 Stage 1 默认入口：Chromium Architecture、Chrome DevTools Protocol、Chrome Site Isolation、HTTP/2/HTTP/3、WebSocket、SSE、Crawler Architecture、Distributed Crawler、Queue、Observability、GraphQL、Webhooks 和 Scrapy。

## 路径规则

- 每次只推进一个主问题；
- 每次教学结束只给一个主下一步；
- 用户真实任务可以提前引入后置知识，但必须补回最低前置；
- `status` 表示掌握程度，`learning_state` 表示当前是否出现在学习视野；两者不能互换。
