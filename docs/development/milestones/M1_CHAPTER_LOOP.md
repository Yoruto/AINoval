# M1 — 最小章节闭环

状态：**IN PROGRESS（M1a PASS，见 [M1A_VALIDATION_REPORT.md](../M1A_VALIDATION_REPORT.md)；M1b TODO）**；上级：[V0.1_DEVELOPMENT_PLAN.md](../V0.1_DEVELOPMENT_PLAN.md)。

范围：原第 3 节；Python、章纲、创作、审核、归档。原文迁移保留章节编号及规则。文中“第 N 节”等编号指上级原章节，跨节按上级索引查阅。工程示例、验收目标和平台能力不代表已实现。

[设计索引](../../design/README.md) · [开发总计划](../V0.1_DEVELOPMENT_PLAN.md)

## 3. M1 — 最小章节闭环

依赖：M0 已完成受信任工作区原生能力与防呆门禁验证。按 D06-F03 裁决，M1 保持总退出标准不变，内部拆分为 **M1a（首章文学与流程闭环先行）** 与 **M1b（治理防腐层与事务存储加固）** 两步推进，尽早验证真实中文小说质量。

### M1a — 首章文学与流程闭环先行
| ID | 任务 | 验收 |
|---|---|---|
| M1-01 | Python 工程/CLI 骨架/doctor | `pyproject.toml` 可安装、pytest 启动、受信任工作区目录与 `.gitignore` 就绪 |
| M1-02 | 项目 init/status | 独立 `project_id`、模板、初始资源锁、重复初始化不覆盖 |
| M1-04 | 轻量章节契约与上下文 | 稳定 ID、当前章目标、低分辨率弹性场景规划（`core_anchors` + 20%–30% `slack_zone`）、5 类章型轮换（`--archetype` / `--arc-position`）、跨章冷却表 `structure_ledger.yaml`、按角色组装快照（盲审仅含可读正文） |
| M1-05 | 首批岗位与文学 Skills | 总编辑、策划、主笔、审稿（含 `tools: []` 盲审读者）、修订、档案（7 份岗位定义）；6 个核心文学 Skills（含反 AI 腔正反例库、Voice DNA 锚点、带事实锁白描脱水通道、`reference-research` 与 `style-learning`） |
| M1-06 | 首章创作原型运行 | 必经细纲审核、按连贯场景创作、全章衔接与基础确定性检查 |
| M1-07 | 独立审稿与定向返修 | 多视角独立子实例（含盲读）、输入哈希绑定、P0/P1 阻塞、PATCH 定向修订与独立复验，产出可读首章候选稿；并补充深层句法节奏建议信号与可选朱雀参考检测 CLI（`ainoval chapter zhuque`） |

### M1b — 治理防腐层与事务存储加固
| ID | 任务 | 验收 |
|---|---|---|
| M1-03 | 契约校验与治理防腐层 | 落地 D06-F04：Agent 极简语义 Schema 校验，`ainoval/governance.py` 自动推导完整 CP/CN/CT/MP/ML/EX/AL 编码及授权登记 |
| M1-08 | 不可变快照/事务/恢复 | Windows 兼容单写锁、内容寻址不可变对象/清单、NTFS `os.replace` 退避原子 HEAD、审计链、代次栅栏与幂等；故障注入不污染 |
| M1-09 | 第一章正式事务归档 | 将通过审核的首章候选经完整 AP02/人工门禁完成原子归档及最低 Canon 记录，形成完整端到端闭环 |

退出条件：M1a 与 M1b 全部完成——至少一章高质量真实中文正文闭环，治理防腐层映射、正文保护与事务故障恢复反向测试全部通过。M1a 完成时即可供作者审阅文风，但不提前标 M1 或 AP02 完成。

