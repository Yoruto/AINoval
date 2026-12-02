# D06 — Antigravity 工程实现

状态：**FROZEN（作者确认方案 B、2026-12-02 D06-F01～F04 裁决、M0–M6 开发计划与验收方案）**
日期：2026-12-01（2026-12-02 增补 D06-F01～F04）
依赖：[D01](D01_PROJECT_PRINCIPLES.md)、[D02](D02_GOVERNANCE.md)、[D03](D03_LIFECYCLE.md)、[D04](D04_AGENTS_AND_SKILLS.md)、[D05](D05_CORE_WORKFLOWS.md)
执行入口：[V0.1 开发计划](../development/V0.1_DEVELOPMENT_PLAN.md)
设计收尾：[最终一致性审核](FINAL_DESIGN_REVIEW.md)

本文冻结工程方向及初始设计基线，不声称已实现或实机验证。具体 Antigravity 版本、工具名称、配置格式、可用模型和安全隔离由 M0 证据确定。普通技术细节按合理默认迭代；改变已冻结治理、核心业务协议或架构范围须作者裁决。

本文件保留模块总纲与专题导航；详细正文按原章节迁移到下方专题。原有决策编号、状态、治理与验收范围保持不变。阅读完整规范须同时查阅所列专题。

## 专题索引

| 专题 | 原章节 | 内容 |
|---|---|---|
| [框架与小说项目目录](D06/01_REPOSITORY_AND_PROJECT_LAYOUT.md) | 2 | 框架、私有工作区、可信存储及部署 |
| [Antigravity 原生集成](D06/02_ANTIGRAVITY_NATIVE_INTEGRATION.md) | 3 | Agents、Rules、Skills、Workflow、Hooks、权限 |
| [数据契约与上下文检索](D06/03_DATA_CONTRACTS_AND_CONTEXT.md) | 4 | 十类契约、正文格式、稳定 ID、四级检索 |
| [Python 业务工具](D06/04_PYTHON_CLI.md) | 5 | CLI 命令、确定性职责与可信调用 |
| [正式存储、事务与恢复](D06/05_STORAGE_TRANSACTIONS_AND_RECOVERY.md) | 6 | 快照、HEAD、单写、代次、审计与幂等 |
| [可信权限与安全降级](D06/06_TRUST_BOUNDARY_AND_PERMISSIONS.md) | 7 | 真实隔离、可信报告、授权、人工降级 |
| [能力版本、进化与模型预算](D06/07_CAPABILITY_VERSIONING_AND_BUDGET.md) | 8、9 | 候选、资源锁、激活、回滚及计量 |
| [资产迁移、测试与交付](D06/08_ASSETS_AND_ACCEPTANCE.md) | 10 | XP 包、迁移、文学门限、端到端验收 |

## 1. 决策与范围

| 项 | 结论 |
|---|---|
| 架构 | B：Antigravity 原生工作区 + 轻量确定性工具 |
| AI 运行 | Google Antigravity 独占；原生 Agent、Skills、Subagents、Dynamic Workflows |
| 业务能力 | D04 九种岗位、十五个初始 Skills；D05 六种业务 Workflow |
| 数据 | 文件优先、治理代号防腐层（Agent 极简语义 Schema → CLI 自动推导）、项目命名空间隔离与资源锁 |
| 工具 | Python 3.12 CLI；不自行调用模型或实现 Agent 编排器 |
| 正式提交 | 不可变版本快照、原子 HEAD、单写入与版本栅栏 |
| 权限 | D06-F01 受信任工作区防误操作模型：岗位 `tools` 裁剪（盲审 `tools: []`）+ Hooks 防呆护栏 + Python CLI 确定性门禁 |
| 自主进化 | 候选/发布目录隔离、独立验证、授权发布、边界激活、回滚 |
| 开发 | M0–M6 纵向切片，M1 拆分为 M1a（首章文学闭环）+ M1b（事务底座加固），尽早真实创作 |
| 验收 | 确定性测试、独立文学对照、连续长篇/短篇及规模模拟 |

四层职责：Antigravity UI/会话 → AI 创作层（Agents、Skills、Rules、Workflow）→ Python 确定性工具 → 文件资产。Python 不判断文学优劣，Agent 不取代确定性校验。

不做其他 Agent 平台、独立 GUI/Web 服务、常驻任务服务器、自研 LLM Client/Agent Engine/消息总线、数据库服务器、向量数据库/知识图谱依赖、多小说并行生产、通用包管理器、模型训练、自动投稿及商业化。D01–D05 的 MUST/SHOULD 边界继续有效。

## 2. 工程布局

完整正文见 [框架与小说项目目录](D06/01_REPOSITORY_AND_PROJECT_LAYOUT.md)。原第 2 节已迁移，规范继续有效。

## 3. 原生集成

完整正文见 [Antigravity 原生集成](D06/02_ANTIGRAVITY_NATIVE_INTEGRATION.md)。原第 3 节已迁移，规范继续有效。

## 4. 技术与数据契约

完整正文见 [数据契约与上下文检索](D06/03_DATA_CONTRACTS_AND_CONTEXT.md)。原第 4 节已迁移，规范继续有效。

## 5. Python CLI

完整正文见 [Python 业务工具](D06/04_PYTHON_CLI.md)。原第 5 节已迁移，规范继续有效。

## 6. 正式存储与事务

完整正文见 [正式存储、事务与恢复](D06/05_STORAGE_TRANSACTIONS_AND_RECOVERY.md)。原第 6 节已迁移，规范继续有效。

## 7. 可信权限与降级

完整正文见 [可信权限与安全降级](D06/06_TRUST_BOUNDARY_AND_PERMISSIONS.md)。原第 7 节已迁移，规范继续有效。

## 8. 进化与资源版本

完整正文见 [能力版本、进化与模型预算](D06/07_CAPABILITY_VERSIONING_AND_BUDGET.md)。原第 8 节已迁移，规范继续有效。

## 9. 预算与模型

完整正文见 [能力版本、进化与模型预算](D06/07_CAPABILITY_VERSIONING_AND_BUDGET.md)。原第 9 节已迁移，规范继续有效。

## 10. 资产、迁移、测试与交付

完整正文见 [资产迁移、测试与交付](D06/08_ASSETS_AND_ACCEPTANCE.md)。原第 10 节已迁移，规范继续有效。

