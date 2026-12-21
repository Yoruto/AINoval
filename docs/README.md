# AINoval 文档中心

状态：**总体设计 FROZEN（含 D06-F01～F04）/ V0.1 IN PROGRESS（M0 核心探针 PASS、M1a PASS、策划与文风底座已增强，待 M0 静态复验与 M1b）**。

D01–D06 模块总纲保留原路径、决策与章节导航；专题保存原详细规范，不构成新的总体设计模块。开发计划按 M0–M6 拆分。

## 快速入口

| 任务 | 优先阅读 |
|---|---|
| 了解项目 | [设计索引](design/README.md)、[D01 总纲](design/D01_PROJECT_PRINCIPLES.md) |
| 权限与归档 | [D02 创作权限](design/D02/01_OWNER_AND_CREATIVE_AUTHORITY.md)、[正文归档](design/D02/03_MANUSCRIPT_APPROVAL_AND_ARCHIVE.md) |
| 项目与长期记忆 | [D03 立项](design/D03/02_PROJECT_INITIALIZATION.md)、[档案与记忆](design/D03/03_PROJECT_RECORDS_AND_MEMORY.md) |
| Agent 与 Skills | [岗位](design/D04/01_AGENT_ROLES_AND_COLLABORATION.md)、[Skills](design/D04/02_SKILL_CATALOG_AND_GENRE_PACKS.md) |
| 章节生产 | [WF04](design/D05/04_WF04_PRODUCTION.md)、[连续生产](design/D05/05_CONTINUOUS_PRODUCTION.md) |
| 工程与安全 | [原生集成](design/D06/02_ANTIGRAVITY_NATIVE_INTEGRATION.md)、[事务](design/D06/05_STORAGE_TRANSACTIONS_AND_RECOVERY.md)、[权限](design/D06/06_TRUST_BOUNDARY_AND_PERMISSIONS.md) |
| 自主进化 | [进化治理](design/D02/04_EVOLUTION_GOVERNANCE.md)、[学习](design/D04/04_SELF_LEARNING_AND_EVOLUTION.md)、[WF06](design/D05/07_WF06_EVOLUTION.md)、[版本](design/D06/07_CAPABILITY_VERSIONING_AND_BUDGET.md) |
| 开发执行 | [开发导航](development/README.md)、[M0 报告](development/M0_VALIDATION_REPORT.md)、[M1a 报告](development/M1A_VALIDATION_REPORT.md)、[技法卡目录](../studio/knowledge/README.md)、[测试矩阵](development/milestones/TEST_MATRIX.md) |

## 阅读规则

- 总纲与所属专题共同组成已冻结规范，原章节编号和决策 ID 不变；涉及正式操作必须同时阅读 D02 与 D06 对应门禁。
- 按当前任务加载相关专题，而非每次全量注入；只读规范不产生授权，示例不等于运行证据。
- D01–D06 各自负责项目原则、治理、生命周期、岗位/能力、流程、工程；不得借拆分放宽约束。不新增 D07；重大变更仍须作者裁决。

## 完整专题目录

### [D01_PROJECT_PRINCIPLES.md](design/D01_PROJECT_PRINCIPLES.md)

| 专题 | 内容 |
|---|---|
| [项目定位与长篇创作原则](design/D01/01_PROJECT_SCOPE.md) | 作品形态、平台、章节场景与滚动规划 |
| [质量优先与参考研究](design/D01/02_QUALITY_AND_RESEARCH.md) | Q01–Q12、P0–P4、文学研究与知识提炼 |
| [主动协作、项目隔离与自主进化](design/D01/03_COLLABORATION_AND_EVOLUTION.md) | 交互、四层资源、知识与能力进化 |
| [工程原则与 V0.1 范围](design/D01/04_ENGINEERING_AND_V01_SCOPE.md) | 文件驱动、W01–W12、MUST/SHOULD 与验收 |

### [D02_GOVERNANCE.md](design/D02_GOVERNANCE.md)

| 专题 | 内容 |
|---|---|
| [作者治理与创作权限](design/D02/01_OWNER_AND_CREATIVE_AUTHORITY.md) | Owner、CP0–CP3、委托边界 |
| [Canon 与正式事实变更](design/D02/02_CANON_CHANGE_CONTROL.md) | K01–K06、CN、CT、权威冲突 |
| [正文保护、审批与归档](design/D02/03_MANUSCRIPT_APPROVAL_AND_ARCHIVE.md) | MP、ML、正文版本、AP02、事务 |
| [自主进化权限与发布治理](design/D02/04_EVOLUTION_GOVERNANCE.md) | EP、资源分类、独立验证、UP、回滚 |
| [动态授权、异常审批与冲突裁决](design/D02/05_AUTHORIZATION_AND_CONFLICTS.md) | AT、授权交集、CF、RS、EX |
| [接管、恢复、审计与治理验收](design/D02/06_CONTROL_RECOVERY_AND_AUDIT.md) | 运行控制、迟到输出、AU/AL、综合测试 |

### [D03_LIFECYCLE.md](design/D03_LIFECYCLE.md)

| 专题 | 内容 |
|---|---|
| [生命周期与自由阶段推进](design/D03/01_LIFECYCLE_AND_STAGE_TRANSITIONS.md) | LC01–09、Completion、准备度 |
| [项目初始化与立项](design/D03/02_PROJECT_INITIALIZATION.md) | 六种入口、模板、立项书、原作及已有小说 |
| [基础档案、权威数据与检索](design/D03/03_PROJECT_RECORDS_AND_MEMORY.md) | PF01–18、实体、事件、状态、伏笔、派生 |
| [持续演化与长篇生产](design/D03/04_STORY_ITERATION_AND_PRODUCTION.md) | IT0–5、PG01–08、批次、停止 |
| [暂停、恢复与项目切换](design/D03/05_PAUSE_AND_RESUME.md) | PS、CK、RC、作者修改与预算 |
| [完结决策与最终审核](design/D03/06_COMPLETION_AND_FINAL_REVIEW.md) | ED、ET、FR、完结记录及番外 |
| [资产管理、迁移与知识沉淀](design/D03/07_ARCHIVE_EXPORT_IMPORT_MIGRATION.md) | AM、XP01–04、BK、导入、迁移 |

### [D04_AGENTS_AND_SKILLS.md](design/D04_AGENTS_AND_SKILLS.md)

| 专题 | 内容 |
|---|---|
| [Agent 岗位、协作与上下文](design/D04/01_AGENT_ROLES_AND_COLLABORATION.md) | 九岗位、独立实例、任务交接、三模式 |
| [Skills 清单与 Genre Packs](design/D04/02_SKILL_CATALOG_AND_GENRE_PACKS.md) | 四层能力、十五 Skills、按需加载 |
| [文风学习、机械化表达与审稿修订](design/D04/03_STYLE_AND_MANUSCRIPT_QUALITY.md) | 文风、人物语言、五视角、修订预算 |
| [自主学习与能力进化](design/D04/04_SELF_LEARNING_AND_EVOLUTION.md) | E1–E4、反馈、实验、独立评估 |
| [原生映射、参考与 V0.1 验收](design/D04/05_PLATFORM_REFERENCES_AND_ACCEPTANCE.md) | 参考、平台待验证及交付范围 |

### [D05_CORE_WORKFLOWS.md](design/D05_CORE_WORKFLOWS.md)

| 专题 | 内容 |
|---|---|
| [WF01 — 项目管理](design/D05/01_WF01_PROJECT.md) | 初始化、恢复、完结及资产 |
| [WF02 — 创意、设定与剧情规划](design/D05/02_WF02_DESIGN.md) | 世界观、T0–T3、滚动规划 |
| [WF03 — 参考研究](design/D05/03_WF03_RESEARCH.md) | 研究、文风、候选验证与知识采用 |
| [WF04 — 章节生产](design/D05/04_WF04_PRODUCTION.md) | 十步流程、章节契约、场景上下文、审稿及 Canon |
| [目标驱动连续生产](design/D05/05_CONTINUOUS_PRODUCTION.md) | 多章、动态批次、预算及恢复 |
| [WF05 — 创作复盘](design/D05/06_WF05_RETROSPECTIVE.md) | 单章到全书复盘、问题分流 |
| [WF06 — 自主进化](design/D05/07_WF06_EVOLUTION.md) | 触发、实验、发布、激活与降级 |

### [D06_ANTIGRAVITY_IMPLEMENTATION.md](design/D06_ANTIGRAVITY_IMPLEMENTATION.md)

| 专题 | 内容 |
|---|---|
| [框架与小说项目目录](design/D06/01_REPOSITORY_AND_PROJECT_LAYOUT.md) | 框架、私有工作区、可信存储及部署 |
| [Antigravity 原生集成](design/D06/02_ANTIGRAVITY_NATIVE_INTEGRATION.md) | Agents、Rules、Skills、Workflow、Hooks、权限 |
| [数据契约与上下文检索](design/D06/03_DATA_CONTRACTS_AND_CONTEXT.md) | 十类契约、正文格式、稳定 ID、四级检索 |
| [Python 业务工具](design/D06/04_PYTHON_CLI.md) | CLI 命令、确定性职责与可信调用 |
| [正式存储、事务与恢复](design/D06/05_STORAGE_TRANSACTIONS_AND_RECOVERY.md) | 快照、HEAD、单写、代次、审计与幂等 |
| [可信权限与安全降级](design/D06/06_TRUST_BOUNDARY_AND_PERMISSIONS.md) | 真实隔离、可信报告、授权、人工降级 |
| [能力版本、进化与模型预算](design/D06/07_CAPABILITY_VERSIONING_AND_BUDGET.md) | 候选、资源锁、激活、回滚及计量 |
| [资产迁移、测试与交付](design/D06/08_ASSETS_AND_ACCEPTANCE.md) | XP 包、迁移、文学门限、端到端验收 |

### [V0.1_DEVELOPMENT_PLAN.md](development/V0.1_DEVELOPMENT_PLAN.md)

| 专题 | 内容 |
|---|---|
| [M0 — Antigravity 实机验证](development/milestones/M0_PLATFORM_VALIDATION.md) | 环境、原生能力、隔离与报告 |
| [M1 — 最小章节闭环](development/milestones/M1_CHAPTER_LOOP.md) | Python、章纲、创作、审核、归档 |
| [M2 — 长期记忆与连续生产](development/milestones/M2_MEMORY_AND_PRODUCTION.md) | Canon、检索、三章与恢复 |
| [M3 — 完整策划与文学能力](development/milestones/M3_CREATIVE_CAPABILITIES.md) | 九岗位、十五 Skills、文风与三模式 |
| [M4 — 自主学习与进化](development/milestones/M4_SELF_EVOLUTION.md) | 实验、独立评估、升级与回滚 |
| [M5 — 项目生命周期与资产](development/milestones/M5_LIFECYCLE_AND_ASSETS.md) | 完结、导入导出、备份、迁移、短篇 |
| [M6 — V0.1 正式验收](development/milestones/M6_RELEASE_ACCEPTANCE.md) | 二十章、千章模拟、质量与终验 |
| [V0.1 测试矩阵](development/milestones/TEST_MATRIX.md) | T-NATIVE 至 T-E2E、正反向与文学测试 |

[最终一致性审核](design/FINAL_DESIGN_REVIEW.md) · [拆分前冻结版本](https://github.com/Yoruto/AINoval/tree/77f06562805f7dad95ae1ad85084b7d9ccf9d4fb/docs)
