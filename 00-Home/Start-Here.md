---
type: home
status: active
track: web-foundation
stage: 1
learning_state: current
related:
  - "[[Current-Stage]]"
  - "[[Learning-Path]]"
  - "[[Web-MOC]]"
  - "[[00-Home/Maps/Stage-01-Web-Foundation.canvas]]"
  - "[[Obsidian_Web_Application_Learning_Agent_Spec_v3]]"
---

# Start Here

> 这是本 Vault 的唯一默认入口。先看这里，再进入当前阶段；不要从 Global Graph 开始。

## 我现在在哪

**Stage 1 — Web Foundation**

当前焦点：**[[Fetch API]]**。这表示当前教学窗口正在解释 Fetch API，不代表用户已经完成实验或掌握该概念。

```mermaid
flowchart LR
  A["Browser"] --> B["URL"]
  B --> C["HTTP"]
  C --> D["Request / Response"]
  D --> E["HTML / DOM"]
  E --> F["JavaScript"]
  F --> G["Fetch API"]
```

从 Browser 沿箭头向右看，这是当前阶段的主线，不是完整知识图谱。当前只需要把 Fetch API 放回 JavaScript、HTTP Request 和 HTTP Response 之间。

## 上一步与下一步

- 上一步：[[JavaScript Runtime]] → [[HTTP Response]]
- 当前：[[Fetch API]]
- 下一步：`JSON`（目前作为术语学习，不单独扩张 Concept）

## 今天最适合做什么

1. 打开 [[Current-Stage]]，只阅读当前焦点和“暂时不用学”。
2. 在 Chrome DevTools → Network 中观察一次 `fetch` 和一次 `xhr`。
3. 比较 Request、Response、`Content-Type` 和最终 DOM；本实验尚未执行，不预填结果。

预计：15～20 分钟。

## 当前项目

暂无已确认的 Project。当前采用浏览器 Network 观察作为最小学习实验，不创建空的 `EXP-*` 文件。

## 当前地图

- 当前阶段地图：[[00-Home/Maps/Stage-01-Web-Foundation.canvas]]
- 系统地图：[[00-Home/Maps/Web-System.canvas]]
- 线性路线：[[Learning-Path]]
- 完整系统地图：[[Web-MOC]]
- 术语查阅：[[Web-Terms]]（Reference，不是学习入口）

## 使用规则

每次学习只回答：**我在哪、当前只看什么、唯一下一步是什么、哪些内容暂时不用学。**
