---
title: "Vault QA Before"
type: audit
status: completed
created: 2026-08-18
branch: codex/overnight-vault-audit-20260818
baseline: a4224b58fb2fbd425ab82617705590265f84e5e3
---

# Vault QA Before

本报告记录 Phase 2 控制面建立后的只读验证结果。验证器没有写回任何笔记、Frontmatter、链接或 Canvas；发现项保留给后续指定 Phase 或 Manual Review。

## 执行信息

- 验证器：`99-System/Tools/vault_check.py`
- 运行方式：`python3 99-System/Tools/vault_check.py`
- 仓库：`All from Web`
- 工作分支：`codex/overnight-vault-audit-20260818`
- 主分支：未修改

## 结果摘要

| 检查项 | 结果 |
| --- | --- |
| Markdown files | 70（含本次新增治理文件） |
| Concept files | 60 |
| Concept status | `seed: 60` |
| learning_state | `current: 1`，`next: 1`，`later: 5`，缺失 53 |
| Current | `02-Concepts/browser/Browser.md` |
| Next | `02-Concepts/web/URL.md` |
| Browser learning_state | `current` |
| URL learning_state | `next` |
| Invalid status | none |
| Invalid learning_state | none |
| Evidence warnings | none |
| Large seed without Core/Later/Reference | Browser、DOM、Fetch API |
| Broken or unresolved links | 存在，见下方 |
| Self-links | 存在，主要为 Concept 同名自链 |
| Canvas findings | `00-Home/Maps/Web-System.canvas` 有 9 个节点，超过七节点教学图规则；Phase 5 只校验，不重写 |

## Broken or unresolved links

验证器按真实文件名检查，以下内容未解析为现有目标：

- `00-Home/Web-Terms.md`：`[[Concept]]`
- 审计报告中的占位符：`[[Server]]`、`[[HTTP Header]]`、`[[EXP-001-实验标题]]`、`[[P1-项目名]]`、`[[双链]]`、`[[已有 Concept]]`、`[[问题标题]]`、`[[Concept]]`
- v2 历史规范中的历史模板占位符：`[[双链]]`、`[[已有 Concept]]`、`[[EXP-001-实验标题]]`、`[[P1-项目名]]`、`[[问题标题]]`、`[[HTTP Header]]`、`[[Server]]`

审计报告中的占位符和历史规范中的占位符不在本阶段自动补文件；它们进入 Manual Review 或保持历史原样。

## Self-links

发现多处 `[[本文件同名]]` 关系，包括 API、Authentication、Backend、Browser、DOM、HTML、JavaScript Runtime、HTTP、URL、Cookie、Session、Database、Crawler 相关 Concept。它们属于旧模板或同名术语关系，Phase 3 只在明确的可见性迁移范围内处理，不批量删除。

## Manual Review

1. 是否清理旧模板同名自链：需要逐篇判断语义，暂不批量操作。
2. 是否把历史规范内的占位链接改成普通代码文本：v2 仅作历史参考，暂不改正文。
3. `Web-System.canvas` 的 9 节点是否属于系统地图而非教学图：按任务要求保留并在 Phase 5 记录，不将系统地图误当 Stage 1 教学图。
4. Browser、DOM、Fetch API 的大体量 seed 是否应折叠：由 Phase 4 在指定九篇文件中处理，其余不自动扩展。

## Validator output

```text
Vault: /Users/Shilyfx/Library/Mobile Documents/iCloud~md~obsidian/Documents/All from Web
Markdown files: 70
Concept files: 60
Concept status counts: {'seed': 60}
Concept learning_state counts: {'current': 1, 'later': 5, 'next': 1}
Current: ['02-Concepts/browser/Browser.md'] (1)
Next: ['02-Concepts/web/URL.md'] (1)
Browser learning_state: current
URL learning_state: next
Invalid status: none
Invalid learning_state: none
Missing learning_state: 53
Evidence warnings: none
Large seed without Core/Later/Reference: Browser, DOM, Fetch API
Broken or unresolved links: present; see report above
Self-links: present; see report above
Canvas findings: 00-Home/Maps/Web-System.canvas: 9 nodes (>7 visual rule)
```
