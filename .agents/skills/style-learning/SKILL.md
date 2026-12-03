---
name: style-learning
description: Distill author voice fingerprints, quantitative rhythm baselines, Voice DNA anchor libraries, and AI-degradation contrast pairs from reference texts. Use when building style guides or calibrating prose voice.
---

# Style Learning（文风指纹提炼与 Voice DNA 构建）

依据 `D04-03` 规范，将真实人类作家的语言手感转化为可测量基线与可直接对齐的 Few-Shot 风格锚点（Voice DNA）。

## 六维文风提取框架

1. **定量节奏指纹（Python 可观测信号）**
   - 统计章均字数、段长均值/中位数/变异系数（`CV`）、短段比例（`≤20` 字）、句长均值/`CV`、短句比例（`≤10` 字）。
   - 核查对白段占比、**裸对白占对白比**（无动作/嗓音标签）、3+ 轮连击纯对白占比、`的` 字密度及过渡词万字频次。
2. **词法与口语毛边**
   - 识别视角人物独有的俗世比喻、省略主语、口语虚词与自嘲短句；严防把“随机错别字”或“过度网络烂梗”误当人味。
3. **句法与呼吸切镜**
   - 观察如何用 2–8 字独句段制造情绪刹车或动作顿挫，以及长句内部如何靠短语并列加速而非靠定语从句拖垮。
4. **对白声纹与潜台词**
   - 统计对白交锋中动作标签的真实克制比例；提炼“答非所问、借物试探、短句打断”等非播音腔对白策略。
5. **情绪反差与留白**
   - 提炼如何用日常琐事反衬危机，或用物证/动作截断替代直白心理总结。
6. **边界与禁忌标注**
   - 明确记录该文风在何种题材/场景下会失效（例如强吐槽腔在冷硬历史或压抑悬疑中会出戏）。

## 两大产出物

- **本地 Voice DNA 样本库**（存于 `.gitignore` 排除的 `references/voice-dna/`）：按场景类型（开篇立人设 / 裸对白快打 / 高张力冲突 / 闲笔过渡）收录 300–500 字原著锚点与“AI 精装劣化改写对照”，供本地项目 `style/guide.md` 选用。
- **抽象题材规范与评估基线**（存于 `studio/genre-packs/` 与 `evaluations/rubrics/`）：仅含去私有化的统计分布区间、可复用技法原则与新撰原创示范句。
