# Repository Agent Guardrails

> 本文件是本仓库当前执行层规则。它把 v3 规范落到文件、状态、可见性和提交纪律上。

## 1. 生效范围与优先级

1. 本文件适用于本仓库内的学习、教学、审计、整理、实验记录和 Git 操作。
2. `Obsidian_Web_Application_Learning_Agent_Spec_v3.md` 是当前学习治理规范。
3. `Obsidian_Web_Application_Learning_Agent_Spec_v2.md` 仅作历史参考，不得作为新修改依据。
4. 用户当前明确指令优先于仓库规则；无法安全判断时进入 Manual Review 并跳过。
5. 普通结构性修改不需要另行确认；超出任务范围的内容不得顺手加入。
6. 本仓库的目标是可解释、可验证、可实践、可检索的 Web/Application System 学习路径。

## 2. 当前学习窗口

1. 当前学习焦点只有 `Browser`，它的 `learning_state` 必须是 `current`。
2. 当前主线下一步只有 `URL`，它的 `learning_state` 必须是 `next`。
3. `current` 和 `next` 在 Concept 文件中各自最多一个；不得为了好看制造多个主线节点。
4. 当前状态不是掌握状态。没有用户证据时，Concept 的 `status` 保持 `seed`。
5. 不得因为笔记存在、笔记变长、建立双链、进入 Graph、完成整理或提出问题而提升状态。
6. 不得自动把 `parked` 节点推进为 `later`、`next` 或 `current`。
7. 不得因为一阶段笔记完成而批量推进后续阶段。

## 3. 允许的枚举

### 3.1 Concept 掌握状态

Concept 的 `status` 只能使用以下值：

```text
seed | understood | verified | applied | solid
```

状态提升必须有用户明确表述、用户自己的解释、真实实验结果或项目实际使用证据。

### 3.2 学习可见性

Concept 的 `learning_state` 只能使用以下值：

```text
current | next | later | completed | parked | reference
```

`completed` 表示路径或课程项已经完成，不表示用户掌握该知识；它不能替代 `status`。

### 3.3 文件职责

文件的 `type` 应与职责一致：

```text
concept | map | glossary | source | system-spec | audit | home
```

无法安全判断类型时不要猜，写入审计报告的 Manual Review。

## 4. 笔记分层

每个主动教学 Concept 默认使用以下结构：

```markdown
## Core
## Later
## Reference
```

1. `Core` 只回答当前学习问题，给出必要术语、最小流程和一个可验证结论。
2. `Later` 保存重要但不应打断当前主线的进阶内容。
3. `Reference` 保存规范、边界、资料和查阅入口，不冒充当前课程。
4. 已有的专业内容优先折叠或移动到 Later/Reference，不因追求简短而删除。
5. Glossary、Source、Audit 和旧规范不强行套用 Concept 三层结构。
6. 不得为了填满文件而扩写泛化定义、无证据的关系或重复术语表。

## 5. Visual First

1. 每个主动教学 Concept 的开头优先提供一个短流程、Mermaid 图或等价 ASCII 图。
2. 单图只回答一个问题；图中最多七个有意义节点。
3. 图下必须有一段解释节点顺序、输入输出和边界；图不是装饰。
4. 超过七个节点的系统关系放入 Canvas 或 System Map，不塞进当前 Concept。
5. Canvas 也遵守七节点规则；未来阶段地图可以用文本节点表达尚未建立的未来概念，但不得创建对应 Markdown。

## 6. 关系与链接纪律

1. 修改前先搜索已有文件、同义词、现有双链和 Canvas 节点，避免重复创建。
2. 只建立能解释学习顺序或系统关系的链接；机械模板链接必须清理。
3. 链接目标必须真实存在，除非它明确标记为未来文本节点或 Manual Review。
4. 不得把同名自链、通用词、模板占位符或无关词汇当作知识关系。
5. 任何新增关系都要能用一句话说明“为什么从 A 到 B”。
6. 不为了消除 Graph 中的孤点而虚构关系；孤点可以保留为 parked/reference。

## 7. Concept 与阶段边界

1. 当前 Stage 1 主线是 `Browser → URL → HTTP → Request → Response → HTML → DOM → JavaScript Runtime → Fetch API → JSON`。
2. 当前治理只允许明确可见性，不得借机扩写 CSS、Playwright、扩展 API 或完整后端课程。
3. Backend、Crawler、Browser Automation 和 Browser Extension 可登记为未来阶段，但不自动进入当前窗口。
4. 没有明确用户证据时，不得新建 EXP、项目、实验结果或“已完成”记录。
5. 不得新建用户未要求的 Playwright、Locator、BrowserContext、Manifest、Content Script、Messaging、Service Worker 等 Concept。
6. 技术名词的解释必须说明它在系统中解决什么问题，并链接到已有的上下游概念。

## 8. 用户证据优先

1. 用户关于“我已经会什么”的陈述只影响教学深度和选材，不直接把 `status` 改为掌握状态。
2. 用户在对话中的追问是理解信号，但不是完成证据。
3. 用户提供的代码、请求、响应、实验输出和项目行为可以作为候选证据；仍需在笔记中明确记录来源。
4. 证据不足、互相冲突或无法定位来源时，写入 `Manual Review`，保持原状态。
5. 不得把 Agent 写出的解释、链接或测试通过误写成用户掌握证据。

## 9. 审计、验证与安全修改

1. 审计必须先读再改；必须保留基线、分支、提交和变更文件记录。
2. 验证器必须只读，不得自动改 Frontmatter、正文、链接、Canvas 或状态。
3. 批量操作只能做明确、可逆、可审计的机械修改；涉及语义的内容逐篇处理。
4. 任何大规模改动前先检查 `git status`、`git diff` 和目标文件是否已有用户改动。
5. 不删除已有专业内容；不移动文件，除非任务明确要求且链接可安全修复。
6. 不覆盖用户工作，不使用 reset --hard、checkout --、clean、force push 或 mass deletion。
7. QA 失败时先生成报告，不能为了绿色结果关闭检查或伪造证据。
8. 无法安全修复的项统一写入审计报告的 Manual Review，并跳过自动处理。

## 10. 提交纪律

1. 每个 Phase 按任务要求使用精确提交信息；不把无关文件混入提交。
2. 提交前运行 diff 检查，并核对变更统计和文件清单。
3. 提交后检查工作区、当前分支和最近提交。
4. 任何 push 都必须明确目标分支；禁止修改或推送 `main`。
5. 未经用户明确要求，不创建 PR、不合并分支、不改远端默认分支设置。
6. 最终报告必须列出完成项、跳过项、Manual Review、验证结果和远端分支。

## 11. Manual Review 格式

遇到不能安全判断的项，使用以下格式记录：

```markdown
### Manual Review: <短标题>
- 文件：`相对路径`
- 观察：只写已看到的事实
- 不确定性：说明缺少什么判断依据
- 处理：跳过，不自动修改
- 后续：需要用户或后续阶段提供的证据
```

## 12. 完成定义

只有同时满足以下条件，阶段才可标记完成：

1. 指定文件已处理，未扩大任务范围；
2. 状态和可见性仍符合当前学习窗口；
3. 链接、Canvas、Frontmatter 和验证器检查已运行；
4. 变更已用要求的提交信息提交；
5. 仍不能判断的内容已进入 Manual Review；
6. 未修改 `main`，远端动作只作用于指定工作分支。

本文件只负责治理边界；具体课程内容仍以 v3 和用户当前问题为准。
