---
name: manuscript-review
description: Conduct independent multi-angle Chinese manuscript review (canon, plot, character, literary, blind reader) with quoted evidence and P0-P4 severity.
---

# Manuscript Review（独立多视角审稿）

## 五大视角分工
- `canon-review`：设定、时间线、物品与状态一致性。
- `plot-review`：因果链条、冲突摩擦、节奏拖沓或跳步、章末钩子力度。
- `character-review`：人物动机、认知边界（是否知道不该知道的事）、对白声纹差异。
- `literary-review`：语言质感、画面感、机械化表达/AI 腔（词句、段落、结尾升华）。
- `reader-review`（盲审，`tools: []`）：仅凭阅读到的正文判断代入感、理解成本、情绪波动与追读欲望。

## 输出与证据规范
- 每条问题必须包含：`issue_id`、`severity`（`P0`/`P1`/`P2`/`P3`/`P4`）、`angle`、`quote`（原文摘录）、`impact`、`suggestion`。
- 禁止空泛夸奖或无原文证据的笼统批评；硬性 `P0` 与阻塞性 `P1` 不可被其他维度优点抵消。
