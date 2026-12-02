# AINoval（NovelStudio）工作区总纲

本工作区为基于 Google Antigravity 的中文小说 AI 创作工作室（NovelStudio）。工作区采用受信任防误操作模型（D06-F01）。

## 核心守则

1. **最高治理权**：作者（Owner）掌握核心创作方向（CP0）、受保护设定变更（CN0/CN1）、正文人工保护锁（ML0/ML1）及高影响演化裁决权。沉默不构成批准，计划批准不替代正文验收。
2. **职责与工具边界**：
   - 默认入口为总编辑（`chief-editor`），按任务目标动态调度策划、研究、主笔、独立审稿、定向修订、档案与进化岗位。
   - 文学技法与流程细节按需加载 `.agents/skills/` 下的专业 Skills，不在全局规则堆砌审美公式。
   - 审稿岗位只读目标快照；盲审读者（`reader-review`）配置 `tools: []` 无本地文件读取权限，仅接收组装注入的可读正文，严禁泄露隐藏真相与未来大纲。
3. **正式数据与防呆门禁**：
   - 权威正文、Canon 与能力发布版本仅经确定性 `ainoval` CLI 门禁校验单写提交（不可变快照 + 原子 `HEAD`）；禁止绕过 CLI 直接覆写正式快照或评估基线。
   - 面向 Agent 的结构化契约使用精简语义字段，由 `ainoval/governance.py` 确定性推导完整治理与审计编码（D06-F04）。
4. **私有资产保护**：`novels/`、`.ainoval/`、候选实验与参考原文严禁提交至公开 Git 仓库。

规范导航见 `docs/README.md`；当前开发计划与进度见 `docs/development/V0.1_DEVELOPMENT_PLAN.md`。
