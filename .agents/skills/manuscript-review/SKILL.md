---
name: manuscript-review
description: Conduct independent multi-angle Chinese manuscript review (canon, plot, character, literary, blind reader) with quoted evidence and P0-P4 severity.
---

# Manuscript Review（独立多视角审稿）

## 五大视角分工
- `canon-review`：设定、时间线、物品与状态一致性。
- `plot-review`：因果链条、冲突摩擦、节奏拖沓或跳步、章末钩子力度。
- `character-review`：人物动机、认知边界（是否知道不该知道的事）、对白声纹差异。
- `literary-review`：语言质感与深层“AI 味/机械化”排查，必须重点核查 6 项：
  1. 定语堆砌（每个名词前贴 2–3 个形容词）；
  2. 句长/段长节拍器化（缺少极短独句段与节奏陡变）；
  3. 对白标签流水线（每句对白必配“嗓音干冷/发哑/骤冷”）；
  4. 高频 AI 过渡词（`几乎同时/紧接着/骤然/倏地/赫然/竟/顺势/死死` 扎堆）；
  5. 过度解释补丁（用大段说明文解释机关、物理变化或行话）；
  6. 缺少视角人物活人感与口语体温。
- `reader-review`（盲审，`tools: []`）：仅凭阅读到的正文判断代入感、理解成本、情绪波动与追读欲望。

## 输出与证据规范
- 每条问题必须包含：`issue_id`、`severity`（`P0`/`P1`/`P2`/`P3`/`P4`）、`angle`、`quote`（原文摘录）、`impact`、`suggestion`。
- 禁止空泛夸奖或无原文证据的笼统批评；硬性 `P0` 与阻塞性 `P1` 不可被其他维度优点抵消。
