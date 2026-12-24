"""Optional Tencent EdgeOne Zhuque AI text detection client (advisory signal only).

Per D01/D04: external AI-detector scores are strictly advisory reference signals
and never replace literary judgment or hard deterministic gates.
API keys are loaded only from environment variables or a local untracked key file.
"""

from __future__ import annotations

import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

from ainoval.config import DEFAULT_ZHUQUE_ENDPOINT, get_zhuque_config

KEY_PATTERN = re.compile(r"(sk-[A-Za-z0-9_\-]+)")
LABEL_NAMES = {
    0: "human",
    1: "ai",
    2: "suspect_ai",
}


class ZhuqueError(RuntimeError):
    """Raised when Zhuque API configuration or network call fails."""


def resolve_api_key(
    key_file: Path | None = None,
    *,
    root: Path | None = None,
    config_path: Path | None = None,
) -> str:
    """Resolve API key from explicit key_file, env vars, or local YAML config without logging secrets."""
    if key_file is not None:
        if not key_file.exists():
            raise ZhuqueError(f"Key file not found: {key_file}")
        raw = key_file.read_text(encoding="utf-8").strip()
        m = KEY_PATTERN.search(raw)
        if not m:
            raise ZhuqueError("No valid 'sk-...' key found in specified key file.")
        return m.group(1)

    for env_name in ("ZHUQUE_API_KEY", "EDGEONE_API_KEY"):
        val = os.environ.get(env_name, "").strip()
        if val:
            m = KEY_PATTERN.search(val)
            return m.group(1) if m else val

    env_file = os.environ.get("ZHUQUE_KEY_FILE", "").strip()
    if env_file:
        return resolve_api_key(Path(env_file))

    try:
        zq_cfg = get_zhuque_config(root=root, config_path=config_path)
    except (FileNotFoundError, ValueError) as exc:
        raise ZhuqueError(str(exc)) from exc

    cfg_key = zq_cfg["api_key"]
    if cfg_key:
        m = KEY_PATTERN.search(cfg_key)
        return m.group(1) if m else cfg_key

    cfg_key_file = zq_cfg["key_file"]
    if cfg_key_file:
        kp = Path(cfg_key_file)
        if not kp.is_absolute() and root is not None:
            kp = root / kp
        return resolve_api_key(kp)

    raise ZhuqueError(
        "Zhuque API key not configured. Set ZHUQUE_API_KEY / ZHUQUE_KEY_FILE, "
        "configure config/ainoval.local.yaml (see config/ainoval.example.yaml), "
        "or pass --key-file <path>."
    )


def prepare_text_for_detection(text: str, strip_heading: bool = True) -> str:
    if not strip_heading:
        return text.strip()
    lines = text.splitlines()
    while lines and (not lines[0].strip() or lines[0].lstrip().startswith("#")):
        lines.pop(0)
    return "\n".join(lines).strip()


def detect_zhuque_text(
    text: str,
    api_key: str,
    endpoint: str = DEFAULT_ZHUQUE_ENDPOINT,
    is_merge: bool = True,
    strip_heading: bool = True,
    timeout: int = 30,
) -> dict[str, Any]:
    cleaned = prepare_text_for_detection(text, strip_heading=strip_heading)
    if len(cleaned) < 50:
        raise ZhuqueError("Text too short for reliable Zhuque detection (minimum 50 chars).")

    payload = json.dumps({"text": cleaned, "is_merge": is_merge}, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        endpoint,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:300]
        raise ZhuqueError(f"Zhuque API HTTP {exc.code}: {detail}") from exc
    except Exception as exc:
        raise ZhuqueError(f"Zhuque API request failed: {exc}") from exc

    lr = raw.get("labels_ratio") or {}
    segments = []
    for idx, seg in enumerate(raw.get("segment_labels") or [], start=1):
        seg_text = seg.get("text", "")
        lbl = seg.get("label")
        segments.append(
            {
                "index": idx,
                "chars": len(seg_text),
                "label_code": lbl,
                "label": LABEL_NAMES.get(lbl, str(lbl)),
                "conf": seg.get("conf"),
                "preview": seg_text.strip().replace("\n", " ")[:36],
            }
        )

    return {
        "provider": "tencent-edgeone-zhuque",
        "advisory_only": True,
        "status": raw.get("status", "unknown"),
        "checked_chars": len(cleaned),
        "human_ratio": round(float(lr.get("0", 0.0)), 4),
        "suspect_ai_ratio": round(float(lr.get("2", 0.0)), 4),
        "ai_ratio": round(float(lr.get("1", 0.0)), 4),
        "softmax_confidence": raw.get("softmax_confidence"),
        "segments": segments,
    }


def detect_zhuque_file(
    path: Path,
    key_file: Path | None = None,
    is_merge: bool | None = None,
    strip_heading: bool | None = None,
    *,
    root: Path | None = None,
    config_path: Path | None = None,
) -> dict[str, Any]:
    try:
        zq_cfg = get_zhuque_config(root=root, config_path=config_path)
    except (FileNotFoundError, ValueError) as exc:
        raise ZhuqueError(str(exc)) from exc

    api_key = resolve_api_key(key_file=key_file, root=root, config_path=config_path)
    text = path.read_text(encoding="utf-8")
    res = detect_zhuque_text(
        text=text,
        api_key=api_key,
        endpoint=zq_cfg["endpoint"],
        is_merge=zq_cfg["is_merge"] if is_merge is None else is_merge,
        strip_heading=zq_cfg["strip_heading"] if strip_heading is None else strip_heading,
        timeout=zq_cfg["timeout"],
    )
    res["file"] = str(path)
    return res
