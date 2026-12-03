"""Chapter contract preparation and role-scoped context assembly (M1-04)."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

import yaml

from ainoval.project import ProjectError, project_dir, sha256_text, utc_now_iso

CHAPTER_ID_RE = re.compile(r"^CH-\d{4}$")
VALID_ROLES = {"chief-editor", "story-architect", "novelist", "critic", "reader-review", "reviser", "archivist"}
VALID_ARCHETYPES = {
    "auto",
    "slow_burn_setup",
    "dialogue_misdirection",
    "episodic_wander",
    "crosscut_escalation",
    "payoff_burst",
}
VALID_ARC_POSITIONS = {"setup", "build", "turn", "payoff", "cooldown"}


def validate_chapter_id(chapter_id: str) -> str:
    if not CHAPTER_ID_RE.match(chapter_id):
        raise ProjectError(f"Invalid chapter_id '{chapter_id}'. Expected format like 'CH-0001'.")
    return chapter_id


def prepare_chapter_contract(
    root: Path,
    project_id: str,
    chapter_id: str,
    tier: str = "A",
    goal: str = "",
    target_chars: str = "2500-3500",
    scene_count: int = 2,
    archetype: str = "auto",
    arc_position: str = "setup",
) -> dict[str, Any]:
    cid = validate_chapter_id(chapter_id)
    if tier not in {"S", "A", "B", "C"}:
        raise ProjectError(f"Invalid chapter tier '{tier}'. Must be S, A, B, or C.")
    if archetype not in VALID_ARCHETYPES:
        raise ProjectError(f"Invalid archetype '{archetype}'. Choose from: {sorted(VALID_ARCHETYPES)}")
    if arc_position not in VALID_ARC_POSITIONS:
        raise ProjectError(f"Invalid arc_position '{arc_position}'. Choose from: {sorted(VALID_ARC_POSITIONS)}")
    pdir = project_dir(root, project_id)
    if not (pdir / "project.yaml").exists():
        raise ProjectError(f"Project '{project_id}' not found.")

    clamped_scenes = max(1, min(scene_count, 4))
    scene_templates = [
        {
            "scene_id": f"{cid}-SC{idx:02d}",
            "intensity_level": "low" if idx == 1 else "medium",
            "entry_state": "待细纲补全（人物入场时正在处理的日常事或情绪）",
            "core_anchors": ["待细纲补全（仅限 1-2 个不可跳过转折锚点，严禁逐帧 Beat 填表）"],
            "slack_zone": "待细纲补全（显式保留 20%-30% 无任务留白带：闲笔/人情/不回收细节）",
            "exit_shift": "待细纲补全（状态变化与自然动作落点）",
        }
        for idx in range(1, clamped_scenes + 1)
    ]

    contract = {
        "chapter_id": cid,
        "project_id": project_id,
        "tier": tier,
        "chapter_archetype": archetype,
        "arc_position": arc_position,
        "goal": goal or "在 3-5 章小弧线内自然推进关系、氛围或信息差，避免单章强行闭环。",
        "target_chars": target_chars,
        "scale_type": "reference",
        "scene_granularity_hint": f"低分辨率弹性规划（默认 {clamped_scenes} 场，仅定入场状态、1-2 锚点、20%-30% 留白带与离场变化）",
        "structure_budget": {
            "slack_ratio_target": "20%-30%",
            "max_core_anchors_per_scene": 2,
            "allow_unclosed_threads": True,
            "respect_structure_cooldown": True,
        },
        "must_include": [],
        "forbidden": [
            "禁止把细纲切碎成逐帧填表式 Beat 或让所有物件在单章内全部回收",
            "禁止为单章闭环设计过度巧合的物理机械链或倒计时卡点投喂",
            "禁止在场景末尾强行哲理总结升华",
            "禁止跳过因果直接空降转折",
        ],
        "scenes": scene_templates,
        "created_at": utc_now_iso(),
    }

    out_path = pdir / "design" / "outlines" / f"{cid}_contract.yaml"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(yaml.safe_dump(contract, allow_unicode=True, sort_keys=False), encoding="utf-8")
    return {"contract_path": str(out_path), "contract": contract}


def build_role_context(
    root: Path,
    project_id: str,
    chapter_id: str,
    role: str,
    draft_path: Path | None = None,
) -> dict[str, Any]:
    """Assemble role-scoped context. reader-review strictly receives ONLY readable text."""
    cid = validate_chapter_id(chapter_id)
    if role not in VALID_ROLES:
        raise ProjectError(f"Unsupported role '{role}'. Choose from: {sorted(VALID_ROLES)}")

    pdir = project_dir(root, project_id)
    if not (pdir / "project.yaml").exists():
        raise ProjectError(f"Project '{project_id}' not found.")

    draft_text = ""
    draft_hash = ""
    if draft_path is not None and draft_path.exists():
        draft_text = draft_path.read_text(encoding="utf-8")
        draft_hash = sha256_text(draft_text)

    # D06-F02: Blind reader strictly isolated from outlines, hidden truths, and review hints.
    if role == "reader-review":
        published_prior: list[dict[str, str]] = []
        for mf in sorted((pdir / "manuscript").rglob("*.md")):
            published_prior.append({"file": mf.name, "text": mf.read_text(encoding="utf-8")})
        return {
            "project_id": project_id,
            "chapter_id": cid,
            "role": role,
            "isolation_mode": "blind_reader_text_only",
            "target_draft_sha256": draft_hash,
            "prior_manuscripts": published_prior,
            "target_chapter_text": draft_text,
        }

    def read_if_exists(rel: str) -> str:
        fp = pdir / rel
        return fp.read_text(encoding="utf-8") if fp.exists() else ""

    package: dict[str, Any] = {
        "project_id": project_id,
        "chapter_id": cid,
        "role": role,
        "vision": read_if_exists("design/vision.md"),
        "constraints": read_if_exists("design/constraints.md"),
        "style_guide": read_if_exists("style/guide.md"),
        "chapter_contract": read_if_exists(f"design/outlines/{cid}_contract.yaml"),
    }
    if draft_text:
        package["target_draft_sha256"] = draft_hash
        package["target_chapter_text"] = draft_text

    # Only story-architect and chief-editor see hidden truths when present
    if role in {"chief-editor", "story-architect"}:
        hidden = pdir / "canon" / "hidden_truths.json"
        if hidden.exists():
            package["hidden_truths"] = json.loads(hidden.read_text(encoding="utf-8"))

    # Rolling structural cooldown ledger visible to planning & review roles (strictly excluded from reader-review)
    if role in {"chief-editor", "story-architect", "critic"}:
        ledger_text = read_if_exists("design/outlines/structure_ledger.yaml")
        if ledger_text:
            package["structure_ledger"] = ledger_text

    return package
