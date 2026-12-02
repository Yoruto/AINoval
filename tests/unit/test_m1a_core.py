"""Unit tests for M1a core CLI, project init, context isolation, and manuscript checks."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from ainoval.cli import main
from ainoval.context import build_role_context, prepare_chapter_contract
from ainoval.project import ProjectError, get_project_status, init_project
from ainoval.validation import check_manuscript_file


def test_project_init_and_duplicate_rejected(tmp_path: Path) -> None:
    res = init_project(tmp_path, "demo-001", title="测试小说", premise="雨夜当铺")
    assert res["project_id"] == "demo-001"
    assert (tmp_path / "novels" / "demo-001" / "project.yaml").exists()
    assert (tmp_path / "novels" / "demo-001" / "resources.lock.json").exists()

    with pytest.raises(ProjectError, match="already exists"):
        init_project(tmp_path, "demo-001", title="覆盖尝试")

    status = get_project_status(tmp_path, "demo-001")
    assert status["lifecycle"] == "LC02_INITIATION"
    assert status["completion"] == "IN_PROGRESS"


def test_reader_review_context_strictly_isolated(tmp_path: Path) -> None:
    init_project(tmp_path, "demo-002", title="隔离测试")
    prepare_chapter_contract(tmp_path, "demo-002", "CH-0001", goal="秘密计划：主角是叛徒")
    pdir = tmp_path / "novels" / "demo-002"
    (pdir / "canon" / "hidden_truths.json").write_text(
        json.dumps({"secret": "TOP_SECRET_TRUTH"}), encoding="utf-8"
    )
    draft = pdir / "runtime" / "drafts" / "CH-0001_v1.md"
    draft.write_text("雨点砸在青石板上。", encoding="utf-8")

    blind_ctx = build_role_context(tmp_path, "demo-002", "CH-0001", role="reader-review", draft_path=draft)
    assert blind_ctx["isolation_mode"] == "blind_reader_text_only"
    assert "chapter_contract" not in blind_ctx
    assert "hidden_truths" not in blind_ctx
    assert "TOP_SECRET_TRUTH" not in json.dumps(blind_ctx, ensure_ascii=False)
    assert blind_ctx["target_chapter_text"] == "雨点砸在青石板上。"

    arch_ctx = build_role_context(tmp_path, "demo-002", "CH-0001", role="story-architect", draft_path=draft)
    assert arch_ctx["hidden_truths"]["secret"] == "TOP_SECRET_TRUTH"


def test_manuscript_check_signals_and_hard_errors(tmp_path: Path) -> None:
    short_file = tmp_path / "short.md"
    short_file.write_text("太短了 TODO 未完成", encoding="utf-8")
    res_bad = check_manuscript_file(short_file, min_chars=50)
    assert not res_bad["passed"]
    assert len(res_bad["hard_errors"]) == 2

    good_file = tmp_path / "good.md"
    good_file.write_text("青石板上的雨水顺着屋檐滴落。" * 30 + "\n\n嘴角勾起一抹冷笑。紧接着他骤然转身。", encoding="utf-8")
    res_ok = check_manuscript_file(good_file, min_chars=100)
    assert res_ok["passed"]
    assert res_ok["cliche_signals"]["嘴角勾起一抹"] == 1
    assert res_ok["rhythm_signals"]["ai_transition_total"] == 2


def test_project_init_includes_voice_dna_template(tmp_path: Path) -> None:
    init_project(tmp_path, "voice-001", title="风格锚点测试")
    guide = (tmp_path / "novels" / "voice-001" / "style" / "guide.md").read_text(encoding="utf-8")
    assert "Voice DNA" in guide


def test_cli_doctor_and_project_commands(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    (tmp_path / "AGENTS.md").write_text("# Test\n", encoding="utf-8")
    rc = main(["--root", str(tmp_path), "doctor"])
    assert rc == 0
    out = json.loads(capsys.readouterr().out)
    assert out["ok"] is True
    assert out["sqlite_fts5"] is True

    rc2 = main(["--root", str(tmp_path), "project", "init", "novel-a", "--title", "青铜当铺"])
    assert rc2 == 0
    rc3 = main(["--root", str(tmp_path), "project", "init", "novel-a", "--title", "重复"])
    assert rc3 == 2
