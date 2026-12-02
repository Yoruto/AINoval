# Antigravity 原生集成

状态：**FROZEN（继承原设计）**；上级：[D06_ANTIGRAVITY_IMPLEMENTATION.md](../D06_ANTIGRAVITY_IMPLEMENTATION.md)。

范围：原第 3 节；Agents、Rules、Skills、Workflow、Hooks、权限。原文迁移保留章节编号及规则。文中“第 N 节”等编号指上级原章节，跨节按上级索引查阅。工程示例、验收目标和平台能力不代表已实现。

[设计索引](../README.md) · [开发总计划](../../development/V0.1_DEVELOPMENT_PLAN.md)

## 3. 原生集成

参考官方入口：[Antigravity documentation](https://antigravity.google/docs)、[Subagents](https://antigravity.google/docs/subagents)、[Skills](https://antigravity.google/docs/skills)、[Rules](https://antigravity.google/docs/rules)、[Dynamic Workflows](https://antigravity.google/docs/dynamic-workflows)、[Hooks](https://antigravity.google/docs/hooks)、[Permissions](https://antigravity.google/docs/permissions)。这些是调研入口，具体接口以安装版本及 M0 记录为准；不得把公开文档或示例当作实机证据。旧静态 Workflow 不作为唯一依赖。

| 原生能力 | 用法及验证边界 |
|---|---|
| AGENTS.md / Rules | 总编辑入口、受保护治理指引、项目识别；注意单文件 24 KB 上限、20k tokens 预算及根目录 `AGENTS.md` 无 frontmatter 约束 |
| Custom Agents / Subagents | D04 九类岗位，`.agents/agents/*.md` 配置 `subagent/mainAgent/tools`（模型在调用时动态传入）；盲审读者配置 `tools: []` |
| Skills | D04 十五个包，SKILL.md + references/examples，渐进加载及 `.agents/skills.json` 路径管理 |
| Dynamic Workflows | 无交互子阶段编排（`run_workflow`），核验 Windows `python3`、禁导本地模块、`parallel` 异常捕获与独立结果落盘 |
| Hooks | `.agents/hooks.json`（SessionStart、PreToolUse、PostToolUse、Stop，camelCase JSON，Windows 下 `cmd /c` 跨平台命令执行）：防呆拦截与审计 |
| Workspace Trust | 按 D06-F01 完全信任整个工作区顺畅运行；利用岗位 `tools` 划分、Hooks 防呆护栏与 CLI 门禁保障职责边界 |
| Artifacts | 章纲、审核报告、实验和交付展示；正式权威仍在持久化资产 |
| /learn | 辅助研究会话经验提炼；不得直接绕过 EP 验证和发布门禁 |

AGENTS.md 保持短小，指向现有 Skills 和正式业务约束；文学方法不塞入全局 Rules。岗位定义使用原生支持的 `name`、`description`、`mainAgent`、`subagent`、`tools` 字段；模型层级在 `invoke_subagent` 或 `run_workflow` 调用时传入（默认 `inherit`，轻量核对可实测 `flash`）。普通 Critic 配置只读工具集、不得改正文；盲审读者（`reader-review`）按 D06-F02 配置 `tools: []`（无文件读取工具），仅接收组装注入的目标阅读正文。所有原生配置按安装版本在 M0 提供最小运行样例。

动态审稿输入是同一正文哈希的分视角上下文，调用独立 critic 实例并收集结构化报告。S/A 五视角，B/C 可合并 Canon/剧情且保留人物、文学、读者独立视角。鉴于原生 `parallel()` 为任一失败即取消其余分支，且 `run_workflow` 内不可发起用户交互或直接 `import` 本地包（M0-04 实测当前客户端未开放 `call_tool`，但工作流内置 Python 3.13 进程可直接通过 `subprocess` 调用 Python 3.12 `ainoval` CLI 并读写文件），工作流拆分为无交互微工作流（如并行审稿、对照评估），单分支内部先捕获异常并持久化已完成结果，失败时仅重跑缺失/失效项。Hooks 作为防误操作护栏阻止通用写工具直接覆写正式快照目录（需新会话加载生效），无 Hook 时仍由 CLI 门禁把关。允许完全信任工作区以保证连续创作流畅度。

