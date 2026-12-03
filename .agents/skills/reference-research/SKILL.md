---
name: reference-research
description: Deconstruct reference novels into abstracted craft knowledge cards, structural patterns, and genre packs without leaking private source texts into project Canon or Git. Use for WF03 research tasks.
---

# Reference Research（参考拆书与技法拆解）

依据 `D01-05` 与 `WF03` 规范，从合法本地参考库（`references/`）提取可复用的叙事与文风技法，严格执行**原始资料与抽象知识分离**。

## 核心红线

1. **严禁整本灌入上下文**：必须先用脚本或行号检索定位目标章节与场景切片，按需读取局部片段。
2. **参考不是 Canon**：绝不把参考作品的人名、地名、设定或事件自动写入任何原创小说项目的 `canon/`。
3. **公共知识去私有化**：写入 `studio/knowledge/` 或 `studio/genre-packs/` 的共享知识卡必须完成**抽象提炼**，不得包含受版权保护的原文大段摘录或可识别私有设定；原著原文锚点（Voice DNA）与对照摘录仅保存在 `.gitignore` 排除的 `references/` 本地目录中。
4. **多来源不盲混**：不同作品的技法应独立标注适用题材、前提条件与反面副作用，不得强行拼盘。

## 四步拆书流程

1. **明确研究目标与切片维度**
   - 确定要解决的创作痛点（如：黄金三章钩子、裸对白快打、悬疑信息差、情绪反差或升级爽点）。
   - 先运行定量指纹扫描（`scripts/analyze_reference_styles.py`）锁定代表章节，再抽取 3–5 个典型场景（开篇、日常、交锋、高潮）。
2. **四级结构拆解**
   - **篇章级**：期待感账本（进场问题 → 中段摩擦 → 兑现/反转 → 章末钩子）。
   - **场景级**：信息差调度、冲突升级节拍、闲笔与主线的比例。
   - **句段级**：段落长度方差、短独句截断位置、裸对白连击轮数。
   - **POV 级**：视角人物的利益盘算、吐槽底色与感官取舍。
3. **沉淀结构化知识卡（`studio/knowledge/`）**
   - 每张知识卡须包含：`card_id`、`category`、`applicable_genres`、`principle`（可执行原则）、`anatomy`（结构拆解）、`anti_pattern`（AI 常见劣化写法）、`exceptions`（何时禁用，防副作用）、`eval_rubric`（验收判据）。
4. **独立对照验证（禁止跳过）**
   - 新知识卡或题材包进入正式推荐前，须在 `evaluations/cases/` 通过同模型 A/B 盲评验证（比较文学质量与定量节奏分布，无退化方可启用）。
