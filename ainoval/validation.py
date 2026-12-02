"""Deterministic manuscript & contract checks (M1a)."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from ainoval.project import sha256_text

# Observable surface signals only (per D04/03: signals assist review, never auto-ban or replace literary judgment)
AI_CLICHE_PATTERNS = [
    r"嘴角勾起一抹",
    r"眼中闪过一丝不易察觉",
    r"深吸一口气.*?明白",
    r"未来的路还很长",
    r"命运的齿轮开始转动",
    r"空气仿佛凝固了",
    r"不知过了多久",
]

PLACEHOLDER_PATTERNS = [
    r"TODO",
    r"待补全",
    r"\[此处省略",
    r"TBD",
]


def count_chinese_chars(text: str) -> int:
    return len(re.findall(r"[\u4e00-\u9fff]", text))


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
        "hard_errors": hard_errors,
        "passed": len(hard_errors) == 0,
    }
