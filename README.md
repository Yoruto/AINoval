# AINoval

NovelStudio：基于 Google Antigravity 的中文小说 AI 创作工作室。

目标：专业 Agent 协作、Skills 驱动文学创作、长期记忆、独立审稿与受控自主进化。当前处于 **V0.1 开发推进中（M0 核心探针与 M1a 首章闭环已通过，已完成低分辨率细纲/文风基线/技法卡底座增强，待 M0 静态配置补验与 M1b 事务归档底座）**。

设计进度与路线：[docs/design/README.md](docs/design/README.md)。D01–D06（含 2026-12-02 D06-F01～F04 裁决）已冻结，总体设计阶段完成。

- [最终一致性审核](docs/design/FINAL_DESIGN_REVIEW.md)
- [V0.1 开发计划（M0–M6）](docs/development/V0.1_DEVELOPMENT_PLAN.md)
- [M0 验证报告](docs/development/M0_VALIDATION_REPORT.md) · [M1a 验证报告](docs/development/M1A_VALIDATION_REPORT.md)
- [通用技法卡与题材包目录](studio/knowledge/README.md)（6 张脱敏技法卡 + 5 个题材包）
- 当前进度：
  - **M0**：核心实机探针通过，静态 Agent/Hook 配置待新会话 1 分钟复验；
  - **M1a**：首章文学闭环通过，并已补充 **Voice DNA 锚点、带事实锁的白描脱水通道、低分辨率弹性细纲、5 类章型轮换、跨章结构冷却表（`structure_ledger.yaml`）、深层句法密度建议信号** 及 **可选腾讯 EdgeOne 朱雀参考检测 CLI**（`ainoval chapter zhuque` / `--zhuque`）；
  - **M3 前置沉淀**：已落地 7 份岗位定义（`.agents/agents/`）、6/15 个核心 Skills（新增 `reference-research`、`style-learning`）、`scripts/analyze_reference_styles.py`、纯聚合统计基线（`evaluations/rubrics/pilot_style_baselines.yaml`）及 2 组 A/B 盲评用例（`EVAL-STYLE-001/002`）；
  - **测试状态**：`pytest` 7/7 通过。尚未完成 M1b（治理防腐层与事务归档）、M3 完整验收与 V0.1 终验。

- [完整文档中心](docs/README.md) — 按主题查阅全部设计规范与开发任务。
