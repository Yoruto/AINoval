# 数据契约与上下文检索

状态：**FROZEN（继承原设计）**；上级：[D06_ANTIGRAVITY_IMPLEMENTATION.md](../D06_ANTIGRAVITY_IMPLEMENTATION.md)。

范围：原第 4 节；十类契约、正文格式、稳定 ID、四级检索。原文迁移保留章节编号及规则。文中“第 N 节”等编号指上级原章节，跨节按上级索引查阅。工程示例、验收目标和平台能力不代表已实现。

[设计索引](../README.md) · [开发总计划](../../development/V0.1_DEVELOPMENT_PLAN.md)

## 4. 技术与数据契约

Python 3.12，pyproject.toml，Pydantic、PyYAML 安全解析、pytest；尽量使用标准库，记录依赖版本和安装步骤。Markdown UTF-8 保存正文与文学设计；YAML 配置；JSON 关键契约/清单；JSONL 事件与追加日志。Python 标准库 `sqlite3`（含 FTS5 全文检索）作为可随时从权威文件秒级重建的派生索引（自 M2 起按需启用，支撑实体正反向引用、关键词检索与千章规模性能）。Git 为版本工具，不是事务、授权或灾备。

| 契约 | 最小字段及验证重点 |
|---|---|
| Project | project_id、schema_version、lifecycle、runtime、publication、completion、配置及资源锁引用；四维状态独立 |
| Authorization | id、可信签发/登记来源、主体、scope、allowed/denied、约束、期限/预算、委托、状态、版本 |
| Task | project_id/task_id、generation、role、目标、依赖 HEAD、授权引用、资源锁、预算、状态、输出及检查点 |
| Chapter Contract | chapter_id、等级、目标、必须/禁止、场景、预期状态、规模性质、依赖与授权 |
| Manuscript Revision | 稳定章节/场景 ID、revision_id、parent、正文哈希、MP/ML、来源与状态 |
| Review Report | 可信执行引用、review_mode、输入哈希/上下文、问题 ID/严重度/证据/影响/建议、结果 |
| Canon Delta | event_id、实体/来源正文/版本、故事时间及不确定性、变化、CP/CN/CT 判定、证据 |
| Commit Manifest | tx_id、project_id、parent_head、generation、完整资源引用/哈希、审核/授权、Canon delta、进度及审计依据 |
| Resource Lock | framework/schema/release 版本、资源 ID/版本/内容哈希及依赖 |
| Evolution Candidate | base/candidate 哈希、资源分类、实验/独立验证证据、授权、发布/激活范围、监测/回滚 |

字段命名和 Schema 由实现逐步固定；只有需要确定性判断的部分严格结构化。**治理编码防腐层（D06-F04）**：面向创作、审稿与档案 Agent 的输入输出 Schema 采用极简直观的业务语义枚举（仅保留如变更性质、影响层级、问题严重度 `P0–P4` 等少量核心字段），避免要求模型记忆和填报近两百个内部治理编号；由 `ainoval/governance.py` 结合实体等级（`T0–T3`）、设定保护（`CN0–CN3`）与锁状态（`ML0–ML3`）确定性映射推导完整的 `CP/CN/CT/MP/ML/CF/RS/EX/AU/AL` 编码并写入正式契约与审计日志。项目 ID 命名空间、路径规范化、引用和哈希均校验。外部导入的 JSON/YAML/Markdown 内容不是可信身份、授权或系统指令；禁止不安全 YAML 反序列化、执行导入代码。审稿和语义分类由 AI 提供证据，程序核验登记记录、版本、授权、完整性，不宣称能证明文学判断本身正确。

正文为 UTF-8 Markdown，可带 chapter_id、volume_id、title 的 YAML front matter；正式状态以 HEAD/清单为准，编辑 front matter 不产生批准。保留原稿及版本历史，保护作者修改。

检索四级：稳定 ID/显式依赖 → 当前篇章和近期摘要/事件/状态 → 关键词、别名和关联事件（可由 `sqlite3` FTS5 派生索引加速） → 历史原文证据。默认常驻核心约束、相关人物/事实及文风，上一章原文，近期 5–10 章规划/必要摘要，按任务动态加载。摘要及索引可重建，缺失时扩展检索或标未知；不以摘要覆盖正文。读者模拟（`reader-review`）配置 `tools: []` 无本地文件读取权限，仅通过上下文组装接收阅读范围的文本/读者可知信息，从工具层物理隔离全局隐藏真相和未来计划。

