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

