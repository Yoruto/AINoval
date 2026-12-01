# D04 — Agents 与 Skills

状态：**FROZEN（作者确认方案 B）**
日期：2026-12-01
依赖：[D01](D01_PROJECT_PRINCIPLES.md)、[D02](D02_GOVERNANCE.md)、[D03](D03_LIFECYCLE.md)

本文为业务设计基线，不是 Antigravity 配置或实现报告。D01–D03 治理、项目隔离、正式归档及进化门禁继续有效；不因精简岗位或工程机制降低独立审核、授权或质量底线。仅支持 Google Antigravity，不引入其他 Agent 平台兼容或自研通用编排器。

本文件保留模块总纲与专题导航；详细正文按原章节迁移到下方专题。原有决策编号、状态、治理与验收范围保持不变。阅读完整规范须同时查阅所列专题。

## 专题索引

| 专题 | 原章节 | 内容 |
|---|---|---|
| [Agent 岗位、协作与上下文](D04/01_AGENT_ROLES_AND_COLLABORATION.md) | 3、4 | 九岗位、独立实例、任务交接、三模式 |
| [Skills 清单与 Genre Packs](D04/02_SKILL_CATALOG_AND_GENRE_PACKS.md) | 5 | 四层能力、十五 Skills、按需加载 |
| [文风学习、机械化表达与审稿修订](D04/03_STYLE_AND_MANUSCRIPT_QUALITY.md) | 6、7 | 文风、人物语言、五视角、修订预算 |
| [自主学习与能力进化](D04/04_SELF_LEARNING_AND_EVOLUTION.md) | 8 | E1–E4、反馈、实验、独立评估 |
| [原生映射、参考与 V0.1 验收](D04/05_PLATFORM_REFERENCES_AND_ACCEPTANCE.md) | 9、10 | 参考、平台待验证及交付范围 |

## 1. 决策登记

| 决策 | 已确认结论 |
|---|---|
| D04-01 | 方案 B：9 类稳定 Agent 定义，动态实例化专业任务 |
| D04-02 | 总编辑中心化调度，按依赖顺序执行、独立任务并行 |
| D04-03 | 辅助、协作、全自动共享业务核心，默认协作 |
| D04-04 | 四层能力体系，15 个初始核心 Skill 包 |
| D04-05 | 多来源文风研究、抽象技法、项目专属文风及人物语言 |
| D04-06 | 源头优化与独立审稿、定向修订，真实文学质量优先 |
| D04-07 | E1 知识、E2 能力持续进化，E3 基础策略支持 |
| D04-08 | 隔离对照、独立评价、授权发布、监测与回滚 |
| D04-09 | Antigravity 原生优先，确定性 Python 辅助 |
| D04-10 | V0.1 最小完整工作室，真实创作驱动迭代 |

上述编号仅供追溯，不是十轮审批流程。岗位与初始 Skill 集合是确认的基线，内部方法、数量增长、预算参数可在既有治理范围内优化。

## 2. 架构

Agent 定义职责与边界；Skill 定义专业方法；Workflow 组织任务及依赖；Rule 保护不变量。文学方法优先写入 Skills，不把创作审美固化为大量强制程序规则。

作者 → 总编辑 → 创作岗位（策划、研究、主笔、独立审稿、修订、归档）。独立进化系统（学习、评估、发布门禁）使用受控反馈与样本改进共享能力。正式发布门禁是受保护的确定性控制，不是一个仅凭提示词获得权力的 Agent。创作 CP/AP 与进化 EP 授权分开。共享 Skills 与私有项目数据分层，项目锁定资源版本。

## 3. 核心岗位

完整正文见 [Agent 岗位、协作与上下文](D04/01_AGENT_ROLES_AND_COLLABORATION.md)。原第 3 节已迁移，规范继续有效。

## 4. 协作与上下文

完整正文见 [Agent 岗位、协作与上下文](D04/01_AGENT_ROLES_AND_COLLABORATION.md)。原第 4 节已迁移，规范继续有效。

## 5. Skills

完整正文见 [Skills 清单与 Genre Packs](D04/02_SKILL_CATALOG_AND_GENRE_PACKS.md)。原第 5 节已迁移，规范继续有效。

## 6. 文风与机械化表达优化

完整正文见 [文风学习、机械化表达与审稿修订](D04/03_STYLE_AND_MANUSCRIPT_QUALITY.md)。原第 6 节已迁移，规范继续有效。

## 7. 审稿与修订

完整正文见 [文风学习、机械化表达与审稿修订](D04/03_STYLE_AND_MANUSCRIPT_QUALITY.md)。原第 7 节已迁移，规范继续有效。

## 8. 自主学习和进化

完整正文见 [自主学习与能力进化](D04/04_SELF_LEARNING_AND_EVOLUTION.md)。原第 8 节已迁移，规范继续有效。

## 9. Antigravity 及开源参考

完整正文见 [原生映射、参考与 V0.1 验收](D04/05_PLATFORM_REFERENCES_AND_ACCEPTANCE.md)。原第 9 节已迁移，规范继续有效。

## 10. V0.1 范围与验收

完整正文见 [原生映射、参考与 V0.1 验收](D04/05_PLATFORM_REFERENCES_AND_ACCEPTANCE.md)。原第 10 节已迁移，规范继续有效。

