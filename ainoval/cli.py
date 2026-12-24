"""Unified ainoval CLI entry point (M1a skeleton)."""

from __future__ import annotations

import argparse
import json
import platform
import sqlite3
import sys
from pathlib import Path

from ainoval import __version__
from ainoval.config import summarize_config
from ainoval.context import build_role_context, prepare_chapter_contract
from ainoval.project import ProjectError, get_project_status, init_project
from ainoval.validation import check_manuscript_file
from ainoval.zhuque import ZhuqueError, detect_zhuque_file


def _print_json(data: object) -> None:
    print(json.dumps(data, ensure_ascii=False, indent=2))


def cmd_doctor(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    fts5_ok = False
    try:
        con = sqlite3.connect(":memory:")
        con.execute("CREATE VIRTUAL TABLE _t USING fts5(body)")
        con.close()
        fts5_ok = True
    except sqlite3.Error:
        fts5_ok = False

    report = {
        "ainoval_version": __version__,
        "python_version": sys.version.split()[0],
        "platform": platform.platform(),
        "workspace_root": str(root),
        "agents_md_exists": (root / "AGENTS.md").exists(),
        "hooks_json_exists": (root / ".agents" / "hooks.json").exists(),
        "sqlite_version": sqlite3.sqlite_version,
        "sqlite_fts5": fts5_ok,
        "trust_model": "D06-F01 trusted-workspace cooperative guardrails",
        "ok": (root / "AGENTS.md").exists() and fts5_ok,
    }
    _print_json(report)
    return 0 if report["ok"] else 1


def cmd_project_init(args: argparse.Namespace) -> int:
    res = init_project(
        root=Path(args.root).resolve(),
        project_id=args.project_id,
        title=args.title,
        template=args.template,
        premise=args.premise,
    )
    _print_json(res)
    return 0


def cmd_project_status(args: argparse.Namespace) -> int:
    res = get_project_status(Path(args.root).resolve(), args.project_id)
    _print_json(res)
    return 0


def cmd_chapter_prepare(args: argparse.Namespace) -> int:
    res = prepare_chapter_contract(
        root=Path(args.root).resolve(),
        project_id=args.project_id,
        chapter_id=args.chapter_id,
        tier=args.tier,
        goal=args.goal,
        scene_count=args.scenes,
        archetype=args.archetype,
        arc_position=args.arc_position,
    )
    _print_json(res)
    return 0


def cmd_config_show(args: argparse.Namespace) -> int:
    cfg_path = Path(args.config).resolve() if args.config else None
    try:
        res = summarize_config(root=Path(args.root).resolve(), config_path=cfg_path)
    except (FileNotFoundError, ValueError) as exc:
        _print_json({"error": str(exc)})
        return 2
    _print_json(res)
    return 0


def cmd_chapter_check(args: argparse.Namespace) -> int:
    target = Path(args.file).resolve()
    res = check_manuscript_file(target, min_chars=args.min_chars)
    if args.zhuque:
        kf = Path(args.key_file).resolve() if args.key_file else None
        cfg_path = Path(args.config).resolve() if args.config else None
        res["zhuque_advisory"] = detect_zhuque_file(
            target,
            key_file=kf,
            is_merge=False if args.no_merge else None,
            strip_heading=False if args.keep_heading else None,
            root=Path(args.root).resolve(),
            config_path=cfg_path,
        )
    _print_json(res)
    return 0 if res["passed"] else 2


def cmd_chapter_zhuque(args: argparse.Namespace) -> int:
    target = Path(args.file).resolve()
    kf = Path(args.key_file).resolve() if args.key_file else None
    cfg_path = Path(args.config).resolve() if args.config else None
    res = detect_zhuque_file(
        target,
        key_file=kf,
        is_merge=False if args.no_merge else None,
        strip_heading=False if args.keep_heading else None,
        root=Path(args.root).resolve(),
        config_path=cfg_path,
    )
    _print_json(res)
    return 0


def cmd_context_build(args: argparse.Namespace) -> int:
    draft = Path(args.draft).resolve() if args.draft else None
    res = build_role_context(
        root=Path(args.root).resolve(),
        project_id=args.project_id,
        chapter_id=args.chapter_id,
        role=args.role,
        draft_path=draft,
    )
    _print_json(res)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="ainoval", description="AINoval deterministic CLI")
    parser.add_argument("--root", default=".", help="Workspace root directory")
    sub = parser.add_subparsers(dest="group", required=True)

    p_doc = sub.add_parser("doctor", help="Inspect environment and workspace readiness")
    p_doc.set_defaults(func=cmd_doctor)

    p_cfg = sub.add_parser("config", help="Inspect local project configuration (secrets redacted)")
    cfg_sub = p_cfg.add_subparsers(dest="action", required=True)
    p_cfg_show = cfg_sub.add_parser("show", help="Show resolved config without exposing secret values")
    p_cfg_show.add_argument("--config", default=None, help="Optional explicit YAML config path")
    p_cfg_show.set_defaults(func=cmd_config_show)

    p_proj = sub.add_parser("project", help="Project lifecycle commands")
    proj_sub = p_proj.add_subparsers(dest="action", required=True)
    p_init = proj_sub.add_parser("init", help="Initialize a new isolated novel project")
    p_init.add_argument("project_id")
    p_init.add_argument("--title", required=True)
    p_init.add_argument("--template", default="web-novel")
    p_init.add_argument("--premise", default="")
    p_init.set_defaults(func=cmd_project_init)

    p_stat = proj_sub.add_parser("status", help="Show project status")
    p_stat.add_argument("project_id")
    p_stat.set_defaults(func=cmd_project_status)

    p_chap = sub.add_parser("chapter", help="Chapter contract and validation commands")
    chap_sub = p_chap.add_subparsers(dest="action", required=True)
    p_prep = chap_sub.add_parser("prepare", help="Create a lightweight chapter contract")
    p_prep.add_argument("project_id")
    p_prep.add_argument("chapter_id")
    p_prep.add_argument("--tier", default="A")
    p_prep.add_argument("--goal", default="")
    p_prep.add_argument("--scenes", type=int, default=2)
    p_prep.add_argument("--archetype", default="auto", help="Volume chapter archetype for structural rotation")
    p_prep.add_argument("--arc-position", default="setup", help="Position within 3-5 chapter mini-arc")
    p_prep.set_defaults(func=cmd_chapter_prepare)

    p_chk = chap_sub.add_parser("check", help="Run deterministic manuscript checks")
    p_chk.add_argument("file")
    p_chk.add_argument("--min-chars", type=int, default=1200)
    p_chk.add_argument("--zhuque", action="store_true", help="Include optional Tencent Zhuque advisory check")
    p_chk.add_argument("--config", default=None, help="Optional local YAML config file path")
    p_chk.add_argument("--key-file", default=None, help="Optional local file containing Zhuque sk-... key")
    p_chk.add_argument("--no-merge", action="store_true", help="Disable paragraph merging in Zhuque API")
    p_chk.add_argument("--keep-heading", action="store_true", help="Keep leading Markdown '#' heading")
    p_chk.set_defaults(func=cmd_chapter_check)

    p_zq = chap_sub.add_parser("zhuque", help="Run optional Tencent Zhuque advisory text check")
    p_zq.add_argument("file")
    p_zq.add_argument("--config", default=None, help="Optional local YAML config file path")
    p_zq.add_argument("--key-file", default=None, help="Optional local file containing Zhuque sk-... key")
    p_zq.add_argument("--no-merge", action="store_true", help="Disable paragraph merging in Zhuque API")
    p_zq.add_argument("--keep-heading", action="store_true", help="Keep leading Markdown '#' heading")
    p_zq.set_defaults(func=cmd_chapter_zhuque)

    p_ctx = sub.add_parser("context", help="Role-scoped context assembly")
    ctx_sub = p_ctx.add_subparsers(dest="action", required=True)
    p_bld = ctx_sub.add_parser("build", help="Build context package for a role")
    p_bld.add_argument("project_id")
    p_bld.add_argument("--chapter", dest="chapter_id", required=True)
    p_bld.add_argument("--role", required=True)
    p_bld.add_argument("--draft", default=None)
    p_bld.set_defaults(func=cmd_context_build)

    return parser


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except (ProjectError, ZhuqueError) as exc:
        _print_json({"error": str(exc)})
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
