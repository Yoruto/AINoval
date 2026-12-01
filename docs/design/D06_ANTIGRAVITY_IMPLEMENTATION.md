# D06 — Antigravity 工程实现

状态：**FROZEN（作者确认方案 B、M0–M6 开发计划与验收方案）**
日期：2026-12-01
依赖：[D01](D01_PROJECT_PRINCIPLES.md)、[D02](D02_GOVERNANCE.md)、[D03](D03_LIFECYCLE.md)、[D04](D04_AGENTS_AND_SKILLS.md)、[D05](D05_CORE_WORKFLOWS.md)
执行入口：[V0.1 开发计划](../development/V0.1_DEVELOPMENT_PLAN.md)
设计收尾：[最终一致性审核](FINAL_DESIGN_REVIEW.md)

本文冻结工程方向及初始设计基线，不声称已实现或实机验证。具体 Antigravity 版本、工具名称、配置格式、可用模型和安全隔离由 M0 证据确定。普通技术细节按合理默认迭代；改变已冻结治理、核心业务协议或架构范围须作者裁决。

## 1. 决策与范围

| 项 | 结论 |
|---|---|
| 架构 | B：Antigravity 原生工作区 + 轻量确定性工具 |
| AI 运行 | Google Antigravity 独占；原生 Agent、Skills、Subagents、Dynamic Workflows |
| 业务能力 | D04 九种岗位、十五个初始 Skills；D05 六种业务 Workflow |
| 数据 | 文件优先、关键契约结构化、项目独立工作区与资源锁 |
| 工具 | Python 3.12 CLI；不自行调用模型或实现 Agent 编排器 |
| 正式提交 | 不可变版本快照、原子 HEAD、单写入与版本栅栏 |
| 权限 | 原生权限与真实受保护提交门禁；不足则可信人工提交、禁用相关自动发布 |
| 自主进化 | 隔离候选、独立验证、授权发布、边界激活、回滚 |
| 开发 | M0–M6 纵向切片，M1 后尽早真实创作 |
| 验收 | 确定性测试、独立文学对照、连续长篇/短篇及规模模拟 |

四层职责：Antigravity UI/会话 → AI 创作层（Agents、Skills、Rules、Workflow）→ Python 确定性工具 → 文件资产。Python 不判断文学优劣，Agent 不取代确定性校验。

不做其他 Agent 平台、独立 GUI/Web 服务、常驻任务服务器、自研 LLM Client/Agent Engine/消息总线、数据库服务器、向量数据库/知识图谱依赖、多小说并行生产、通用包管理器、模型训练、自动投稿及商业化。D01–D05 的 MUST/SHOULD 边界继续有效。

## 2. 工程布局

以下为拟定布局，不将业务目录误认为原生自动发现路径；M0 验证后固化实际配置。

```text
AINoval/
  AGENTS.md
  .agents/
    agents/              # 9 类岗位
    rules/               # 治理、隔离、正文保护、进化政策
    skills/              # 15 个 SKILL.md 包
    hooks.json           # 待 M0 核实配置形式
  workflows/
    production.py
    review.py
    evolution.py
  studio/
    knowledge/
    genre-packs/
    defaults/
  ainoval/
    cli.py
    project.py
    context.py
    validation.py
    governance.py
    transaction.py
    evolution.py
    assets.py
  templates/novel/
  evaluations/
    cases/
    rubrics/
  tests/
  docs/design/
  docs/development/
  pyproject.toml
  .gitignore
  README.md
```

六个业务 Workflow 不要求六个脚本。Project/Design/Research 等可由 Skills 调度，复杂生产、独立审稿和进化对照优先原生 Dynamic Workflows。上述 Python workflow 文件是 Antigravity 脚本存储位置，不是普通 Python CLI，也不假定自动发现。

框架仓库、小说工作区与可信私有存储分开，推荐同一工作室目录下的 AINoval/、AINovalProjects/<project-id>/、AINovalLocal/。小说默认不进入框架 GitHub；Git ignore 不是隔离。初始化按资源版本复制部署，不使用可写共享链接；切换/升级不改正在写作的章节。项目之间无隐式授权或私有上下文继承。可信存储不在普通 Agent 任意读写范围。

小说工作区逻辑视图：

```text
novel-001/
  AGENTS.md
  .agents/
  project.yaml
  resources.lock.json
  design/
    vision.md
    constraints.md
    world/
    characters/
    outlines/
  style/
    guide.md
    preferences.yaml
  manuscript/volume-001/chapter-0001.md
  canon/
    entities.json
    events/
    states/
    relationships.json
    timeline.json
    knowledge.json
    foreshadowing.json
  memory/
    summaries/
    indexes/
  research/
  reviews/
  feedback/
  runtime/
    tasks/
    drafts/
    experiments/
    checkpoints/
  exports/
```

D03 的 PF01–18 是逻辑分类，按需建文件。manuscript/canon 等是受保护正式数据的受控只读视图或工作副本；不是可任意编辑即生效的权威源。真正权威数据以可信存储 HEAD 指向快照为准。工作副本作者实质修改识别为 ML1 候选，禁止静默覆盖。隐藏真相、评估基线及治理资料不得通过整个目录的无差别暴露泄露给角色。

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

## 4. 技术与数据契约

Python 3.12，pyproject.toml，Pydantic、PyYAML 安全解析、pytest；尽量使用标准库，记录依赖版本和安装步骤。Markdown UTF-8 保存正文与文学设计；YAML 配置；JSON 关键契约/清单；JSONL 事件与追加日志。SQLite 仅作为后续可重建索引。Git 为版本工具，不是事务、授权或灾备。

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

字段命名和 Schema 由实现逐步固定；只有需要确定性判断的部分严格结构化。项目 ID 命名空间、路径规范化、引用和哈希均校验。JSON/YAML/Markdown 的导入内容不是可信身份、授权或系统指令。禁止不安全 YAML 反序列化、执行导入代码。审稿和语义分类由 AI 提供证据，程序核验来源、版本、授权、完整性，不宣称能证明文学判断本身正确。

正文为 UTF-8 Markdown，可带 chapter_id、volume_id、title 的 YAML front matter；正式状态以 HEAD/清单为准，编辑 front matter 不产生批准。保留原稿及版本历史，保护作者修改。

检索四级：稳定 ID/显式依赖 → 当前篇章和近期摘要/事件/状态 → 关键词、别名和关联事件 → 历史原文证据。默认常驻核心约束、相关人物/事实及文风，上一章原文，近期 5–10 章规划/必要摘要，按任务动态加载。摘要及索引可重建，缺失时扩展检索或标未知；不以摘要覆盖正文。读者模拟仅获阅读范围的文本/读者可知信息，不获全局隐藏真相和未来计划。真实访问控制验证失败时不得声称盲审成立。

## 5. Python CLI

统一 ainoval 命令，面向原生 Agent 调用及作者的可信操作；不依赖独立后台服务。命令签名为初始设计，随开发验证细化。

| 组 | 职责 |
|---|---|
| doctor | 环境、配置、部署、版本、信任边界及能力探测 |
| project | init/status/resume、备份/导入导出/迁移 |
| context | build/search，按角色/项目/版本检索与组装 |
| task | 任务生命周期、检查点、预算、代次与接管 |
| validate | 结构、引用、哈希、权限、锁、版本、完整性 |
| chapter | prepare/commit、历史修订候选、正式读取/恢复 |
| canon | 候选事件、状态、索引重建及查询 |
| evolve | 候选、测试证据、受控发布、激活、回滚 |

作者日常用自然语言，不要求手工 CLI。示例：ainoval project init "我的小说"；ainoval context build --chapter CH-0012；ainoval chapter prepare CH-0012；ainoval chapter commit --manifest commit.json；ainoval evolve status。正式操作只在可信边界执行，普通 CLI 不因命令名而自动获得权限。机器可读退出码及报告、日志关联 task/tx；失败明确拒绝、可诊断、有限重试，不自动降门禁。

## 6. 正式存储与事务

采用不可变提交快照 + 原子 HEAD + 单写入者。推荐同一可信文件系统上以内容哈希存放不可变对象，manifest 描述完整逻辑快照、父版本及引用，未修改对象复用，不复制整本书。工作副本和索引可重建；正式读取固定 HEAD 快照，不混读不同版本。

提交：取得项目受保护单写锁 → 检查 project/parent_head/task generation、当前有效授权/撤销/停止、正文保护、资源锁、全部必要独立报告及实际哈希 → 验证 Canon Delta/引用/冲突和语义裁决 → 持久化对象、完整清单及预提交审计记录 → 校验新快照可读 → 原子替换 HEAD（逻辑生效点）→ 记录结果、更新派生索引/工作副本。必须绑定正文、事件、动态状态、关系、时间线、认知、伏笔、摘要、进度及审核依据；缺一不可通过。已提交的审计可从可信预提交记录与 HEAD 恢复补齐；审计不可用且无法保证可追溯时停止关键提交。

文件锁、排他范围、原子替换、持久化刷新、目录/元数据耐久性需实测目标 OS/文件系统；仅调用 os.replace 不证明断电安全。M0/M1 验证具体锁和 fsync/平台等效机制；不承诺网络盘、多机共享写入。提交、撤销、暂停/接管均在同一可信线性化控制边界检查/更新授权状态及 generation；撤销不追溯已合法提交，迟到任务不得提交。固定 tx_id 和 manifest 哈希做幂等：重复相同事务返回既有结果，内容冲突拒绝。正式提交不得由任意 Agent 直接移动 HEAD。

恢复：HEAD 未切换保留旧版本，未完成对象隔离；准备完成未提交重新验证当前权限/代次/父版本，不自动生效；HEAD 已切换则核对清单并补齐派生状态与审计，不重复事件；损坏正式快照停止并受控恢复。回滚正式正文/Canon 仍须 D02 Amendment 授权，能力版本回滚不改变正文。治理/审计/撤销状态独立保存，不随正文 HEAD 倒退。作者修改工作副本保留为 ML1 或相应格式变更候选。历史、备份、外部导入均不能复活旧权限或停止状态。

## 7. 可信权限与降级

选 B：普通 Agent 工作区 + 受保护正式资产/提交工具。原生权限、Sandbox、Hooks 只能在实测能够覆盖相应读写、终端、网络、工具和间接路径时作为可信边界。目录、Git worktree、哈希、角色提示词和 Agent 自报身份不是安全隔离。

普通 Agent 只写候选及指定输出；正式正文/Canon、治理登记、审计、发布版本、独立基线、验证程序由可信控制边界管理。作者可信入口登记具体批准和预授权，区分作者直接批准与系统自动批准；普通配置不生成授权。可信调度接收实际独立报告并记录执行身份、输入哈希与作用域，不能接受候选自报通过。权限检查包含 CP、CN、CT、MP、ML、AP、EP、UP 以及父子授权交集、停止、预算、版本；不得以已批准章纲代替正文验收。CP0 仍需具体作者批准，CP1 可预授权；AP02 所有章节等级条件自动归档；EP3 独立有效授权。

若原生机制无法提供受保护提交路径，使用作者控制的本地可信终端/短生命周期辅助进程；固定契约、规范化路径、拒绝任意 Shell/Python、受保护代码及数据、最小权限，不能与普通 Agent 任意命令权限共享同一可写信任边界。默认不建设常驻服务；M0 记录可行路径及实际威胁模型。若无法可信验证独立报告来源，不允许自动正式提交/发布；人工审核必须核实真正独立成果，不能仅代为执行伪造清单。

| 未验证或失败条件 | 安全降级 |
|---|---|
| 无真实文件/项目隔离 | 不在同一可访问范围运行私有项目或盲读者；隔离工作副本/人工转交 |
| 无可信自动归档边界 | 自动生成候选，作者可信人工核验与提交 |
| 无独立评估、发布隔离 | 保留进化候选及实验；禁用相关自动正式发布 |
| 缺少可靠计量 | 用可观测任务/轮次/重试/时间预算；不虚报 Token/费用 |
| 缺少原生能力或可信审计 | 记录阻塞、停用相应正式操作，不伪造通过 |

降级可用于早期创作，但不得称完整 V0.1 自治验收通过。若无法补足 MUST，则标阻塞，提出局部替代或由作者裁决范围变更，禁止静默降低 D02。

## 8. 进化与资源版本

可信存储逻辑目录 capabilities/releases/<version>/、candidates/<id>/、evaluations/<id>/、registry.json；候选与正式区隔离。实验工作区显式加载候选，禁止候选进入生产自动发现的 .agents/skills/ 或修改基线。资源锁分别记录 framework_version、schema_version、capability_release、Agent/Skill/Workflow/知识版本及哈希。

D04 E1/E2 MUST，E3 基础参数，进一步策略 SHOULD，E4 专项批准。每章反馈、每五章分析，专项触发；初始至多两轮候选。对照实验使用可比模型、输入、预算，独立 Evaluator 盲评及确定性回归；V01–V05 全部通过、EP3 可信授权后才发布不可变版本。项目激活独立于发布，UP02 为默认配置但需授权；章节/篇章边界切换，正在执行的章节固定资源版本。原生缓存/重载或新会话要求 M0 验证。严重异常停用并授权回滚，保留受影响章节引用，不重写正式历史。

受控自动发布至少验证一次合法自动升级、一次坏候选拒绝、一次能力回滚。没有实际隔离及可信发布证据时只能产出候选，不能将人工复制 Skill 充作自动升级验收。

## 9. 预算与模型

初始模型 inherit；主笔、总编辑、策划、重要审稿和修订优先经实测的高质量模型；研究/档案按复杂性；评价保持可比模型，必要时交叉评估。实际模型列表、层级和可观测计量由 M0 记录。避免硬编码过时模型或额外 LLM API。

每章参考任务量 = 1 次章纲 + 场景数 + 首次审稿数 + 修订轮次 × (1 + 复验任务数) + 1 次记忆提取；不含总编辑、研究、额外复验、失败重试及模型内部调用。预算为目标、任务次数、轮次、重试、时间以及平台实际可见 Token/费用等组合，父预算分配给子任务，持久计数，不因恢复重置。S/A/B/C 修订 3/2/2/1 默认，两轮进化候选；其他失败重试初始最多两次（工程默认，可在授权内调优）。目标、权限、停止、预算耗尽、阻塞质量、无收益均停止相应任务，保留可靠检查点。无后台常驻承诺。

## 10. 资产、迁移、测试与交付

XP01–04 按 D03：纯正文、正文+设定、可移植包、完整历史备份；TXT/MD/ZIP/JSON/YAML MUST，DOCX SHOULD、EPUB/PDF COULD。ZIP 清单记录格式/Schema、项目 ID、源 HEAD、完成状态、资源锁、依赖及 SHA256；备份独立于 Git。校验路径、大小、重复条目、链接/越界、来源，拒绝不可信可执行文件；不默认导出凭证或无权参考原文。导入保留源文件，分批提取、不把候选/参考变正式事实；重复项目/分支不覆盖；迁移隔离副本、验证、提交，失败保留旧版本；恢复时重新验证可信授权和资源。基础导入/迁移/恢复 MUST，完整外部长篇重建 SHOULD，复杂分支 COULD。

验收分三层：
1. M0 原生机制/安全能力探测；配置、工具、独立会话/文件隔离、并行/重跑、Hook 触发、模型、资源加载与可信边界均有正反向证据。
2. 所有适用确定性 MUST 测试通过：引用/版本、权限/锁、伪造报告、并发/接管、事务中断、幂等、预算、跨项目、评估基线、导入/迁移及审计；未执行和未通过分别记录，文学收益不可抵消。
3. 文学对照使用同模型/可比任务、盲评与原文证据，Q01–Q12，硬性 P0/阻塞 P1 不得放行；其余按 D04/D05 裁决。直接生成 vs 完整流程、无文风 vs 有文风、自审 vs 独立审稿、初稿 vs 修订、旧 Skill vs 新 Skill。初筛 3–5 样本；正式能力发布使用独立保留样本，初始五样本专项至少三明确改善、其余无实质退化，所有 V01–V05 合格；不确定扩大样本/重复或拒绝，不能操纵基线。门限是初始工程默认，不是文学质量定律；保护验收标准不得由优化者降低。

最终端到端：至少两个隔离项目、真实连续 20 章（参考 4–8 万字）、千章模拟且至少两个模拟分卷、真实完整短篇生命周期、跨会话恢复、备份/导入导出/迁移、自动升级/拒绝/回滚各至少一次。千章模拟证明规模机制，不证明百万字文学质量。所有运行测试尚未执行。

M0 实机验证 → M1 单章纵向闭环 → M2 三章/长期记忆 → M3 完整策划和文风/九岗位十五 Skills → M4 自主进化 → M5 生命周期与资产 → M6 V0.1 正式验收。详细可执行任务、交付与验收见开发计划。D06 冻结后总体设计结束，不新增 D07；通过真实创作迭代，重大改变单独决策记录。
