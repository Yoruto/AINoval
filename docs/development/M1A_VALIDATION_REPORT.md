# M1a — 首章文学与流程闭环验证报告

状态：**M1a PASS / M1b TODO（暂不标 M1 或 AP02 完整验收）**  
日期：2026-12-02  
关联计划：[M1 — 最小章节闭环](milestones/M1_CHAPTER_LOOP.md) · [V0.1 开发计划](V0.1_DEVELOPMENT_PLAN.md)

---

## 1. M1a 任务完成总览

| ID | 任务 | 状态 | 验证证据 |
|---|---|---|---|
| M1-01 | Python 工程/CLI 骨架/doctor | **PASS** | [pyproject.toml](../../pyproject.toml)、[ainoval/cli.py](../../ainoval/cli.py) 与 [test_m1a_core.py](../../tests/unit/test_m1a_core.py) 4 项单测全绿；`ainoval doctor` 返回 `ok: true`；修复 Windows 中文子进程 `UTF-8` 输出编码问题 |
| M1-02 | 项目 init/status | **PASS** | `ainoval project init` 自动生成独立项目、`project.yaml`、`resources.lock.json`（含 Skills SHA256），重复初始化拒绝覆盖（退出码 2） |
| M1-04 | 轻量章节契约与上下文 | **PASS** | `ainoval chapter prepare` 与 `context build` 落地；单测验证 `reader-review` 仅获得纯正文，隐藏真相与大纲严格不可见 |
| M1-05 | 首批岗位与文学 Skills | **PASS** | 落地 7 份岗位定义（`.agents/agents/`）与 4 个核心文学 Skills（`chapter-planning`、`scene-writing` 含反 AI 腔正反例库、`manuscript-review`、`manuscript-revision`） |
| M1-06 | 首章创作原型运行 | **PASS** | 通过 [m1a_chapter_loop.py](../../workflows/m1a_chapter_loop.py) 跑通 `Story Architect` 2 场景细纲 → `Chief Editor` 细纲审核（`approved=true`）→ `Novelist` 顺序写作 → `ainoval chapter check` |
| M1-07 | 独立审稿与定向返修 | **PASS** | 3 个独立审稿实例（`plot-review`、`literary-review`、盲审 `reader-review`）对同一 `v1` 快照并行审稿，检出 14 条带原文证据问题；`Reviser` 执行最小 PATCH（80 行 unified diff）生成 `v2` 并通过独立复验（`remaining_p0_p1=0`） |

---

## 2. 首章真实闭环运行指标（私有正文仅留本地 `novels/m1a-trial-001/`，不入 Git）

- **本地试写项目**：`m1a-trial-001`（`CH-0001`《缺角钱，活死契》，A 级章节，2 个连贯大场景）
- **初稿（`CH-0001_v1.md`）**：`3,315` 中文字，`sha256=e166ee103fc5`，确定性检查 `passed=true`，表面 AI 套话信号 `{}`（0 命中）
- **独立并行审稿**：
  - `plot-review`（`flash`）：发现 5 条因果/空间机制问题
  - `literary-review`（`inherit`）：发现 4 条播音腔解释性台词与节奏问题
  - `reader-review`（`flash`，盲审纯正文输入）：发现 5 条空间连续性卡点，同时确认开篇与章末钩子力度强
- **定向修订（`CH-0001_v2.md`）**：`3,411` 中文字，`sha256=cef6decefa1a`，`CH-0001_v1_to_v2.diff` 共 80 行，保留原稿 `v1` 未覆写，AI 套话信号 `{}`
- **独立复验（`CH-0001_v2_reverify.json`）**：`passed=true`，`remaining_p0_p1=0`

---

## 3. 下一步（M1b）

- 新开会话后先执行 1 分钟 M0 静态配置补验（确认新会话下 `.agents/agents/reader-review.md` 的 `tools: []` 隔离与 `.agents/hooks.json` 宿主拦截生效）；
- 随后进入 **M1b（`M1-03` 治理防腐层 `ainoval/governance.py` + `M1-08` Windows 兼容不可变快照/单写锁/原子 HEAD/故障恢复 + `M1-09` 第一章正式事务归档）**。
