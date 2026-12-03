"""Deterministic manuscript & contract checks (M1a)."""

from __future__ import annotations

import re
import statistics
from pathlib import Path
from typing import Any

from ainoval.project import sha256_text

# Observable surface & deep rhythm signals only (per D04/03: signals assist review, never auto-ban)
AI_CLICHE_PATTERNS = [
    r"嘴角勾起一抹",
    r"嘴角扯出.{0,4}弧度",
    r"眼中闪过一丝",
    r"深吸一口气.*?明白",
    r"未来的路还很长",
    r"命运的齿轮开始转动",
    r"空气仿佛凝固了",
    r"不知过了多久",
]

AI_TRANSITION_PATTERNS = [
    r"几乎同时",
    r"话音未落",
    r"紧接着",
    r"紧跟着",
    r"就在那一刹",
    r"骤然",
    r"倏地",
    r"赫然",
    r"顺势",
    r"死死",
    r"嗓音(?:发哑|干冷|骤冷|沙哑|像)",
]

PLACEHOLDER_PATTERNS = [
    r"TODO",
    r"待补全",
    r"\[此处省略",
    r"TBD",
]

# Deep syntactic-density advisory signals calibrated against 15.45M-char human corpus
MICRO_ACTION_RE = re.compile(
    r"(?:攥着|捏着|按住|盯住|瞄向|扫过|凑近|划亮|探出|缩回|垂着|压低|抬眼|掀开)"
)
ACTION_IDIOM_CLICHE_RE = re.compile(
    r"(?:踉踉跄跄|张牙舞爪|躲闪不及|翻江倒海|扑面而来|头皮发麻|密密麻麻|死一样|不假思索|化不开|滴溜溜)"
)
ZHE_ASPECT_RE = re.compile(r"着")
DE_PARTICLE_RE = re.compile(r"的")
COLLOQUIAL_PARTICLE_RE = re.compile(r"[啊呢吧嘛呗啥嗯哦唉呀哇哈]")
CLAUSE_SPLIT_RE = re.compile(r"[，。！？!?；：、]+")


def count_chinese_chars(text: str) -> int:
    return len(re.findall(r"[\u4e00-\u9fff]", text))


def compute_rhythm_signals(text: str) -> dict[str, Any]:
    body_lines = [ln.strip() for ln in text.splitlines() if ln.strip() and not ln.strip().startswith("#")]
    para_lens = [count_chinese_chars(p) for p in body_lines if count_chinese_chars(p) > 0]
    joined_body = "\n".join(body_lines)
    sentences = [s.strip() for s in re.split(r"[。！？!?]+", joined_body) if count_chinese_chars(s) > 0]
    sent_lens = [count_chinese_chars(s) for s in sentences]
    clauses = [c.strip() for c in CLAUSE_SPLIT_RE.split(joined_body) if count_chinese_chars(c) > 0]
    clause_lens = [count_chinese_chars(c) for c in clauses]

    short_para_ratio = round(sum(1 for n in para_lens if n <= 20) / len(para_lens), 3) if para_lens else 0.0
    short_sent_ratio = round(sum(1 for n in sent_lens if n <= 10) / len(sent_lens), 3) if sent_lens else 0.0
    para_stdev = round(statistics.pstdev(para_lens), 1) if len(para_lens) > 1 else 0.0
    sent_stdev = round(statistics.pstdev(sent_lens), 1) if len(sent_lens) > 1 else 0.0
    para_mean = sum(para_lens) / len(para_lens) if para_lens else 0.0
    para_cv = round(para_stdev / para_mean, 3) if para_mean > 0 else 0.0
    clause_mean = sum(clause_lens) / len(clause_lens) if clause_lens else 0.0
    clause_stdev = statistics.pstdev(clause_lens) if len(clause_lens) > 1 else 0.0
    clause_cv = round(clause_stdev / clause_mean, 3) if clause_mean > 0 else 0.0

    zh_total = sum(para_lens)
    per_10k = (10000.0 / zh_total) if zh_total else 0.0
    per_100 = (100.0 / zh_total) if zh_total else 0.0

    transition_hits: dict[str, int] = {}
    for pat in AI_TRANSITION_PATTERNS:
        matches = re.findall(pat, text)
        if matches:
            transition_hits[pat] = len(matches)

    return {
        "paragraph_count": len(para_lens),
        "short_paragraph_ratio": short_para_ratio,
        "paragraph_len_stdev": para_stdev,
        "paragraph_len_cv": para_cv,
        "sentence_count": len(sent_lens),
        "short_sentence_ratio": short_sent_ratio,
        "sentence_len_stdev": sent_stdev,
        "clause_count": len(clause_lens),
        "clause_len_mean": round(clause_mean, 2),
        "clause_len_cv": clause_cv,
        "micro_action_per_10k": round(len(MICRO_ACTION_RE.findall(joined_body)) * per_10k, 1),
        "action_idiom_per_10k": round(len(ACTION_IDIOM_CLICHE_RE.findall(joined_body)) * per_10k, 1),
        "zhe_aspect_per_10k": round(len(ZHE_ASPECT_RE.findall(joined_body)) * per_10k, 1),
        "colloquial_particles_per_10k": round(len(COLLOQUIAL_PARTICLE_RE.findall(joined_body)) * per_10k, 1),
        "de_per_100": round(len(DE_PARTICLE_RE.findall(joined_body)) * per_100, 2),
        "ai_transition_hits": transition_hits,
        "ai_transition_total": sum(transition_hits.values()),
    }


def check_manuscript_file(path: Path, min_chars: int = 1200) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    zh_chars = count_chinese_chars(text)
    total_chars = len(text.strip())
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]

    placeholders: list[str] = []
    for pat in PLACEHOLDER_PATTERNS:
        if re.search(pat, text):
            placeholders.append(pat)

    cliche_hits: dict[str, int] = {}
    for pat in AI_CLICHE_PATTERNS:
        matches = re.findall(pat, text)
        if matches:
            cliche_hits[pat] = len(matches)

    hard_errors: list[str] = []
    if zh_chars < min_chars:
        hard_errors.append(f"Chinese char count {zh_chars} is below minimum threshold {min_chars}.")
    if placeholders:
        hard_errors.append(f"Unresolved placeholders detected: {placeholders}")

    return {
        "file": str(path),
        "sha256": sha256_text(text),
        "chinese_chars": zh_chars,
        "total_chars": total_chars,
        "paragraph_count": len(paragraphs),
        "cliche_signals": cliche_hits,
        "rhythm_signals": compute_rhythm_signals(text),
        "hard_errors": hard_errors,
        "passed": len(hard_errors) == 0,
    }
