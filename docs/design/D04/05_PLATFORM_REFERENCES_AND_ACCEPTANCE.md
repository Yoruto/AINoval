# 原生映射、参考与 V0.1 验收

状态：**FROZEN（继承原设计）**；上级：[D04_AGENTS_AND_SKILLS.md](../D04_AGENTS_AND_SKILLS.md)。

范围：原第 9、10 节；参考、平台待验证及交付范围。原文迁移保留章节编号及规则。文中“第 N 节”等编号指上级原章节，跨节按上级索引查阅。工程示例、验收目标和平台能力不代表已实现。

[设计索引](../README.md) · [开发总计划](../../development/V0.1_DEVELOPMENT_PLAN.md)

## 9. Antigravity 及开源参考

候选原生映射：主 Agent/Custom Subagents（岗位与独立任务）、Agent Skills（入口与文学方法）、Rules（保护约束）、Dynamic Workflows（顺序及并行）、Hooks（校验触发）、工具权限（限制访问）、Artifacts（可检查成果）。旧静态 Workflow 不作为唯一核心依赖。具体路径、配置、版本、工具限制、加载/更新、并行与权限隔离由 D06 实机验证，不将公开文档支持等同于本环境已验证。

参考入口（仅研究设计，不代表已运行或直接引入代码）：[Antigravity docs](https://antigravity.google/docs)、[vibe-noveling](https://github.com/TulanCN/vibe-noveling)、[chinese-novelist-skill](https://github.com/PenglongHuang/chinese-novelist-skill)、[webnovel-handbook](https://github.com/miserylee/webnovel-handbook)、[AI Novel Writing Assistant](https://github.com/zenghui-li/ai-novel-writing-assistant)、[Skill Creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator)。借鉴中文创作方法、记忆恢复、定向修订及隔离对照评估。采用具体资源前核验可用性、许可证及版本。

## 10. V0.1 范围与验收

MUST：九类定义、十五个初始 Skills、三模式、动态调度、独立审稿、文风/人物语言、机械化优化、Canon/记忆、学习/独立实验/授权发布/回滚。SHOULD：多候选盲评、高级局部流程优化。后续：新岗位自动发布、架构级进化。不做通用 Agent 框架或模型训练。

开发先验证单章闭环，再连续三章和跨章状态、文风对照、一次合法自动升级/一次坏候选拒绝/一次能力回滚，最后连续真实二十章、短篇完整生命周期、千章模拟、项目隔离、恢复、导入导出和权限反向测试。D01–D03 已确认验收目标不被取消，分步实施不等于降低最终要求。所有测试尚未执行。

核心创作流程已在 [D05](../D05_CORE_WORKFLOWS.md) 冻结；[D06](../D06_ANTIGRAVITY_IMPLEMENTATION.md) 工程方向已冻结，原生能力及隔离须在 M0–M6 实机验证。普通实现决策按合理默认推进，重大治理或架构变更需作者裁决。
