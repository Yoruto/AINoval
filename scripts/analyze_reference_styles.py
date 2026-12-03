"""Step 1 quantitative style fingerprint analyzer for AINoval reference novels.

Computes chapter-, paragraph-, sentence-, dialogue-, and lexical-level
distributions across full UTF-8 reference texts, reusing observable signal
patterns from ``ainoval.validation`` without copying raw reference text into
tracked directories.
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from ainoval.validation import (
    AI_CLICHE_PATTERNS,
    AI_TRANSITION_PATTERNS,
    CLAUSE_SPLIT_RE,
    COLLOQUIAL_PARTICLE_RE,
    DE_PARTICLE_RE,
    MICRO_ACTION_RE,
    ZHE_ASPECT_RE,
)

ZH_CHAR_RE = re.compile(r"[\u4e00-\u9fff]")
SENT_SPLIT_RE = re.compile(r"[。！？!?]+")
CHAPTER_HEADING_RE = re.compile(
    r"^(?:正文\s+)?(?:序\s*章|楔子|尾声|终章|番外(?:\s*\S*)?|第[0-9零一二三四五六七八九十百千万两]+\s*[章节幕回部])\b.*"
)
BARE_DIALOGUE_RE = re.compile(r'^[“"「][^”"」]+[”"」][。！？!?…—]*$')
CONTAINS_DIALOGUE_RE = re.compile(r'[“"「][^”"」]{2,}[”"」]')

ONOMATOPOEIA_RE = re.compile(r"(?:啪|嗒|当啷|咔嚓|噗|咯吱|扑通|哗啦|砰|轰|叮|吱呀|嗡)")
COMMA_RE = re.compile(r"[，,]")

CLICHE_COMPILED = [(pat, re.compile(pat)) for pat in AI_CLICHE_PATTERNS]
TRANSITION_COMPILED = [(pat, re.compile(pat)) for pat in AI_TRANSITION_PATTERNS]


@dataclass
class ChapterSlice:
    title: str
    lines: list[str]
    zh_chars: int


def fast_zh_count(text: str) -> int:
    return len(ZH_CHAR_RE.findall(text))


def split_chapters(lines: list[str], min_chapter_zh: int = 300) -> list[ChapterSlice]:
    """Split a reference text into real chapters, skipping TOC & volume headers."""
    candidates: list[tuple[int, str]] = []
    for idx, raw in enumerate(lines):
        stripped = raw.strip()
        if not stripped or len(stripped) > 55:
            continue
        if CHAPTER_HEADING_RE.match(stripped):
            candidates.append((idx, stripped))

    if not candidates:
        body = [ln.strip() for ln in lines if ln.strip()]
        return [ChapterSlice(title="全文", lines=body, zh_chars=fast_zh_count("\n".join(body)))]

    chapters: list[ChapterSlice] = []
    for pos, (start_idx, heading) in enumerate(candidates):
        end_idx = candidates[pos + 1][0] if pos + 1 < len(candidates) else len(lines)
        body_lines = [ln.strip() for ln in lines[start_idx + 1 : end_idx] if ln.strip()]
        if not body_lines:
            continue
        zh = fast_zh_count("\n".join(body_lines))
        if zh >= min_chapter_zh:
            chapters.append(ChapterSlice(title=heading, lines=body_lines, zh_chars=zh))
    return chapters


def _quantiles(values: list[float | int]) -> dict[str, float]:
    if not values:
        return {"mean": 0.0, "median": 0.0, "stdev": 0.0, "cv": 0.0, "p25": 0.0, "p75": 0.0}
    s = sorted(values)
    n = len(s)
    mean_v = sum(s) / n
    med_v = float(statistics.median(s))
    stdev_v = float(statistics.pstdev(s)) if n > 1 else 0.0
    cv_v = (stdev_v / mean_v) if mean_v > 0 else 0.0
    return {
        "mean": round(mean_v, 2),
        "median": round(med_v, 2),
        "stdev": round(stdev_v, 2),
        "cv": round(cv_v, 3),
        "p25": round(float(s[int(0.25 * (n - 1))]), 2),
        "p75": round(float(s[int(0.75 * (n - 1))]), 2),
    }


def analyze_chapters(chapters: list[ChapterSlice]) -> dict[str, Any]:
    chapter_zh_list: list[int] = []
    para_lens: list[int] = []
    sent_lens: list[int] = []
    clause_lens: list[int] = []

    total_paras = 0
    dialogue_paras = 0
    bare_dialogue_paras = 0
    max_bare_streak = 0
    chapters_with_3plus_bare_streak = 0

    total_zh = 0
    de_count = 0
    comma_count = 0
    onomatopoeia_count = 0
    colloquial_count = 0
    micro_action_count = 0
    zhe_count = 0

    cliche_counts: dict[str, int] = {pat: 0 for pat, _ in CLICHE_COMPILED}
    transition_counts: dict[str, int] = {pat: 0 for pat, _ in TRANSITION_COMPILED}

    for ch in chapters:
        chapter_zh_list.append(ch.zh_chars)
        total_zh += ch.zh_chars
        joined = "\n".join(ch.lines)

        de_count += len(DE_PARTICLE_RE.findall(joined))
        comma_count += len(COMMA_RE.findall(joined))
        onomatopoeia_count += len(ONOMATOPOEIA_RE.findall(joined))
        colloquial_count += len(COLLOQUIAL_PARTICLE_RE.findall(joined))
        micro_action_count += len(MICRO_ACTION_RE.findall(joined))
        zhe_count += len(ZHE_ASPECT_RE.findall(joined))

        for pat, rx in CLICHE_COMPILED:
            hits = len(rx.findall(joined))
            if hits:
                cliche_counts[pat] += hits
        for pat, rx in TRANSITION_COMPILED:
            hits = len(rx.findall(joined))
            if hits:
                transition_counts[pat] += hits

        streak = 0
        ch_has_3plus = False
        for para in ch.lines:
            p_zh = fast_zh_count(para)
            if p_zh == 0:
                continue
            total_paras += 1
            para_lens.append(p_zh)

            is_bare = bool(BARE_DIALOGUE_RE.match(para))
            has_dlg = is_bare or bool(CONTAINS_DIALOGUE_RE.search(para))
            if has_dlg:
                dialogue_paras += 1
            if is_bare:
                bare_dialogue_paras += 1
                streak += 1
                if streak > max_bare_streak:
                    max_bare_streak = streak
                if streak >= 3:
                    ch_has_3plus = True
            else:
                streak = 0

            for seg in SENT_SPLIT_RE.split(para):
                s_zh = fast_zh_count(seg)
                if s_zh > 0:
                    sent_lens.append(s_zh)

            for cl in CLAUSE_SPLIT_RE.split(para):
                c_zh = fast_zh_count(cl)
                if c_zh > 0:
                    clause_lens.append(c_zh)

        if ch_has_3plus:
            chapters_with_3plus_bare_streak += 1

    per_10k = (10000.0 / total_zh) if total_zh else 0.0
    per_100 = (100.0 / total_zh) if total_zh else 0.0

    transition_per_10k = {
        pat: round(cnt * per_10k, 3) for pat, cnt in sorted(transition_counts.items(), key=lambda kv: -kv[1]) if cnt > 0
    }
    cliche_per_10k = {
        pat: round(cnt * per_10k, 3) for pat, cnt in sorted(cliche_counts.items(), key=lambda kv: -kv[1]) if cnt > 0
    }

    return {
        "chapter_count": len(chapters),
        "total_zh_chars": total_zh,
        "chapter_zh": _quantiles(chapter_zh_list),
        "paragraph_count": total_paras,
        "paragraph_zh": _quantiles(para_lens),
        "short_para_le15_ratio": round(sum(1 for n in para_lens if n <= 15) / total_paras, 4) if total_paras else 0.0,
        "short_para_le20_ratio": round(sum(1 for n in para_lens if n <= 20) / total_paras, 4) if total_paras else 0.0,
        "long_para_ge120_ratio": round(sum(1 for n in para_lens if n >= 120) / total_paras, 4) if total_paras else 0.0,
        "sentence_count": len(sent_lens),
        "sentence_zh": _quantiles(sent_lens),
        "clause_zh": _quantiles(clause_lens),
        "short_sent_le10_ratio": round(sum(1 for n in sent_lens if n <= 10) / len(sent_lens), 4) if sent_lens else 0.0,
        "long_sent_ge40_ratio": round(sum(1 for n in sent_lens if n >= 40) / len(sent_lens), 4) if sent_lens else 0.0,
        "dialogue_para_ratio": round(dialogue_paras / total_paras, 4) if total_paras else 0.0,
        "bare_dialogue_among_dialogue_ratio": round(bare_dialogue_paras / dialogue_paras, 4)
        if dialogue_paras
        else 0.0,
        "max_bare_dialogue_streak": max_bare_streak,
        "chapters_with_3plus_bare_dialogue_ratio": round(chapters_with_3plus_bare_streak / len(chapters), 4)
        if chapters
        else 0.0,
        "de_per_100_zh": round(de_count * per_100, 3),
        "comma_per_100_zh": round(comma_count * per_100, 3),
        "onomatopoeia_per_10k_zh": round(onomatopoeia_count * per_10k, 2),
        "colloquial_particles_per_10k_zh": round(colloquial_count * per_10k, 2),
        "micro_action_per_10k_zh": round(micro_action_count * per_10k, 2),
        "zhe_aspect_per_10k_zh": round(zhe_count * per_10k, 2),
        "ai_transition_total_per_10k_zh": round(sum(transition_counts.values()) * per_10k, 3),
        "ai_transition_breakdown_per_10k_zh": transition_per_10k,
        "ai_cliche_total_per_10k_zh": round(sum(cliche_counts.values()) * per_10k, 3),
        "ai_cliche_breakdown_per_10k_zh": cliche_per_10k,
    }


def analyze_single_markdown(md_path: Path) -> dict[str, Any]:
    lines = [ln.strip() for ln in md_path.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.strip().startswith("#")]
    ch = ChapterSlice(title=md_path.name, lines=lines, zh_chars=fast_zh_count("\n".join(lines)))
    return analyze_chapters([ch])


def format_markdown_report(results: list[dict[str, Any]], trial_results: list[dict[str, Any]]) -> str:
    lines: list[str] = [
        "# Step 1：5 部参考小说文风指纹定量分析报告",
        "",
        "## 1. 核心总览对比（全书真实章节统计）",
        "",
        "| 书名（作者） | 有效章数 | 章均中字数 | 段均字数 / 中位数 / CV | 短段(≤20字) | 句均字数 / CV | 短句(≤10字) | 对白段占比 | 裸对白占对白比 | 3+连击裸对白章比 |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for item in results:
        m = item["metrics"]
        lines.append(
            f"| {item['title']}（{item['author']}） | {m['chapter_count']} | {m['chapter_zh']['mean']:.0f} | "
            f"{m['paragraph_zh']['mean']:.1f} / {m['paragraph_zh']['median']:.0f} / {m['paragraph_zh']['cv']:.2f} | "
            f"{m['short_para_le20_ratio']*100:.1f}% | "
            f"{m['sentence_zh']['mean']:.1f} / {m['sentence_zh']['cv']:.2f} | "
            f"{m['short_sent_le10_ratio']*100:.1f}% | "
            f"{m['dialogue_para_ratio']*100:.1f}% | "
            f"{m['bare_dialogue_among_dialogue_ratio']*100:.1f}% | "
            f"{m['chapters_with_3plus_bare_dialogue_ratio']*100:.1f}% |"
        )

    lines.extend(
        [
            "",
            "## 2. 词句质感与 AI 信号对照（每百字 / 每万字频率）",
            "",
            "| 书名 | `的`字/百字 | 逗号/百字 | 口语助词/万字 | 拟声词/万字 | AI过渡词合计/万字 | AI套话合计/万字 |",
            "|---|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for item in results:
        m = item["metrics"]
        lines.append(
            f"| {item['title']} | {m['de_per_100_zh']:.2f} | {m['comma_per_100_zh']:.2f} | "
            f"{m['colloquial_particles_per_10k_zh']:.1f} | {m['onomatopoeia_per_10k_zh']:.1f} | "
            f"{m['ai_transition_total_per_10k_zh']:.2f} | {m['ai_cliche_total_per_10k_zh']:.2f} |"
        )

    if trial_results:
        lines.extend(
            [
                "",
                "## 3. 本地试写章对照（M1a `m1a-trial-001`）",
                "",
                "| 样本 | 中字数 | 段均字数 / CV | 短段(≤20字) | 句均字数 / CV | 短句(≤10字) | 对白段占比 | 裸对白占对白比 | `的`/百字 | AI过渡词/万字 |",
                "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
            ]
        )
        for tr in trial_results:
            m = tr["metrics"]
            lines.append(
                f"| {tr['label']} | {m['total_zh_chars']} | "
                f"{m['paragraph_zh']['mean']:.1f} / {m['paragraph_zh']['cv']:.2f} | "
                f"{m['short_para_le20_ratio']*100:.1f}% | "
                f"{m['sentence_zh']['mean']:.1f} / {m['sentence_zh']['cv']:.2f} | "
                f"{m['short_sent_le10_ratio']*100:.1f}% | "
                f"{m['dialogue_para_ratio']*100:.1f}% | "
                f"{m['bare_dialogue_among_dialogue_ratio']*100:.1f}% | "
                f"{m['de_per_100_zh']:.2f} | "
                f"{m['ai_transition_total_per_10k_zh']:.2f} |"
            )

    lines.extend(["", "## 4. 各书 AI 过渡词与套话明细（每万字）", ""])
    for item in results:
        m = item["metrics"]
        lines.append(f"### {item['title']}（{item['author']}）")
        lines.append(f"- 过渡词明细: `{json.dumps(m['ai_transition_breakdown_per_10k_zh'], ensure_ascii=False)}`")
        lines.append(f"- 套话明细: `{json.dumps(m['ai_cliche_breakdown_per_10k_zh'], ensure_ascii=False)}`")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyze quantitative style fingerprints of reference novels.")
    parser.add_argument("--catalog", default=str(ROOT / "references" / "catalog.yaml"))
    parser.add_argument("--out-dir", default=str(ROOT / "references" / "analysis"))
    args = parser.parse_args()

    catalog = yaml.safe_load(Path(args.catalog).read_text(encoding="utf-8"))
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    results: list[dict[str, Any]] = []
    for entry in catalog["references"]:
        txt_path = ROOT / entry["text_file"]
        raw_lines = txt_path.read_text(encoding="utf-8").splitlines()
        chapters = split_chapters(raw_lines, min_chapter_zh=300)
        metrics = analyze_chapters(chapters)

        first3_metrics = analyze_chapters(chapters[:3]) if len(chapters) >= 3 else metrics
        results.append(
            {
                "id": entry["id"],
                "title": entry["title"],
                "author": entry["author"],
                "metrics": metrics,
                "opening_3_chapters_metrics": first3_metrics,
            }
        )

    trial_results: list[dict[str, Any]] = []
    for ver in ("CH-0001_v1.md", "CH-0001_v6.md"):
        p = ROOT / "novels" / "m1a-trial-001" / "runtime" / "drafts" / ver
        if p.exists():
            trial_results.append({"label": ver, "metrics": analyze_single_markdown(p)})

    json_path = out_dir / "step1_style_fingerprint.json"
    md_path = out_dir / "step1_style_fingerprint.md"
    json_path.write_text(
        json.dumps({"references": results, "trial_comparison": trial_results}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    md_path.write_text(format_markdown_report(results, trial_results), encoding="utf-8")
    print(f"Wrote {json_path} and {md_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
