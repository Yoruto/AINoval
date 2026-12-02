# M0 — Antigravity 实机验证

状态：**CORE PROBES PASS / 静态配置待新会话复验（详见 [M0_VALIDATION_REPORT.md](../M0_VALIDATION_REPORT.md)）**；上级：[V0.1_DEVELOPMENT_PLAN.md](../V0.1_DEVELOPMENT_PLAN.md)。

范围：原第 2 节；环境、原生能力、隔离与报告。原文迁移保留章节编号及规则。文中“第 N 节”等编号指上级原章节，跨节按上级索引查阅。工程示例、验收目标和平台能力不代表已实现。

[设计索引](../../design/README.md) · [开发总计划](../V0.1_DEVELOPMENT_PLAN.md)

## 2. M0 — Antigravity 实机验证

依赖：作者可访问实际 Antigravity 客户端，记录安装版本、OS、Python、文件系统、模型选项及权限配置。没有可用客户端时只做静态准备，不标 M0 完成。

| ID | 任务 | 可验收成果 |
|---|---|---|
| M0-01 | 环境记录与最小项目 | 版本/OS/Python 与 `python3` 可执行性/文件系统/能力矩阵，受信任工作区最小目录与 `.gitignore` |
| M0-02 | Custom Agent/Subagent | 两个真实独立子实例及结构化输出；验证 `tools` 裁剪（含盲审读者 `tools: []` 无法读取工作区隐藏设定） |
| M0-03 | Rules/Skills | 实际发现路径、24KB/frontmatter 约束、优先级、渐进加载及 `.agents/skills.json` 外部/受控路径解析 |
| M0-04 | Dynamic Workflow | 验证 `run_workflow` 顺序/并行、单分支异常捕获与结果落盘重跑、禁导本地模块与 `call_tool` 调用 |
| M0-05 | Hooks 防呆护栏 | 验证 Windows `cmd /c` 下 `.agents/hooks.json`（`SessionStart`/`PreToolUse`/`PostToolUse`/`Stop`）触发与拦截直接写正式快照区 |
| M0-06 | 受信任工作区门禁方案 | 落地 D06-F01 防误操作边界：正式存储路径、CLI 确定性门禁、作者授权登记、独立子会话报告核验与发布护栏测试 |
| M0-07 | 资源/模型/平台限制 | 动态 `Model` 分层（`inherit`/`flash`）、资源重载或新会话生效时机、可观测计量、暂停及迟到结果行为 |
| M0-08 | 报告与决策 | 更新 `docs/development/M0_PLATFORM_VALIDATION_REPORT.md`（或里程碑记录），逐项 PASS/FAIL/NOT AVAILABLE，附实测证据 |

退出条件：确认可运行的原生 Agent + Skill + Workflow + Hook 路径，真实两独立实例与 `tools: []` 盲审隔离证据；确认受信任工作区下的防呆 Hook 与 CLI 门禁实现路径，随后立即进入 M1a 首章文学闭环。

