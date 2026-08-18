---
type: moc
domain: web
status: active
learning_state: reference
created: 2026-08-17
updated: 2026-08-18
aliases:
  - Web 系统地图
related:
  - "[[Start-Here]]"
  - "[[Learning-Path]]"
  - "[[Current-Stage]]"
  - "[[Web-Terms]]"
  - "[[Obsidian_Web_Application_Learning_Agent_Spec_v3]]"
source_quality: mixed
---

# Web-MOC

> 这是 Web/Application 的系统地图，不是学习入口，也不是所有 Concept 的目录。学习请从 [[Start-Here]] 开始；线性顺序请看 [[Learning-Path]]。

## 当前学习区域

- 当前阶段：[[Current-Stage]]
- 当前主线：Stage 1 — Browser → URL → HTTP → Request/Response → HTML/DOM → JavaScript → Fetch API
- 当前地图：[[00-Home/Maps/Stage-01-Web-Foundation.canvas]]

## 系统地图

[[00-Home/Maps/Web-System.canvas]]

```mermaid
flowchart LR
  A["Web"] --> B["Browser"]
  A --> C["HTTP / Network"]
  A --> D["Frontend"]
  A --> E["Backend"]
  E --> F["Database"]
  A -.-> G["Crawler / Automation / Extension"]
```

从 Web 的主要区域理解系统位置即可。这里不展开节点细节，也不代表学习顺序；复杂双链和 Local Graph 保留在 Concept 层。

## 主要区域

| 区域 | 入口概念 | 当前定位 |
| --- | --- | --- |
| Browser | [[Browser]] | Stage 1 主线 |
| Network | [[HTTP]] | Stage 1 主线 |
| Frontend | [[HTML]] / [[DOM]] | Stage 1 主线 |
| Backend | [[API]] / [[Backend]] | Stage 2 |
| Database | [[Database]] | Stage 2 |
| Security / State | [[Cookie]] / [[CORS]] | Stage 3 |
| Crawler | [[Crawler]] / [[HTTP Client]] | Stage 4 |
| Automation | [[Browser Automation]] | Stage 5 |
| Extension | [[Chrome Extension Architecture]] | Stage 6 |

## 复杂度如何隐藏

- `current`：当前学习窗口可见；
- `next`：当前主线唯一下一步；
- `later`：本阶段稍后再看；
- `parked`：保留但当前隐藏；
- `reference`：查阅资料，不代表学习顺序。

`current`、`next` 和阶段以 `99-System/State/learning-state.json` 为真值；`learning_state: completed` 只有在 `status` 不再是 `seed` 时才成立。

## Reference

- [[Web-Terms]]：查阅型术语表，不建议从头学习；
- [[Official Web Teaching Sources]]：官方教学资料索引；
- [[Obsidian_Web_Application_Learning_Agent_Spec_v3]]：当前运行规范；
- [[Obsidian_Web_Application_Learning_Agent_Spec_v2]]：历史规范，仅作迁移参考。
