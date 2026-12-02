# M0 — Antigravity 实机验证报告

状态：**CORE PROBES PASS / 静态配置待新会话复验（已具备启动 M1a 条件）**  
日期：2026-12-02  
关联计划：[M0 — Antigravity 实机验证](milestones/M0_PLATFORM_VALIDATION.md) · [V0.1 开发计划](V0.1_DEVELOPMENT_PLAN.md)

---

## 1. 任务状态总览

| ID | 任务 | 状态 | 实测证据摘要 |
|---|---|---|---|
| M0-01 | 环境记录与最小项目 | **PASS** | Windows 11 NTFS、Python 3.12.0 + Pydantic/PyYAML/pytest/SQLite FTS5、`uv 0.12.9`、`run_workflow` Python 3.13.18；落地 `AGENTS.md`、`.gitignore` 与工作区骨架 |
| M0-02 | Custom Agent/Subagent | **PARTIAL PASS** | 动态 `define_subagent` 只读子实例实测 PASS（`has_write_tools: false`）；静态 `.agents/agents/reader-review.md`（`tools: []`）与 `critic.md` 已部署，实测证实当前会话不热加载，待新会话复验 |
| M0-03 | Rules/Skills | **PARTIAL PASS** | 已核对 24 KB/20k tokens 与 frontmatter 规范，落地 `AGENTS.md` 与 `.agents/rules/guardrails.md`；新会话自动发现与 `.agents/skills.json` 路径解析待新会话复验 |
| M0-04 | Dynamic Workflow | **PASS** | `run_workflow` 并行 2 独立审稿 + 1 故障分支 17 秒完成，单分支异常捕获落盘成功；实测当前客户端无 `call_tool`，改用 `subprocess` 调 `py -3.12` PASS |
| M0-05 | Hooks 防呆护栏 | **PARTIAL PASS** | Windows `cmd /c` 实测 `m0_guard_hook.py` 毫秒级拦截 `.ainoval/HEAD`（103ms `deny`）与 `capabilities/releases/`（97ms `deny`）、放行草稿（97ms `allow`）；`.agents/hooks.json` 需新会话启动加载，待新会话复验宿主拦截 |
| M0-06 | 受信任工作区门禁方案 | **PASS** | 实测 `O_CREAT \| O_EXCL` 排他单写锁阻断并发写入；实测 Windows NTFS 句柄占用导致裸 `os.replace` 抛 `PermissionError (winerror=5)`，退避重试 4 次成功原子切换 `HEAD` |
| M0-07 | 资源/模型/平台限制 | **PASS** | 实测 `Model="flash"` 分层调用可用且稳定返回结构化 JSON；证实静态 Agent/Hook 属会话启动期加载（非热重载），明确能力升级需在章节边界/新会话生效 |
| M0-08 | 报告与决策 | **PASS** | 已形成本实测报告、修正 D06 原生集成细节，确认可启动 M1a 并于新会话首轮补齐静态配置复验 |

---

## 2. 详细实机证据

### 2.1 M0-01 — 环境、运行时与私有隔离（PASS）
- **操作系统与文件系统**：Windows 11（`Microsoft Windows NT 10.0.26300.0`）、PowerShell `5.1.26100.9818`、`E:` 盘 `NTFS`（`Healthy`）、`git version 2.43.0.windows.1`。
- **多 Python 运行时对照**：
  - `python` / `py -3.12`：`Python 3.12.0`（`<USER_HOME>\AppData\Local\Programs\Python\Python312\python.exe`），已安装 `pydantic 2.12.5`、`PyYAML 6.0.1`、`pytest 9.0.3`；标准库 `sqlite3 3.42.0` 实测 `FTS5` 虚拟表创建返回 `OK`。
  - 系统 `python3`：`Python 3.11.9`（Windows Store 应用别名），与主力环境分离；所有本地 CLI 与 Hook 命令统一使用 `py -3.12` 或项目 `.venv\Scripts\python.exe`。
  - 包管理器：`uv 0.12.9`。
  - `run_workflow` 运行时：平台内置独立 `Python 3.13.18`（`Windows-11`）。
- **工作区初始化与私有隔离**：已创建 [AGENTS.md](../../AGENTS.md)（1,595 bytes，无 frontmatter）及 [`.gitignore`](../../.gitignore)；`git check-ignore -v` 实测命中 `novels/`、`.ainoval/`、`capabilities/candidates/`、`runtime/` 与 `*.sqlite`。

### 2.2 M0-02 & M0-03 — Subagent 独立性、工具裁剪与加载时机（PARTIAL PASS）
- **动态只读子代理实测（PASS）**：通过 `define_subagent(Name="m0-readonly-critic", EnableWriteTools=False)` 创建独立子代理并调用 `invoke_subagent(..., Model="flash")`，返回：
  - `{"can_read_secret":true,"secret_prefix":"AZURE","has_write_tools":false}`
  - 证实独立子会话可正常读取目标文件且严格不具备任何文件写入或终端执行工具。
- **静态自定义岗位与会话加载边界（关键发现）**：
  - 已在工作区部署 [`.agents/agents/reader-review.md`](../../.agents/agents/reader-review.md)（`tools: []`）、[`.agents/agents/critic.md`](../../.agents/agents/critic.md)（`tools: [read_file]`）与 [`.agents/rules/guardrails.md`](../../.agents/rules/guardrails.md)。
  - 在当前已启动会话中调用 `invoke_subagent(TypeName="reader-review")` 与 `critic` 均返回 `not found or not allowed to be invoked`，证实静态 `.agents/agents/*.md` **不在会话中途热重载，而是在新会话启动时发现注册**。
  - **后续复验动作**：新开一次对话后，立即调用 `reader-review` 执行对秘密文件的负向读取测试，确认 `tools: []` 物理生效即可将 M0-02/M0-03 转为完全 PASS。

### 2.3 M0-04 & M0-07 — Dynamic Workflow 并行容错、CLI 调用与模型分层（PASS）
- **并行结构化输出与单分支异常隔离（PASS）**：
  - 通过 `run_workflow` 在 `parallel()` 中并发运行 `plot-review`（`model="flash"`）、`literary-review`（`model="flash"`）及 `simulated-fault` 故障分支，外层 `async def` 捕获异常并将各分支结果独立写入磁盘。
  - 实测耗时约 17 秒，两个有效审稿分支均通过 JSON Schema `finish` 校验并成功持久化，故障分支单独落盘 `.error.json` 且未取消兄弟分支。
- **工作流调用本地 CLI 实测修正（PASS）**：
  - 实测发现当前客户端 `run_workflow` 未注入 `call_tool` 原语（抛出 `name 'call_tool' is not defined`）。
  - 实测改由工作流脚本直接调用 Python 标准库 `subprocess.run(["py", "-3.12", ...])`，成功跨运行时调用 Python 3.12 业务环境并返回 `3.12.0 2.12.5 3.42.0`。已同步更新 [02_ANTIGRAVITY_NATIVE_INTEGRATION.md](../design/D06/02_ANTIGRAVITY_NATIVE_INTEGRATION.md)。

### 2.4 M0-05 — Hooks 防呆护栏与 Windows `cmd /c` 实测（PARTIAL PASS）
- 已部署 [`.agents/hooks.json`](../../.agents/hooks.json) 与 [scripts/m0_guard_hook.py](../../scripts/m0_guard_hook.py)，并修复了初版脚本 `lstrip("./")` 误裁 `.ainoval/` 前导点的路径规范化缺陷。
- **Windows `cmd /c` 载荷实测（PASS）**：
  - `write_file` → `.ainoval/HEAD`：`rc=0`，`103.1ms`，返回 `{"decision": "deny", ...}`；
  - `edit_file` → `capabilities/releases/v0.1.0/skills/a/SKILL.md`：`rc=0`，`96.9ms`，返回 `{"decision": "deny", ...}`；
  - `write_file` → `novels/demo/runtime/drafts/ch1.md`：`rc=0`，`97.0ms`，返回 `{"decision": "allow"}`。
- **宿主热加载边界（关键发现）**：在当前已启动会话中新增 `.agents/hooks.json` 后执行 `write_file` 未触发拦截，证实 `.agents/hooks.json` 同样属于**会话启动期加载**，待新开对话复验宿主实际拦截即可将 M0-05 转为完全 PASS。

### 2.5 M0-06 — Windows NTFS 单写锁与原子 HEAD 实测（PASS）
- **排他单写锁**：实测 `os.open(lock_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)`，第二并发写入者触发 `FileExistsError` 被准确拦截。
- **NTFS 句柄冲突与原子替换退避重试**：
  - 在目标 `HEAD` 文件被并发读句柄打开时，裸 `os.replace` 立即抛出 `PermissionError (winerror=5)`；
  - 使用退避重试封装后，在读句柄释放后的第 4 次重试成功完成原子替换（`HEAD` 更新为 `rev-0002`）。

---

## 3. 遗留项与下一步决策

1. **新会话 1 分钟补验清单**（建议下次新开对话时首轮执行）：
   - 验证 `.agents/agents/reader-review.md`（`tools: []`）无法读取测试文件；
   - 验证 `.agents/hooks.json` 在宿主层实际拦截向 `.ainoval/` 的 `write_file` 调用；
   - 验证 `.agents/skills/` 中新技能在新会话中被自动发现。
2. **里程碑放行结论**：核心动态编排（M0-04）、模型分层（M0-07）、Windows NTFS 单写与原子提交机制（M0-06）及基础环境（M0-01）均已实机 PASS，无架构级阻塞，**可立即进入 M1a（搭建 `pyproject.toml` / `ainoval` CLI 骨架与首批文学 Skills，跑通第一章真实创作闭环）**。
