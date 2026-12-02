# 框架与小说项目目录

状态：**FROZEN（继承原设计）**；上级：[D06_ANTIGRAVITY_IMPLEMENTATION.md](../D06_ANTIGRAVITY_IMPLEMENTATION.md)。

范围：原第 2 节；框架、私有工作区、可信存储及部署。原文迁移保留章节编号及规则。文中“第 N 节”等编号指上级原章节，跨节按上级索引查阅。工程示例、验收目标和平台能力不代表已实现。

[设计索引](../README.md) · [开发总计划](../../development/V0.1_DEVELOPMENT_PLAN.md)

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

框架仓库、小说项目与正式快照可在受信任工作区内统一管理（推荐默认置于工作区 `novels/<project-id>/` 与受控 `.ainoval/` / `capabilities/` 下，同时兼容可选外部目录 `AINovalProjects/<project-id>/`）。私有小说、候选实验与本地正式存储通过 `.gitignore` 严格排除，默认不进入框架 GitHub。按 D06-F01 裁决，整个工作区采用受信任防误操作模型：项目之间通过显式 `project_id` 命名空间、上下文组装器和 CLI 参数隔离，无隐式授权或私有上下文继承；正式存储通过 CLI 单写门禁与 Hooks 防呆规则保护，防止 Agent 误用通用编辑工具直接覆写权威快照。项目可通过 `resources.lock.json` 与 `.agents/skills.json`（或受控版本快照目录）锁定能力版本，升级不改正在写作的章节。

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

D03 的 PF01–18 是逻辑分类，按需建文件。manuscript/canon 等是受保护正式数据的受控视图或工作副本；不是绕过 CLI 编辑即生效的权威源。真正权威数据以正式存储 HEAD 指向的不可变快照为准。工作副本作者实质修改识别为 ML1 候选，禁止静默覆盖。隐藏真相、评估基线及治理资料通过上下文组装过滤与岗位 `tools` 裁剪（如盲审读者 `tools: []`）按需供给，避免无差别全目录注入泄露给角色。

