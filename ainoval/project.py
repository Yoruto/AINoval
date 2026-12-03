"""Project initialization, locking, and status inspection (M1-02)."""

from __future__ import annotations

import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

from ainoval import __version__

PROJECT_ID_RE = re.compile(r"^[a-z0-9][a-z0-9_-]{1,48}$")
VALID_TEMPLATES = {
    "blank",
    "web-novel",
    "light-novel",
    "short-story",
    "fan-fiction",
    "existing-novel",
    "custom",
}


class ProjectError(RuntimeError):
    """Raised on project lifecycle or path validation errors."""


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def validate_project_id(project_id: str) -> str:
    if not PROJECT_ID_RE.match(project_id):
        raise ProjectError(
            f"Invalid project_id '{project_id}'. Use lowercase letters, digits, '-' or '_' (2-49 chars)."
        )
    return project_id


def project_dir(root: Path, project_id: str) -> Path:
    pid = validate_project_id(project_id)
    base = (root / "novels").resolve()
    target = (base / pid).resolve()
    try:
        target.relative_to(base)
    except ValueError as exc:
        raise ProjectError(f"Path traversal detected for project_id: {project_id}") from exc
    return target


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def init_project(
    root: Path,
    project_id: str,
    title: str,
    template: str = "web-novel",
    premise: str = "",
) -> dict[str, Any]:
    pid = validate_project_id(project_id)
    if template not in VALID_TEMPLATES:
        raise ProjectError(f"Unsupported template '{template}'. Choose from: {sorted(VALID_TEMPLATES)}")

    pdir = project_dir(root, pid)
    if pdir.exists():
        raise ProjectError(f"Project '{pid}' already exists at {pdir}; duplicate init refused.")

    subdirs = [
        "design/world",
        "design/characters",
        "design/outlines",
        "style",
        "manuscript/volume-001",
        "canon/events",
        "canon/states",
        "memory/summaries",
        "memory/indexes",
        "reviews",
        "feedback",
        "runtime/drafts",
        "runtime/tasks",
        "runtime/checkpoints",
    ]
    for sub in subdirs:
        (pdir / sub).mkdir(parents=True, exist_ok=True)

    now = utc_now_iso()
    profile = {
        "project_id": pid,
        "title": title,
        "schema_version": "0.1.0",
        "template": template,
        "language": "zh-CN",
        "lifecycle": "LC02_INITIATION",
        "runtime": "IDLE",
        "publication": "UNPUBLISHED",
        "completion": "IN_PROGRESS",
        "mode": "collaborative",
        "archive_policy": "AP02",
        "upgrade_policy": "UP02",
        "created_at": now,
        "updated_at": now,
    }
    (pdir / "project.yaml").write_text(
        yaml.safe_dump(profile, allow_unicode=True, sort_keys=False),
        encoding="utf-8",
    )

    skills_dir = root / ".agents" / "skills"
    skill_hashes: dict[str, str] = {}
    if skills_dir.exists():
        for skill_md in sorted(skills_dir.glob("*/SKILL.md")):
            skill_hashes[skill_md.parent.name] = sha256_text(skill_md.read_text(encoding="utf-8"))

    lock_data = {
        "framework_version": __version__,
        "schema_version": "0.1.0",
        "capability_release": "workspace-dev",
        "locked_at": now,
        "skills": skill_hashes,
    }
    (pdir / "resources.lock.json").write_text(
        json.dumps(lock_data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    vision_md = (
        f"# {title}\n\n"
        f"- **Project ID**: `{pid}`\n"
        f"- **Template**: `{template}`\n"
        f"- **Core Premise**: {premise or '待定'}\n"
    )
    (pdir / "design" / "vision.md").write_text(vision_md, encoding="utf-8")
    (pdir / "design" / "constraints.md").write_text(
        "# 作者强制约束\n\n- 保持中文自然叙事质感，避免总结升华式 AI 腔。\n",
        encoding="utf-8",
    )
    (pdir / "style" / "guide.md").write_text(
        "# 项目文风指南\n\n"
        "## 叙事原则\n"
        "- 贴身有限视角、白描动词先行、对白有潜台词与口语毛边、严禁逐帧微动作说明书与 AI 过渡词堆砌。\n\n"
        "## Voice DNA（真人风格锚点，Few-Shot）\n"
        "> 在下方粘贴 2–3 段（约 300–500 字）作者认可的真实人类文风范例，主笔与修订师将优先对齐其句式长短、断句癖好与口语比例。\n\n"
        "### 锚点样本 1（待作者替换/补充）\n"
        "（此处放入您最偏好的目标语感片段）\n",
        encoding="utf-8",
    )
    structure_ledger = {
        "cooldown_window_chapters": 5,
        "rules": {
            "no_consecutive_archetype": True,
            "cooldown_fields": ["opening_pattern", "conflict_engine", "ending_cut", "voice_devices"],
            "default_slack_ratio_target": "20%-30%",
        },
        "recent_chapters": [],
    }
    (pdir / "design" / "outlines" / "structure_ledger.yaml").write_text(
        yaml.safe_dump(structure_ledger, allow_unicode=True, sort_keys=False),
        encoding="utf-8",
    )

    return {"project_id": pid, "path": str(pdir), "profile": profile, "resources_lock": lock_data}


def get_project_status(root: Path, project_id: str) -> dict[str, Any]:
    pdir = project_dir(root, project_id)
    profile_path = pdir / "project.yaml"
    if not profile_path.exists():
        raise ProjectError(f"Project '{project_id}' not found.")

    profile = yaml.safe_load(profile_path.read_text(encoding="utf-8")) or {}
    drafts = sorted(p.name for p in (pdir / "runtime" / "drafts").glob("*.md"))
    manuscripts = sorted(str(p.relative_to(pdir)).replace("\\", "/") for p in (pdir / "manuscript").rglob("*.md"))
    reviews = sorted(p.name for p in (pdir / "reviews").glob("*.json"))

    return {
        "project_id": profile.get("project_id", project_id),
        "title": profile.get("title", ""),
        "lifecycle": profile.get("lifecycle"),
        "runtime": profile.get("runtime"),
        "publication": profile.get("publication"),
        "completion": profile.get("completion"),
        "draft_count": len(drafts),
        "drafts": drafts,
        "manuscript_count": len(manuscripts),
        "manuscripts": manuscripts,
        "review_count": len(reviews),
    }
