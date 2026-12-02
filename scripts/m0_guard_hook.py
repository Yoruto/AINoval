import json
import os
import sys


PROTECTED_PREFIXES = (
    ".ainoval/",
    "capabilities/releases/",
)


def normalize_rel(path_str: str, cwd: str) -> str:
    if not path_str:
        return ""
    try:
        abs_p = os.path.abspath(path_str)
        abs_cwd = os.path.abspath(cwd) if cwd else os.getcwd()
        rel = os.path.relpath(abs_p, abs_cwd)
    except ValueError:
        rel = path_str
    rel = rel.replace("\\", "/")
    while rel.startswith("./"):
        rel = rel[2:]
    return rel


def main() -> None:
    raw = sys.stdin.read()
    try:
        payload = json.loads(raw) if raw.strip() else {}
    except json.JSONDecodeError:
        print(json.dumps({"decision": "allow"}))
        return

    tool_call = payload.get("toolCall") or {}
    tool_name = tool_call.get("name", "")
    args = tool_call.get("args") or {}
    cwd = payload.get("cwd") or ""

    if tool_name in ("write_file", "edit_file"):
        target = args.get("Path") or args.get("path") or ""
        rel = normalize_rel(target, cwd)
        for prefix in PROTECTED_PREFIXES:
            if rel.startswith(prefix) or f"/{prefix}" in f"/{rel}":
                print(
                    json.dumps(
                        {
                            "decision": "deny",
                            "reason": f"AINoval guardrail blocked direct {tool_name} to protected path: {rel}. Use ainoval CLI instead.",
                        },
                        ensure_ascii=False,
                    )
                )
                return

    print(json.dumps({"decision": "allow"}))


if __name__ == "__main__":
    main()
