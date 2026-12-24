# Step 3 扩展蒸馏与泛化验证报告（《深海余烬》《废土崛起》《佣兵天下》）

- **新增蒸馏产出**：
  - 本地 Voice DNA 样本库：`references/voice-dna/shenhai_yujin.md`、`feitu_jueqi.md`、`yongbing_tianxia.md`
  - 工作室去私有化技法卡：`CARD-004`、`CARD-005`、`CARD-006`（索引见 `studio/knowledge/README.md`）
  - 题材包：`eldritch_mystery_slowburn.yaml`、`wasteland_pragmatic_progression.yaml`、`epic_ensemble_warfare.yaml`
  - 扩展评估基线：`evaluations/rubrics/pilot_style_baselines.yaml`（覆盖全部 5 部参考小说流派）
- **泛化验证用例**：`evaluations/cases/EVAL-STYLE-002.yaml`（雾海气象站与异常报修单，克系悬疑流）
- **盲测映射（本次刻意反转排列消除位置偏置）**：
  - `Sample M` = **Control**（`EVAL-STYLE-002_control.md`，无 `CARD-004` / `eldritch_mystery_slowburn` / `shenhai_yujin.md`）
  - `Sample N` = **Distilled Step 3**（`EVAL-STYLE-002_distilled.md`，注入 `CARD-004` + `eldritch_mystery_slowburn.yaml` + `shenhai_yujin.md`）

---

## 一、定量指标对比（Python 确定性统计）

| 指标 | Control（Sample M） | Distilled（Sample N） | 《深海余烬》全书参考基线 |
|---|---:|---:|---|
| 有效中字数 | 1,495 | 1,626 | 目标 1,400–1,800 |
| 段均字数 / 段长 CV | 39.05 / 0.589 | **55.69 / 0.790** | 47.9 / 0.70（红线 CV ≥ 0.65） |
| 短段（≤20字）占比 | 23.7% | **37.9%** | 22.7% |
| 句均字数 / 句长 CV | 22.48 / 0.554 | **28.33 / 0.573** | 37.8 / 0.74 |
| 对白段占比 | 36.8% | **51.7%** | 53.4% |
| 裸对白占对白比 / 最长连击 | 21.4% / 2 轮 | **33.3% / 5 轮** | 15.9% / 多轮快打 |
| 口语助词 / 万字 | 0.0 | **18.58** | 20.1 |
| AI 过渡词 / AI 套话 | 0.0 / 0.0 | **0.0 / 0.0** | 红线 ≤ 15.0 / ≤ 0.5 |

---

## 二、双盲独立评审结果（评测者均不知 M/N 来源）

| 独立评审视角 | Sample M（Control） | Sample N（Distilled） | 差距 | 胜出裁决 |
|---|---:|---:|---:|---|
| `critic`（`literary-review`，Q06–Q10 加权） | 7.18 / 10（7.0 / 7.4 / 6.8 / 7.5） | **8.83 / 10**（8.8 / 8.6 / 9.0 / 8.9） | **+1.65** | **Sample N 胜出** |
| `reader-review`（`tools: []` 盲审读者） | 7.20 / 10 | **8.80 / 10** | **+1.60** | **Sample N 胜出** |

### 关键证据与回填修正
1. **压倒性胜出维度**：Sample N 凭“电源线镇纸/飞行模式 61% 电量/两斤五花肉”的孤岛后勤实感、电话那头“临时工不敢往死里抡偷煤眼珠子怪”的错位喜剧、以及“门外 8 厘米红漆基准线只剩 1.4 厘米（刚好涨高 6.6 厘米即两老市寸）”的精密收尾赢得双盲一致高分；而 Control 组出现主角突然“未卜先知对暗号”与结尾向内开门缝测出两寸零三的物理穿帮。
2. **双盲指出的微瑕已回填至 `CARD-004`**：补充“严守认知边界（未知对象喊出未报姓氏必须当场起疑）”“避免提前突兀摸出后文道具”与“笔记保持碎片化关键词而非一二三总结”三条约束。
