# Skills 清单与 Genre Packs

状态：**FROZEN（继承原设计）**；上级：[D04_AGENTS_AND_SKILLS.md](../D04_AGENTS_AND_SKILLS.md)。

范围：原第 5 节；四层能力、十五 Skills、按需加载。原文迁移保留章节编号及规则。文中“第 N 节”等编号指上级原章节，跨节按上级索引查阅。工程示例、验收目标和平台能力不代表已实现。

[设计索引](../README.md) · [开发总计划](../../development/V0.1_DEVELOPMENT_PLAN.md)

## 5. Skills

四层为逻辑分类：L1 工作室业务入口；L2 专业文学方法；L3 Genre Packs（能力组合与建议）；L4 项目专属文风、人物语言、偏好、知识（通常为档案，不必注册全局 Skill）。按任务渐进式加载，避免全量注入。

| Skill | 初始职责 |
|---|---|
| novel-project | 初始化、恢复、完结、归档、导入导出 |
| creative-ideation | 创意、卖点、候选方案 |
| worldbuilding | 世界规则及设定 |
| character-design | 人物动机、关系、成长 |
| story-planning | 主支线、分卷、篇章、滚动规划 |
| chapter-planning | 章节目标、场景细纲 |
| reference-research | 拆书、现实资料、原作 |
| style-learning | 文风研究、知识提炼 |
| scene-writing | 场景与章节正文 |
| dialogue-writing | 人物对白、潜台词、语言差异 |
| narrative-craft | 视角、节奏、情绪、动作、悬疑、伏笔等 |
| manuscript-review | 五种独立审核视角 |
| manuscript-revision | 定向修订、文风恢复、机械化表达优化 |
| canon-memory | 事实、状态、摘要、检索 |
| skill-evolution | 反馈、候选、对照、评价与迭代 |

建议每个包以 SKILL.md 为入口、references/ 与 examples/ 保存专项知识及正反例；描述明确触发场景、输入、方法、适用条件、例外、输出和评价。不要把所有文学建议写成绝对命令。目录和 front matter 以 D06 验证后的原生机制为准。可拆分、合并、扩展 Skill，不自动扩大工具或权限。

初始 web-novel 包优先，轻小说、短篇、同人提供基础配置。题材专项技法按需扩充；Genre Pack 不覆盖 Canon 或作者强制要求，不限制叙事形式。

