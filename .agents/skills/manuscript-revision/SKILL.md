---
name: manuscript-revision
description: Execute minimal surgical PATCH revisions and Fact-Locked Plainspoken De-AI passes on Chinese novel drafts while preserving voice and untouched scenes.
---

# Manuscript Revision（定向修订与白描脱水双通道）

修订师（`reviser`）承担两类独立职责，按总编辑裁决分别或顺序执行：

## 通道一：逻辑与结构定向修订（Surgical PATCH）
1. **最小必要改动**：仅针对总编辑裁决采纳的 `P0`/`P1` 及明确 `P2` 问题做精准手术，不把原本写得好的段落顺手重写成平庸模板。
2. **保留原稿与差异可追溯**：严禁覆盖原稿，输出新版本文件并逐条说明对应修复了哪个 `issue_id`。
3. **保护作者锁**：严禁覆盖 `ML0`/`ML1` 作者人工修改段落。

## 通道二：带事实锁的白描脱水通道（Fact-Locked Plainspoken De-AI Pass）
当 `literary-review` 或 `ainoval chapter check` 提示存在精装腔、节拍器节奏或高概率分镜段时，执行专项“脱水”：
1. **事实锁（Fact Lock，绝对红线）**：改写前先列出本段不可更改的**人物、时间、地点、物品、数字、因果结论与伏笔**；脱水过程**严禁删改、编造或漂移任何事实**。
2. **句法打碎与口语松弛（Cadence Fracture & Breathability）**：打散工整的三句复句结构以及“7–14字等长逗号小句”拼装，混入极短独句、一气呵成带多逗号的口语长句、自然语气词（`啊/呢/吧/嘛/呗`）与 1–2 处非功能性俗世闲笔。
3. **砍逐帧动作与隐性“着”字模板**：合并 4 步以上的连续微动作说明书，将高频“写实微动作过拟合”（`攥着/捏着/按住/盯住/扫过` + 持续体 `着` + `一记/一枚` + 感官四连）替换为干净利落的单动词，砍掉多余嗓音形容词与高频 AI 过渡词。
4. **对齐 Voice DNA**：对照项目 `style/guide.md` 的风格锚点，补入 1–2 处贴合 POV 人物性格的俗世比喻、私心或留白。
5. **独立复验**：修订稿完成后必须交回独立审稿对新 SHA256 快照复验。
