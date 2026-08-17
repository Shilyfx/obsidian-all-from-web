---
type: dashboard
status: active
track: web-foundation
stage: 1
learning_state: current
related:
  - "[[Start-Here]]"
  - "[[Learning-Path]]"
  - "[[Fetch API]]"
  - "[[00-Home/Maps/Stage-01-Web-Foundation.canvas]]"
---

# Current Stage

## 当前阶段

**Stage 1 — Web Foundation**

阶段问题：**浏览器如何从 URL 获得资源，并把它变成可以交互的页面？**

## 当前主概念

**[[Fetch API]]**

当前只需要把它理解为：JavaScript 调用浏览器网络能力的接口。它会产生 HTTP Request，得到 HTTP Response，再由 `json()`、`text()` 或流读取 Body。

## 学习位置

```text
Browser → URL → HTTP → Request / Response → HTML / DOM → JavaScript → ★ Fetch API
```

图中 ★ 是当前焦点，不是掌握状态。其他阶段和完整关系请回到 [[Learning-Path]] 或 [[Web-MOC]]。

## 当前只需要掌握

- Fetch API 不是数据类型，而是 JavaScript Web API；
- `Fetch/XHR` 是 DevTools 分类，包含 Fetch API 和 XMLHttpRequest；
- `fetch()` 返回 Promise，fulfilled 不代表 HTTP 或业务成功；
- `Request`、`Response` 和 HTTP 线路消息属于不同层次；
- Response Body 需要显式用 `json()`、`text()`、`blob()` 或流读取。

## 暂时不用学

- Chromium 多进程和 Site Isolation；
- CDP Domain、Target 和低层事件；
- HTTP/2 Frame、HPACK、HTTP/3；
- WebSocket、SSE 和复杂实时协议；
- Distributed Crawler、Queue、Observability；
- Playwright 高级并发和浏览器指纹。

## 今日实验

在 Chrome DevTools → Network 中：

1. 找到一次 `Document` 请求；
2. 找到一次 `fetch` 或 `xhr` 请求；
3. 对比 Initiator、Method、Status、Headers 和 Response；
4. 在 Console 中确认响应是否最终影响 DOM。

实验结果留给用户实际执行后补充，Agent 不代填。

## 唯一主下一步

`JSON`：先理解 Fetch Response 如何变成结构化数据，再进入 Stage 2 的 [[API]]。
