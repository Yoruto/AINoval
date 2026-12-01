# Antigravity 原生集成

状态：**FROZEN（继承原设计）**；上级：[D06_ANTIGRAVITY_IMPLEMENTATION.md](../D06_ANTIGRAVITY_IMPLEMENTATION.md)。

范围：原第 3 节；Agents、Rules、Skills、Workflow、Hooks、权限。原文迁移保留章节编号及规则。文中“第 N 节”等编号指上级原章节，跨节按上级索引查阅。工程示例、验收目标和平台能力不代表已实现。

[设计索引](../README.md) · [开发总计划](../../development/V0.1_DEVELOPMENT_PLAN.md)

## 3. 原生集成

参考官方入口：[Antigravity documentation](https://antigravity.google/docs)、[Subagents](https://antigravity.google/docs/subagents)、[Skills](https://antigravity.google/docs/skills)、[Rules](https://antigravity.google/docs/rules)、[Dynamic Workflows](https://antigravity.google/docs/dynamic-workflows)、[Hooks](https://antigravity.google/docs/hooks)、[Permissions](https://antigravity.google/docs/permissions)。这些是调研入口，具体接口以安装版本及 M0 记录为准；不得把公开文档或示例当作实机证据。旧静态 Workflow 不作为唯一依赖。

| 原生能力 | 用法及验证边界 |
|---|---|
| AGENTS.md / Rules | 总编辑入口、受保护治理指引、项目识别；验证发现优先级、根目录及作用域 |
| Custom Agents / Subagents | D04 九类岗位，独立任务会话，实际工具限制与模型继承待验证 |
| Skills | D04 十五个包，SKILL.md + references/examples，渐进加载及可用命令入口 |
| Dynamic Workflows | 高频依赖与并行，验证 agent/parallel/结构化输出、错误取消与重跑 |
| Hooks | 候选 SessionStart、PreToolUse、PostToolUse、Stop：识别、拦截、审计、检查点；以实测名称为准 |
| Permissions / Sandbox | 限制读写、终端、网络及工具调用；实际平台/OS能力必须实测 |
| Artifacts | 章纲、审核报告、实验和交付展示；正式权威仍在持久化资产 |
| /learn | 辅助研究会话经验提炼；不得直接绕过 EP 验证和发布门禁 |

AGENTS.md 保持短小，指向现有 Skills 和正式业务约束；文学方法不塞入全局 Rules。候选岗位定义示例可使用 name、description、mainAgent、subagent、model、tools、commandExecutionPolicy 等字段，但字段、值、工具名须 M0 核对；默认 model inherit。Critic 限制为任务上下文读取、不得改正文；独立报告由可信调度/接收方记录。所有原生配置按安装版本提供最小运行样例。

动态审稿输入是同一正文哈希的分视角上下文，调用独立 critic 实例并收集结构化报告。S/A 五视角，B/C 可合并 Canon/剧情且保留人物、文学、读者独立视角。每份完成结果单独持久化，失败时仅重跑缺失/失效项；未验证的调度结果不得成为正式报告。若动态脚本不可用，优先原生 Subagent 顺序调度保持独立性，不自研通用引擎；未满足的并行或结构化能力如实记录。Hooks 是辅助防线，不是提交授权来源；无 Hook 仍须通过正式门禁。禁止全局 Turbo 作为解决权限问题的默认方法。

