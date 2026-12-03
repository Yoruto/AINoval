"""M1a Chapter Production Loop Dynamic Workflow (run_workflow).

Executes:
  1. Story Architect chapter outline + mandatory outline review
  2. Novelist sequential 2-scene drafting + deterministic ainoval check
  3. Parallel independent multi-angle review (plot, literary, blind reader-review)
  4. Reviser targeted PATCH revision + unified diff + independent re-verification
"""

import difflib
import json
import os
import subprocess
from pathlib import Path

root = Path(WORKSPACES[0])
project_id = args.get("project_id", "m1a-trial-001")
chapter_id = args.get("chapter_id", "CH-0001")
pdir = root / "novels" / project_id
drafts_dir = pdir / "runtime" / "drafts"
reviews_dir = pdir / "reviews"
outlines_dir = pdir / "design" / "outlines"
drafts_dir.mkdir(parents=True, exist_ok=True)
reviews_dir.mkdir(parents=True, exist_ok=True)
outlines_dir.mkdir(parents=True, exist_ok=True)


def run_cli(cli_args: list[str]) -> dict:
    env = {**os.environ, "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"}
    proc = subprocess.run(
        ["py", "-3.12", "-m", "ainoval.cli", "--root", str(root), *cli_args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=env,
    )
    if proc.returncode not in (0, 2):
        raise RuntimeError(f"CLI failed ({proc.returncode}): {proc.stderr or proc.stdout}")
    return json.loads(proc.stdout)


def read_skill(rel: str) -> str:
    p = root / ".agents" / "skills" / rel
    return p.read_text(encoding="utf-8") if p.exists() else ""


# ---------------------------------------------------------------------------
# Phase 1: Chapter Outline + Mandatory Outline Review
# ---------------------------------------------------------------------------
phase("Phase 1: Chapter Planning & Mandatory Outline Review")

arch_ctx = run_cli(["context", "build", project_id, "--chapter", chapter_id, "--role", "story-architect"])
planning_skill = read_skill("chapter-planning/SKILL.md")

outline_schema = {
    "type": "object",
    "properties": {
        "chapter_title": {"type": "string"},
        "chapter_archetype": {
            "type": "string",
            "enum": [
                "slow_burn_setup",
                "dialogue_misdirection",
                "episodic_wander",
                "crosscut_escalation",
                "payoff_burst",
            ],
        },
        "arc_position": {
            "type": "string",
            "enum": ["setup", "build", "turn", "payoff", "cooldown"],
        },
        "expectation_ledger": {
            "type": "object",
            "properties": {
                "arc_thread": {"type": "string"},
                "entering_hook": {"type": "string"},
                "chapter_payoff": {"type": "string"},
                "ending_state": {"type": "string"},
            },
            "required": ["arc_thread", "entering_hook", "chapter_payoff", "ending_state"],
        },
        "structural_fingerprint": {
            "type": "object",
            "properties": {
                "opening_pattern": {"type": "string"},
                "conflict_engine": {"type": "string"},
                "ending_cut": {"type": "string"},
                "voice_devices": {"type": "array", "items": {"type": "string"}},
            },
            "required": ["opening_pattern", "conflict_engine", "ending_cut", "voice_devices"],
        },
        "scenes": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "scene_id": {"type": "string"},
                    "location_time": {"type": "string"},
                    "pov": {"type": "string"},
                    "intensity_level": {"type": "string", "enum": ["low", "medium", "high"]},
                    "entry_state": {"type": "string"},
                    "core_anchors": {"type": "array", "items": {"type": "string"}},
                    "slack_zone": {"type": "string"},
                    "exit_shift": {"type": "string"},
                    "target_chars": {"type": "integer"},
                },
                "required": [
                    "scene_id",
                    "location_time",
                    "pov",
                    "intensity_level",
                    "entry_state",
                    "core_anchors",
                    "slack_zone",
                    "exit_shift",
                    "target_chars",
                ],
            },
        },
    },
    "required": [
        "chapter_title",
        "chapter_archetype",
        "arc_position",
        "expectation_ledger",
        "structural_fingerprint",
        "scenes",
    ],
}

outline = await agent(
    f"你是 AINoval 故事策划（story-architect）。请严格按以下低分辨率弹性细纲方法与项目资料（含 structure_ledger 冷却表），为 {chapter_id} 设计 1-2 个连贯大场景的弹性细纲（总目标约 2600-3200 中文字，每场仅定 1-2 个核心锚点并显式留出 20%-30% 无任务留白带，避免逐帧 Beat 填表与单章强行闭环），调用 finish 返回 JSON。\n\n"
    f"【Skill 方法】\n{planning_skill}\n\n"
    f"【项目上下文】\n{json.dumps(arch_ctx, ensure_ascii=False, indent=2)}",
    schema=outline_schema,
    role="Story Architect (Outline)",
    model="inherit",
)
(outlines_dir / f"{chapter_id}_outline.json").write_text(
    json.dumps(outline, ensure_ascii=False, indent=2), encoding="utf-8"
)
log(
    f"Outline created: {outline['chapter_title']} "
    f"[{outline['chapter_archetype']}/{outline['arc_position']}] ({len(outline['scenes'])} scenes)"
)

outline_review_schema = {
    "type": "object",
    "properties": {
        "approved": {"type": "boolean"},
        "causality_ok": {"type": "boolean"},
        "low_resolution_ok": {"type": "boolean"},
        "slack_zone_ok": {"type": "boolean"},
        "structural_diversity_ok": {"type": "boolean"},
        "no_forced_closure_ok": {"type": "boolean"},
        "notes": {"type": "string"},
    },
    "required": [
        "approved",
        "causality_ok",
        "low_resolution_ok",
        "slack_zone_ok",
        "structural_diversity_ok",
        "no_forced_closure_ok",
        "notes",
    ],
}
outline_review = await agent(
    f"你是总编辑细纲审核员。请核查以下 {chapter_id} 细纲的因果链条、低分辨率弹性（未切碎成逐帧 Beat 填表）、20%-30% 无任务留白带、与近 5 章结构冷却表（structure_ledger）的差异度，以及是否存在单章强行闭环/卡点投喂，调用 finish 返回 JSON：\n"
    f"【结构冷却表】\n{arch_ctx.get('structure_ledger', '（暂无历史记录）')}\n\n"
    f"【待审细纲】\n{json.dumps(outline, ensure_ascii=False, indent=2)}",
    schema=outline_review_schema,
    role="Chief Editor (Outline Gate)",
    model="flash",
)
(outlines_dir / f"{chapter_id}_outline_review.json").write_text(
    json.dumps(outline_review, ensure_ascii=False, indent=2), encoding="utf-8"
)
log(f"Outline review approved={outline_review['approved']}: {outline_review['notes'][:80]}")


# ---------------------------------------------------------------------------
# Phase 2: Sequential Scene Drafting + Deterministic Validation
# ---------------------------------------------------------------------------
phase("Phase 2: Sequential Scene Drafting & Deterministic Check")

writing_skill = read_skill("scene-writing/SKILL.md")
anti_cliche_ref = read_skill("scene-writing/references/anti_ai_cliches.md")
novelist_ctx = run_cli(["context", "build", project_id, "--chapter", chapter_id, "--role", "novelist"])

scene_schema = {
    "type": "object",
    "properties": {
        "scene_text": {"type": "string"},
        "end_state_summary": {"type": "string"},
    },
    "required": ["scene_text", "end_state_summary"],
}

scene_outputs = []
prev_text = ""
prev_state = "开篇初始状态"

for idx, sc in enumerate(outline["scenes"], start=1):
    prompt = (
        f"你是 AINoval 主笔（novelist）。请创作《{outline['chapter_title']}》的第 {idx} 场正文（章型：{outline['chapter_archetype']}，目标约 {sc['target_chars']} 中文字，不少于 1100 中文字）。\n"
        f"严格要求：\n"
        f"- 落实本场 entry_state 与 core_anchors，并真实保留 slack_zone 中的松弛闲笔与生活毛边，不要把每个细节都写成高压伏笔。\n"
        f"- 动作、感官、潜台词对白驱动，严禁任何总结升华式结尾或“嘴角勾起一抹/眼中闪过一丝”等 AI 套话。\n"
        f"- 仅输出纯小说正文到 scene_text（不要输出场景标题、序号或解释说明）。\n\n"
        f"【写作技法】\n{writing_skill}\n\n"
        f"【反 AI 腔参考】\n{anti_cliche_ref}\n\n"
        f"【项目与文风】\n{novelist_ctx['vision']}\n{novelist_ctx['style_guide']}\n\n"
        f"【本场细纲】\n{json.dumps(sc, ensure_ascii=False, indent=2)}\n\n"
    )
    if prev_text:
        prompt += f"【上一场结尾与承接状态】\n状态：{prev_state}\n上场末段：\n{prev_text[-500:]}\n请自然无缝承接，不要重复交代已有环境。"

    sc_res = await agent(
        prompt,
        schema=scene_schema,
        role=f"Novelist (Scene {idx})",
        model="inherit",
    )
    scene_outputs.append(sc_res)
    prev_text = sc_res["scene_text"].strip()
    prev_state = sc_res["end_state_summary"]
    log(f"Scene {idx} drafted: {len(prev_text)} chars")

v1_md = f"# 第一章 {outline['chapter_title']}\n\n" + "\n\n".join(
    s["scene_text"].strip() for s in scene_outputs
) + "\n"
v1_path = drafts_dir / f"{chapter_id}_v1.md"
v1_path.write_text(v1_md, encoding="utf-8")

v1_check = run_cli(["chapter", "check", str(v1_path), "--min-chars", "1500"])
v1_sha = v1_check["sha256"]
log(
    f"v1 deterministic check: passed={v1_check['passed']} zh_chars={v1_check['chinese_chars']} "
    f"cliche_signals={v1_check['cliche_signals']} sha={v1_sha[:12]}"
)


# ---------------------------------------------------------------------------
# Phase 3: Parallel Independent Multi-Angle Review (with Blind Reader Isolation)
# ---------------------------------------------------------------------------
phase("Phase 3: Parallel Independent Multi-Angle Review")

review_skill = read_skill("manuscript-review/SKILL.md")
blind_ctx = run_cli(
    ["context", "build", project_id, "--chapter", chapter_id, "--role", "reader-review", "--draft", str(v1_path)]
)

review_schema = {
    "type": "object",
    "properties": {
        "angle": {"type": "string"},
        "verdict": {"type": "string"},
        "summary": {"type": "string"},
        "issues": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "issue_id": {"type": "string"},
                    "severity": {"type": "string"},
                    "quote": {"type": "string"},
                    "impact": {"type": "string"},
                    "suggestion": {"type": "string"},
                },
                "required": ["issue_id", "severity", "quote", "impact", "suggestion"],
            },
        },
    },
    "required": ["angle", "verdict", "summary", "issues"],
}

review_specs = [
    (
        "plot-review",
        "flash",
        f"你是独立剧情审稿（plot-review）。请对照细纲与正文检查因果链、冲突摩擦、节奏与章末钩子，至少指出 1-2 条可实质提升的具体问题（含原文摘录 quote），调用 finish 返回 JSON。\n\n"
        f"【审稿规范】\n{review_skill}\n\n【细纲】\n{json.dumps(outline, ensure_ascii=False)}\n\n【待审正文 v1】\n{v1_md}",
    ),
    (
        "literary-review",
        "inherit",
        f"你是独立文学审稿（literary-review）。请严苛检查语言质感、动作画面、对白潜台词与潜在 AI 腔/冗余句，至少指出 2 条可精准手术修改的具体问题（含原文摘录 quote），调用 finish 返回 JSON。\n\n"
        f"【审稿规范】\n{review_skill}\n\n【反 AI 腔参考】\n{anti_cliche_ref}\n\n【待审正文 v1】\n{v1_md}",
    ),
    (
        "reader-review",
        "flash",
        f"你是盲审普通读者（reader-review）。你看不到任何大纲与设定，请仅凭阅读以下正文真实反馈代入感、理解阻碍、情绪张力与追读欲，如有阅读卡顿请摘录原句 quote，调用 finish 返回 JSON。\n\n"
        f"【正文】\n{blind_ctx['target_chapter_text']}",
    ),
]


async def run_review(spec):
    angle, model_tier, prompt = spec
    try:
        res = await agent(
            prompt,
            schema=review_schema,
            role=f"Independent Critic ({angle})",
            model=model_tier,
        )
        record = {
            "chapter_id": chapter_id,
            "draft_version": "v1",
            "input_sha256": v1_sha,
            "angle": angle,
            "model_tier": model_tier,
            "isolation_mode": "blind_reader_text_only" if angle == "reader-review" else "read_only_snapshot",
            "report": res,
        }
        (reviews_dir / f"{chapter_id}_v1_{angle}.json").write_text(
            json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        log(f"Review {angle}: verdict={res['verdict']} issues={len(res['issues'])}")
        return {"angle": angle, "ok": True, "record": record}
    except Exception as exc:
        err = {"angle": angle, "ok": False, "error": str(exc)}
        (reviews_dir / f"{chapter_id}_v1_{angle}.error.json").write_text(
            json.dumps(err, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        log(f"Review {angle} FAILED: {exc}")
        return err


review_results = await parallel(review_specs, run_review)


# ---------------------------------------------------------------------------
# Phase 4: Targeted PATCH Revision (Reviser) + Diff + Independent Re-Verify
# ---------------------------------------------------------------------------
phase("Phase 4: Targeted PATCH Revision & Independent Re-Verification")

revision_skill = read_skill("manuscript-revision/SKILL.md")
all_issues = []
for rr in review_results:
    if rr.get("ok"):
        for iss in rr["record"]["report"]["issues"]:
            all_issues.append({"from": rr["angle"], **iss})

selected_issues = all_issues[:6]

reviser_schema = {
    "type": "object",
    "properties": {
        "revised_markdown": {"type": "string"},
        "patch_notes": {
            "type": "array",
            "items": {"type": "string"},
        },
    },
    "required": ["revised_markdown", "patch_notes"],
}

rev_res = await agent(
    f"你是 AINoval 定向修订师（reviser）。请按修订规范执行双通道修订：\n"
    f"1) 精准修复以下裁决采纳的审稿问题；\n"
    f"2) 对文中仍偏精装书面、逐帧动作过密或 AI 过渡词集中的段落执行“带事实锁的白描脱水”（严禁改变任何剧情事实、数字与伏笔），对齐项目 Voice DNA。\n"
    f"返回完整修订后正文 revised_markdown 与逐条修改说明 patch_notes。\n\n"
    f"【修订规范】\n{revision_skill}\n\n"
    f"【项目文风与 Voice DNA】\n{novelist_ctx['style_guide']}\n\n"
    f"【采纳问题清单】\n{json.dumps(selected_issues, ensure_ascii=False, indent=2)}\n\n"
    f"【原稿 v1】\n{v1_md}",
    schema=reviser_schema,
    role="Reviser (PATCH + Plainspoken De-AI)",
    model="inherit",
)

v2_md = rev_res["revised_markdown"].strip() + "\n"
v2_path = drafts_dir / f"{chapter_id}_v2.md"
v2_path.write_text(v2_md, encoding="utf-8")

diff_text = "".join(
    difflib.unified_diff(
        v1_md.splitlines(keepends=True),
        v2_md.splitlines(keepends=True),
        fromfile=f"{chapter_id}_v1.md",
        tofile=f"{chapter_id}_v2.md",
    )
)
diff_path = drafts_dir / f"{chapter_id}_v1_to_v2.diff"
diff_path.write_text(diff_text, encoding="utf-8")

v2_check = run_cli(["chapter", "check", str(v2_path), "--min-chars", "1500"])
v2_sha = v2_check["sha256"]
log(
    f"v2 deterministic check: passed={v2_check['passed']} zh_chars={v2_check['chinese_chars']} "
    f"cliche_signals={v2_check['cliche_signals']} sha={v2_sha[:12]} changed={v1_sha != v2_sha}"
)

reverify_schema = {
    "type": "object",
    "properties": {
        "passed": {"type": "boolean"},
        "remaining_p0_p1": {"type": "integer"},
        "verification_notes": {"type": "string"},
    },
    "required": ["passed", "remaining_p0_p1", "verification_notes"],
}

reverify = await agent(
    f"你是独立复验审稿员。请对照修改清单与修订差异，核验新版本正文 v2（sha256={v2_sha[:12]}）是否已解决目标问题且无明显退化，调用 finish 返回 JSON。\n\n"
    f"【目标问题】\n{json.dumps(selected_issues, ensure_ascii=False, indent=2)}\n\n"
    f"【修订说明】\n{json.dumps(rev_res['patch_notes'], ensure_ascii=False, indent=2)}\n\n"
    f"【新版本正文 v2】\n{v2_md}",
    schema=reverify_schema,
    role="Independent Re-Verifier",
    model="flash",
)
reverify_record = {
    "chapter_id": chapter_id,
    "draft_version": "v2",
    "input_sha256": v2_sha,
    "previous_sha256": v1_sha,
    "patch_notes": rev_res["patch_notes"],
    "verification": reverify,
}
(reviews_dir / f"{chapter_id}_v2_reverify.json").write_text(
    json.dumps(reverify_record, ensure_ascii=False, indent=2), encoding="utf-8"
)
log(f"Re-verify passed={reverify['passed']} remaining_p0_p1={reverify['remaining_p0_p1']}")

summary = {
    "project_id": project_id,
    "chapter_id": chapter_id,
    "chapter_title": outline["chapter_title"],
    "v1_chars": v1_check["chinese_chars"],
    "v1_sha": v1_sha[:12],
    "v1_cliches": v1_check["cliche_signals"],
    "reviews_ok": sum(1 for r in review_results if r.get("ok")),
    "issues_found": len(all_issues),
    "v2_chars": v2_check["chinese_chars"],
    "v2_sha": v2_sha[:12],
    "v2_cliches": v2_check["cliche_signals"],
    "diff_lines": len(diff_text.splitlines()),
    "reverify_passed": reverify["passed"],
}
print(json.dumps(summary, ensure_ascii=False, indent=2))
