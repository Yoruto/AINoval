# AINoval — 设计基线与讨论进度

AINoval（NovelStudio）是面向中文小说的 AI 协作工作室，仅以 Google Antigravity 为目标平台。2026-12-01 作者确认压缩路线，并确认 D03-10 B、D04 B、D05 B、D06 B；2026-12-02 作者基于可行性审核明确确认四项工程落地裁决（D06-F01～F04：完全信任整个工作区的防误操作模型、盲审读者 `tools: []` 隔离、M1 拆分为 M1a 文学闭环先行 + M1b 事务底座加固、Agent 极简语义 Schema 至底层治理代号自动映射）。本文为设计索引，不代表实现结果。

| 模块 | 文档 | 状态 |
|---|---|---|
| D01 项目定位与设计原则 | [D01_PROJECT_PRINCIPLES.md](D01_PROJECT_PRINCIPLES.md) | FROZEN |
| D02 作者权限与决策机制 | [D02_GOVERNANCE.md](D02_GOVERNANCE.md) | FROZEN |
| D03 小说项目生命周期 | [D03_LIFECYCLE.md](D03_LIFECYCLE.md) | FROZEN |
| D04 Agents 与 Skills | [D04_AGENTS_AND_SKILLS.md](D04_AGENTS_AND_SKILLS.md) | FROZEN |
| D05 核心创作 Workflow | [D05_CORE_WORKFLOWS.md](D05_CORE_WORKFLOWS.md) | FROZEN |
| D06 Antigravity 工程实现 | [D06_ANTIGRAVITY_IMPLEMENTATION.md](D06_ANTIGRAVITY_IMPLEMENTATION.md) | FROZEN |

## 专题化文档

完整专题导航见 [文档中心](../README.md)。原 D01–D06 文件保留总纲及原章节导航；详细规范迁移至各模块目录，不改变冻结决策。开发任务见 [M0–M6 与测试矩阵](../development/README.md)。

## 路线迁移

原 D04–D20 议程由新 D04–D06 替代，不再逐项冻结普通设计决策。历史模块映射如下（不是新增模块）：

| 原议程 | 新归属 |
|---|---|
| D04 自动化创作模式 | D04、D05 |
| D05–D08 创意、世界、人物、剧情 | D05（方法由 D04 Skills 实现） |
| D09–D11 Agent、Skills、文风 | D04 |
| D12–D13 上下文、章节与场景 | D05、D06 |
| D14–D15 文学质量、审稿修订 | D04、D05 |
| D16 Canon 与长期记忆 | D05、D06 |
| D17 作者偏好 | D04、D05 |
| D18 质量评估与 Benchmark | D04 原则、D06 验收 |
| D19–D20 平台、工程、数据、测试 | D06 |

D05 覆盖从创意、设定、剧情规划到章节生产、独立审稿、定向修订、Canon/记忆、归档及进化闭环。D06 覆盖 Antigravity 原生机制、目录和存储、Rules/Skills/Workflows/Hooks、必要 Python 工具、V0.1 开发与验收。

## 设计边界

- FROZEN 指作者确认业务设计，不表示工程已实现；后续明确作者决定优先于历史提案。
- D02 AP02 是条件自动归档，配置不自动生成授权；D03 B 是稳定生命周期与动态策略，九阶段不强制线性，独立 Completion，导出 XP01–04。
- D04 B 为九类岗位、十五个初始 Skills、独立审稿与受控自主进化。文学方法优先 Skills，普通实现采用合理默认；不自研通用编排框架。
- 工程可简化，不能降低 D01–D03 治理、质量、项目上下文隔离、确定性提交门禁和独立评价底线。按 D06-F01 受信任工作区模型，采用岗位 `tools` 裁剪、Hooks 防呆护栏与 Python CLI 状态机防止误操作与越界，不设防恶意逃逸的 OS 级物理写沙箱阻塞门槛。
- 真实创作尽早启动；M1 内部按 M1a（首章文学闭环）→ M1b（事务存储加固）推进，再向三章及完整验收逐步扩展。既有二十章、短篇完整生命周期、千章模拟等验收目标保留；目前尚未执行。
- D05 B 为目标驱动与六个标准业务 Workflow，章节契约、场景创作、独立审核、原子归档及进化闭环。
- D06 B（含 F01–F04 裁决）为受信任原生工作区 + 轻量 Python 工具、治理编码防腐层、独立项目命名空间、不可变快照/HEAD、确定性门禁提交与受控进化。

## 总体设计结束

D01–D06 全部 FROZEN，后续不新增总体设计模块。详见 [最终一致性审核](FINAL_DESIGN_REVIEW.md) 与 [V0.1 开发计划](../development/V0.1_DEVELOPMENT_PLAN.md)。下一步推进 M0–M6 实机验证与纵向开发。
