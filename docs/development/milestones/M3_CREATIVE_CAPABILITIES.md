# M3 — 完整策划与文学能力

状态：**PARTIAL GROUNDWORK IN PROGRESS（已提前沉淀部分 Skills/题材包/技法卡与定量基线，尚未完成 M3 验收）**；上级：[V0.1_DEVELOPMENT_PLAN.md](../V0.1_DEVELOPMENT_PLAN.md)。

范围：原第 5 节；九岗位、十五 Skills、文风与三模式。原文迁移保留章节编号及规则。文中“第 N 节”等编号指上级原章节，跨节按上级索引查阅。工程示例、验收目标和平台能力不代表已实现。

[设计索引](../../design/README.md) · [开发总计划](../V0.1_DEVELOPMENT_PLAN.md)

## 5. M3 — 完整策划与文学能力

| ID | 任务 | 验收 |
|---|---|---|
| M3-01 | 九类 Agent 定义补齐 | 每岗位实际可发现/调用，独立角色及权限明确 |
| M3-02 | 十五个初始 Skills | 按 D04 完整清单实现并实际加载，具备适用条件/例证/输出 |
| M3-03 | WF01/WF02 与 Genre Packs | 一句话立项、必要世界/人物、滚动规划；网文优先、轻小说/短篇/同人基础 |
| M3-04 | WF03 研究/文风 | 来源记录、抽象技法、项目指南、人物语言，参考/Canon 隔离 |
| M3-05 | WF05 基础复盘与机械化表达 | 每章反馈、近期复盘、词句至叙事层优化，避免机械禁词或检测规避 |
| M3-06 | 文学基准与对照 | 直接/完整、无/有文风、自审/独立、原/修订可比实验；盲评与证据 |
| M3-07 | 三种创作模式 | 辅助、协作、全自动同一核心，模式切换不提权，异常才升级 |

退出条件：可由一句话开始真实小说；D04 初始岗位/Skills 与 D05 业务流程可运行，文风与独立修订有真实对照记录，不要求一次实现所有专项题材技法。

### 当前前置沉淀（截至 `1c014c5`，均未标 M3 完整验收）

- **M3-01（7/9）**：已部署 `.agents/agents/` 下 7 份岗位定义（`chief-editor`、`story-architect`、`novelist`、`critic`、`reader-review`、`reviser`、`archivist`）；新会话自动发现与剩余岗位待补齐复验。
- **M3-02（6/15）**：已落地 `chapter-planning`、`scene-writing`、`manuscript-review`、`manuscript-revision`、`reference-research`、`style-learning` 共 6 个 Skills。
- **M3-03（部分）**：已在 `studio/genre-packs/` 落地 5 个题材包（`urban_fantasy_banter`、`cinematic_ensemble_drama`、`eldritch_mystery_slowburn`、`wasteland_pragmatic_progression`、`epic_ensemble_warfare`）；完整 WF01/WF02 编排待建。
- **M3-04（部分）**：已落地 `scripts/analyze_reference_styles.py`、6 张脱敏技法卡（[studio/knowledge/README.md](../../../studio/knowledge/README.md)）、纯聚合统计基线（[pilot_style_baselines.yaml](../../../evaluations/rubrics/pilot_style_baselines.yaml)）；参考与 Canon 严格隔离。
- **M3-05（部分）**：已在 `ainoval/validation.py` 落地深层句法节奏建议信号、在 `manuscript-revision` 落地带事实锁白描脱水通道，并在 `ainoval/zhuque.py` 提供可选腾讯 EdgeOne 朱雀参考检测（`advisory_only: true`）。
- **M3-06（准备中）**：已创建 `evaluations/cases/EVAL-STYLE-001.yaml`、`EVAL-STYLE-002.yaml` 及 `ab_blind_review_rubric`，待执行正式对照盲评归档。

