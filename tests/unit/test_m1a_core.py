"""Unit tests for M1a core CLI, project init, context isolation, and manuscript checks."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from ainoval.cli import main
from ainoval.context import build_role_context, prepare_chapter_contract
from ainoval.project import ProjectError, get_project_status, init_project
from ainoval.validation import check_manuscript_file
from ainoval.zhuque import detect_zhuque_file, prepare_text_for_detection, resolve_api_key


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
    assert "clause_len_cv" in res_ok["rhythm_signals"]
    assert "micro_action_per_10k" in res_ok["rhythm_signals"]
    assert "action_idiom_per_10k" in res_ok["rhythm_signals"]
    assert "zhe_aspect_per_10k" in res_ok["rhythm_signals"]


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


def test_zhuque_client_mocked_and_heading_stripped(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    key_file = tmp_path / "key.txt"
    key_file.write_text("朱雀ai：sk-mock-test-123456\n", encoding="utf-8")
    assert resolve_api_key(key_file) == "sk-mock-test-123456"

    sample = tmp_path / "ch.md"
    sample.write_text("# 第一章 标题\n\n" + "这是一段用于单元测试的中文正文样本。" * 10, encoding="utf-8")
    assert not prepare_text_for_detection(sample.read_text(encoding="utf-8")).startswith("#")

    class _FakeResp:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def read(self) -> bytes:
            return json.dumps(
                {
                    "status": "success",
                    "softmax_confidence": 0.42,
                    "labels_ratio": {"0": 0.8, "1": 0.0, "2": 0.2},
                    "segment_labels": [{"text": "测试片段", "label": 0, "conf": 0.35}],
                }
            ).encode("utf-8")

    monkeypatch.setattr("urllib.request.urlopen", lambda req, timeout=30: _FakeResp())
    res = detect_zhuque_file(sample, key_file=key_file)
    assert res["advisory_only"] is True
    assert res["human_ratio"] == 0.8
    assert res["ai_ratio"] == 0.0
    assert res["segments"][0]["label"] == "human"


def test_structure_ledger_and_low_res_chapter_contract(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    init_project(tmp_path, "struct-001", title="结构轮换测试")
    ledger_path = tmp_path / "novels" / "struct-001" / "design" / "outlines" / "structure_ledger.yaml"
    assert ledger_path.exists()
    ledger_text = ledger_path.read_text(encoding="utf-8")
    assert "cooldown_window_chapters: 5" in ledger_text

    res = prepare_chapter_contract(
        tmp_path,
        "struct-001",
        "CH-0001",
        archetype="slow_burn_setup",
        arc_position="setup",
        scene_count=2,
    )
    contract = res["contract"]
    assert contract["chapter_archetype"] == "slow_burn_setup"
    assert contract["arc_position"] == "setup"
    assert contract["structure_budget"]["slack_ratio_target"] == "20%-30%"
    assert "slack_zone" in contract["scenes"][0]
    assert "core_anchors" in contract["scenes"][0]

    with pytest.raises(ProjectError, match="Invalid archetype"):
        prepare_chapter_contract(tmp_path, "struct-001", "CH-0002", archetype="invalid_mode")

    arch_ctx = build_role_context(tmp_path, "struct-001", "CH-0001", role="story-architect")
    critic_ctx = build_role_context(tmp_path, "struct-001", "CH-0001", role="critic")
    blind_ctx = build_role_context(tmp_path, "struct-001", "CH-0001", role="reader-review")
    assert "structure_ledger" in arch_ctx
    assert "structure_ledger" in critic_ctx
    assert "structure_ledger" not in blind_ctx

    rc = main(
        [
            "--root",
            str(tmp_path),
            "chapter",
            "prepare",
            "struct-001",
            "CH-0002",
            "--archetype",
            "dialogue_misdirection",
            "--arc-position",
            "build",
        ]
    )
    assert rc == 0
    cli_out = json.loads(capsys.readouterr().out)
    assert cli_out["contract"]["chapter_archetype"] == "dialogue_misdirection"
    assert cli_out["contract"]["arc_position"] == "build"


def test_local_config_zhuque_resolution_and_redacted_show(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.delenv("ZHUQUE_API_KEY", raising=False)
    monkeypatch.delenv("EDGEONE_API_KEY", raising=False)
    monkeypatch.delenv("ZHUQUE_KEY_FILE", raising=False)
    monkeypatch.delenv("AINOVAL_CONFIG", raising=False)

    cfg_dir = tmp_path / "config"
    cfg_dir.mkdir()
    local_cfg = cfg_dir / "ainoval.local.yaml"
    local_cfg.write_text(
        'schema_version: "0.1.0"\n'
        "zhuque:\n"
        '  endpoint: "https://example.invalid/zhuque"\n'
        '  api_key: "sk-local-cfg-secret-999"\n'
        "  is_merge: false\n"
        "  timeout: 15\n",
        encoding="utf-8",
    )

    assert resolve_api_key(root=tmp_path) == "sk-local-cfg-secret-999"

    rc = main(["--root", str(tmp_path), "config", "show"])
    assert rc == 0
    raw_out = capsys.readouterr().out
    assert "sk-local-cfg-secret-999" not in raw_out
    data = json.loads(raw_out)
    assert data["zhuque"]["api_key_configured"] is True
    assert data["zhuque"]["api_key_source"] == "config_api_key"
    assert data["zhuque"]["endpoint"] == "https://example.invalid/zhuque"
    assert data["zhuque"]["is_merge"] is False
    assert data["zhuque"]["timeout"] == 15

    # Env var still takes precedence over local YAML config.
    monkeypatch.setenv("ZHUQUE_API_KEY", "sk-env-override-111")
    assert resolve_api_key(root=tmp_path) == "sk-env-override-111"
