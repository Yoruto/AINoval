---
name: chapter-planning
description: Plan Chinese novel chapter contracts, low-resolution flexible scene outlines, volume-level chapter archetype rotation, structural cooldown ledgers, and multi-chapter expectation arcs. Use before drafting any chapter.
---

# Chapter Planning（低分辨率弹性细纲与跨章结构防同构）

写长篇小说时，当词句级 AI 味被清零后，残留的“AI 味”主要来自**过密的 Beat 填表细纲、技法卡硬化成的单章模具，以及每章必强行闭环的微小说节奏**。本章策划方法用于从源头打破结构性 AI 味。

## 五条核心原则

### 1. 低分辨率弹性细纲（反“330 字 Beat 填表”）
- **禁止逐帧填表**：严禁把一章 2,500–3,500 字切死成 6–8 个精确字数与道具触发脚本的 Beat 格子，也严禁让出场的每件物品都在 300 字内充当必响的契诃夫枪。
- **场景默认 1–2 个连贯大场**（跨时空、多浪游走或双线硬切时可拆至 3–4 场），每场只约束 **4 项弹性骨架**：
  - `entry_state`：入场状态（人物此刻正在做什么、脑子里压着什么日常琐事/情绪）；
  - `core_anchors`：仅限 **1–2 个**不可跳过的情节或信息转折锚点（不写死过程细节）；
  - `slack_zone`：显式预留 **20%–30% 的无任务留白带**（人情插曲、不回收的生活物件、人物走神、世界观闲笔或岔话，严禁把 100% 篇幅压成高压压缩饼干）；
  - `exit_shift`：离场时的局势/关系/认知变化与自然动作落点（**禁止抒情总结升华**）。

### 2. 卷级章型轮换谱系（打破“单章全闭环”微小说模具）
- 将“期待感账本”从单章拉升到 **3–5 章的小弧线（Mini-Arc）**，允许线索跨章延后兑现，不要求每章都独立演完“铺垫 → 发现异物 → 交锋 → 卡点反转”。
- 每章必须显式选定以下 **5 类章型（`chapter_archetype`）** 之一，且**严禁连续两章复用同一种章型**：
  1. `slow_burn_setup`（日常蓄水章）：前 70%–80% 压在低烈度生活流、人物相处或俗世事务里，异常只露冰山一角，靠真实人情与慢燃建立代入感；
  2. `dialogue_misdirection`（信息错位文戏章）：以多方信息差、试探、回避、误判驱动，近乎零动作戏，靠对白潜台词与立场摩擦制造张力；
  3. `episodic_wander`（多浪游走章）：按 3–4 浪松弛推进（小波折 → 路遇插曲/损友 → 脱离主线的世界观闲笔 → 末浪撞入正题），适合开篇或转场；
  4. `crosscut_escalation`（多线/时间差硬切章）：利用空间硬切、双视角信息差或倒计时推进，打破单一 POV 线性跟拍；
  5. `payoff_burst`（集中爆发/清算章）：集中兑现前 2–3 章蓄积的压力、伏笔与冲突，给出高烈度情绪释放。

### 3. 结构指纹冷却表（Structural Cooldown，跨章防撞脸）
- 规划本章前，必须先读取项目 `design/outlines/structure_ledger.yaml`（近 5 章结构指纹账本）。
- 下列 **4 类高辨识度结构指纹** 一旦使用，默认进入 **3–5 章冷却期**，禁止在冷却期内换皮复刻：
  - `opening_pattern`：开篇时空与情境（如“深夜孤点值守”“雨夜推门入铺”“面试翻车”）；
  - `conflict_engine`：对手/冲突引擎（如“职场化反差怪客”“倒计时强逼抉择”“物理物证排查”）；
  - `ending_cut`：章末收尾手法（如“嘴硬算账反问截断”“实测读数冷吐槽”“突发敲门/门外异响”）；
  - `voice_devices`：强风味技法卡配额（如 `CARD-003` 穷鬼算账双声部、`CARD-004` 理性错位荒诞——高风味技法是调味料，禁止连续多章常驻）。
- 细纲定稿后，需将本章的 `structural_fingerprint` 写入待登记项，供后续章节避让。

### 4. 反“过度精密闭环”与“卡点投喂”
- 严格区分**“逻辑不穿帮”**与**“把巧合焊成发条机械链”**。
- 禁止为了在单章 2,500 字内自圆其说，设计过度精密的物理/巧合连锁（如“共用立柱翻板卡硬币串入隔壁退币槽”“倒计时最后 4 秒手机恰好亮屏弹催租余额”“闪电一瞬肉眼判定缺口严丝合缝”）。
- 优先采用**跨章延迟因果**：人物的经济/生存压力提前 1–2 章自然融进生活，物证与悬念允许本章只露半截、留毛边，隔数章再拼合。

### 5. 必经总编辑细纲门禁（含结构防同构审核）
细纲生成后必须经 `chief-editor` 审核通过方可进入起草；审核除校验因果链条、Canon 一致性与人物认知边界外，还必须核查 **4 项结构闸门**：
1. **分辨率检查**：是否过度细化成逐帧 Beat 填表？
2. **留白检查**：是否明确规划了 20%–30% 的无任务留白带，且包含低烈度段落？
3. **冷却检查**：与 `structure_ledger.yaml` 中近 3–5 章对比，章型、开篇模式、对手引擎与收尾手法是否撞车？
4. **反发条检查**：是否存在强行单章闭环、卡点投喂或过度巧合的物理机械链？

---

## 细纲最小结构契约

```yaml
chapter_title: "章节标题"
chapter_archetype: "slow_burn_setup | dialogue_misdirection | episodic_wander | crosscut_escalation | payoff_burst"
arc_position: "setup | build | turn | payoff | cooldown"
expectation_ledger:
  arc_thread: "所属 3–5 章小弧线的核心悬念"
  entering_hook: "读者进入本章时的具体期待或未竟状态"
  chapter_payoff: "本章推进或兑现的局部变化（蓄水章允许仅推进关系/氛围，不强行揭秘）"
  ending_state: "章末自然落点（可为动作/物件/认知缺口/余味留白，不强制强反转）"
structural_fingerprint:
  opening_pattern: "简短标签（如：白昼市井跑腿）"
  conflict_engine: "简短标签（如：熟人无意揭破时间悖论）"
  ending_cut: "简短标签（如：静默异响声源落点）"
  voice_devices: ["本场选用的 0–1 个主技法卡，严禁全量堆叠"]
scenes:
  - scene_id: "CH-XXXX-SC01"
    pov: "视角人物"
    location_time: "时空与基调"
    intensity_level: "low | medium | high"
    target_chars: 1400
    entry_state: "人物入场时正在处理的日常事或情绪"
    core_anchors:
      - "锚点 1（核心事件或信息变化，不写死逐帧动作）"
      - "锚点 2（可选）"
    slack_zone: "明确本场 20%–30% 的无任务留白内容（闲笔/人情/不回收细节）"
    exit_shift: "离场时的状态变化与具体落点"
```

按题材按需加载 [studio/genre-packs/](../../studio/genre-packs/) 与 [studio/knowledge/](../../studio/knowledge/)（`CARD-001`～`CARD-006`），但须服从本章配额与冷却表，切忌把所有技法卡叠进同一章。
