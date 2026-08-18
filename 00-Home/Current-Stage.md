---
type: dashboard
status: active
track: web-foundation
stage: 1
learning_state: current
current_concept: Browser
next_concept: URL
related:
  - "[[Start-Here]]"
  - "[[Learning-Path]]"
  - "[[00-Home/Maps/Stage-01-Web-Foundation.canvas]]"
---

# Current Stage

## 当前阶段

**Stage 1 — Web Foundation**

阶段问题：**浏览器如何从 URL 获得资源，并把它变成可以交互的页面？**

## 当前主概念

**[[Browser]]**

当前只需要把它理解为：Browser 是 Web 客户端，也是页面运行环境。它可以根据 URL 请求资源，处理 HTML、CSS 和 JavaScript，并提供可交互页面。

## 学习位置

```text
★ Browser → URL → HTTP → Request / Response → HTML / DOM → JavaScript → Fetch API → JSON
```

图中 ★ 是当前焦点，不是掌握状态。其他阶段和完整关系请回到 [[Learning-Path]] 或 [[Web-MOC]]。

## 当前只需要掌握

- Browser 是 Web Client；
- Browser 可以根据 URL 发起资源请求；
- Browser 会处理 HTML、CSS 和 JavaScript；
- Browser 提供可交互的页面环境；
- Browser ≠ 网页 ≠ 服务器。

## 暂时不用学

- Chromium Architecture；
- Renderer Process；
- Site Isolation；
- Chrome DevTools Protocol（CDP）；
- Fetch/XHR；
- CORS；
- Playwright；
- Crawler Architecture；
- HTTP/2、HTTP/3、WebSocket、SSE、Queue、Observability。

## 今日实验

只做一次基础观察：

1. 打开 `https://example.com/`；
2. 打开 Chrome DevTools → Network；
3. 刷新页面；
4. 找到 `Document` 请求；
5. 观察 URL、Method、Status、Response；
6. 进入 Elements，找到 `Example Domain`；
7. 确认 Browser 同时完成资源获取和可观察页面结构的形成；
8. 暂时不看 Fetch/XHR。

实验结果留给用户实际执行后补充，Agent 不代填。

## 唯一主下一步

[[URL]]：先理解 Browser 如何根据 URL 请求资源，再进入 HTTP。
