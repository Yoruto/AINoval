"""Local project configuration loader for AINoval.

Committed template lives at ``config/ainoval.example.yaml``.
User-specific secrets live in gitignored ``config/ainoval.local.yaml`` (or ``config/ainoval.yaml``)
or environment variables; secrets are never printed in config summaries.
"""

from __future__ import annotations

import os
from copy import deepcopy
from pathlib import Path
from typing import Any

import yaml

DEFAULT_ZHUQUE_ENDPOINT = "https://ai-gateway.edgeone.link/v1/providers/zhuque-text/classify"

DEFAULT_CONFIG: dict[str, Any] = {
    "schema_version": "0.1.0",
    "zhuque": {
        "endpoint": DEFAULT_ZHUQUE_ENDPOINT,
        "api_key": "",
        "key_file": "",
        "is_merge": True,
        "strip_heading": True,
        "timeout": 30,
    },
}


def resolve_config_path(root: Path | None = None, config_path: Path | None = None) -> Path | None:
    """Locate an explicit or default local configuration file if one exists."""
    if config_path is not None:
        return config_path

    env_cfg = os.environ.get("AINOVAL_CONFIG", "").strip()
    if env_cfg:
        return Path(env_cfg)

    base = root if root is not None else Path.cwd()
    for rel in ("config/ainoval.local.yaml", "config/ainoval.yaml"):
        candidate = base / rel
        if candidate.exists():
            return candidate
    return None


def _deep_merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    merged = deepcopy(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = _deep_merge(merged[key], value)
        elif value is not None:
            merged[key] = value
    return merged


def load_config(root: Path | None = None, config_path: Path | None = None) -> dict[str, Any]:
    """Load configuration defaults merged with a local YAML file if present."""
    cfg_file = resolve_config_path(root=root, config_path=config_path)
    if cfg_file is None:
        return deepcopy(DEFAULT_CONFIG)
    if not cfg_file.exists():
        raise FileNotFoundError(f"Config file not found: {cfg_file}")

    raw = yaml.safe_load(cfg_file.read_text(encoding="utf-8")) or {}
    if not isinstance(raw, dict):
        raise ValueError(f"Config file must contain a YAML mapping: {cfg_file}")
    return _deep_merge(DEFAULT_CONFIG, raw)


def get_zhuque_config(root: Path | None = None, config_path: Path | None = None) -> dict[str, Any]:
    """Return normalized Zhuque detection settings from defaults and local config."""
    cfg = load_config(root=root, config_path=config_path)
    zq = cfg.get("zhuque") or {}
    return {
        "endpoint": str(zq.get("endpoint") or DEFAULT_ZHUQUE_ENDPOINT).strip(),
        "api_key": str(zq.get("api_key") or "").strip(),
        "key_file": str(zq.get("key_file") or "").strip(),
        "is_merge": bool(zq.get("is_merge", True)),
        "strip_heading": bool(zq.get("strip_heading", True)),
        "timeout": int(zq.get("timeout", 30)),
    }


def summarize_config(root: Path | None = None, config_path: Path | None = None) -> dict[str, Any]:
    """Return a redacted config view safe for CLI display and logs."""
    cfg_file = resolve_config_path(root=root, config_path=config_path)
    cfg = load_config(root=root, config_path=config_path)
    zq = cfg.get("zhuque") or {}

    env_key = bool(os.environ.get("ZHUQUE_API_KEY", "").strip() or os.environ.get("EDGEONE_API_KEY", "").strip())
    env_key_file = os.environ.get("ZHUQUE_KEY_FILE", "").strip()
    cfg_key = bool(str(zq.get("api_key") or "").strip())
    cfg_key_file = str(zq.get("key_file") or "").strip()

    if env_key:
        key_source = "env"
    elif env_key_file:
        key_source = "env_key_file"
    elif cfg_key:
        key_source = "config_api_key"
    elif cfg_key_file:
        key_source = "config_key_file"
    else:
        key_source = "none"

    return {
        "schema_version": cfg.get("schema_version", "0.1.0"),
        "config_file": str(cfg_file) if cfg_file and cfg_file.exists() else None,
        "example_template": str((root or Path.cwd()) / "config" / "ainoval.example.yaml"),
        "zhuque": {
            "endpoint": str(zq.get("endpoint") or DEFAULT_ZHUQUE_ENDPOINT).strip(),
            "api_key_configured": key_source != "none",
            "api_key_source": key_source,
            "is_merge": bool(zq.get("is_merge", True)),
            "strip_heading": bool(zq.get("strip_heading", True)),
            "timeout": int(zq.get("timeout", 30)),
        },
    }
