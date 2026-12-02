---
name: manuscript-revision
description: Execute minimal surgical PATCH revisions on Chinese novel drafts based on arbitrated review verdicts while preserving voice and untouched scenes.
---

# Manuscript Revision（定向修订）

## 修订原则
1. **最小必要改动（PATCH 优先）**：仅针对总编辑裁决采纳的 `P0`/`P1` 及明确 `P2` 问题做精准手术，不把原本写得好的段落顺手重写成平庸模板。
2. **保留原稿与差异可追溯**：严禁覆盖原稿，输出新版本文件并逐条说明对应修复了哪个 `issue_id`。
3. **防引入新 AI 腔**：修补逻辑漏洞或删减冗余时，保持全章句式节奏与人物声纹统一，不追加解释性说明段。
4. **独立复验**：修订稿完成后必须交回独立审稿对新 SHA256 快照复验。
