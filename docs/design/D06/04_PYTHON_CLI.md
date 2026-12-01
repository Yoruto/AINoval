# Python 业务工具

状态：**FROZEN（继承原设计）**；上级：[D06_ANTIGRAVITY_IMPLEMENTATION.md](../D06_ANTIGRAVITY_IMPLEMENTATION.md)。

范围：原第 5 节；CLI 命令、确定性职责与可信调用。原文迁移保留章节编号及规则。文中“第 N 节”等编号指上级原章节，跨节按上级索引查阅。工程示例、验收目标和平台能力不代表已实现。

[设计索引](../README.md) · [开发总计划](../../development/V0.1_DEVELOPMENT_PLAN.md)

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

