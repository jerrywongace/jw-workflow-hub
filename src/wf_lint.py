"""Linter for Dify YAML DSL and n8n JSON workflow templates."""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass
from pathlib import Path


SECRET_RE = re.compile(
    r"(sk-[A-Za-z0-9]{16,}|gh[pousr]_[A-Za-z0-9]{20,}|xox[baprs]-[A-Za-z0-9-]{10,}|Bearer\s+[A-Za-z0-9._-]{20,})"
)


@dataclass(frozen=True)
class LintResult:
    file_path: str
    passed: bool
    errors: list[str]


def lint_dify_yaml(path: Path) -> LintResult:
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []

    if "kind: app" not in text:
        errors.append("missing `kind: app`")
    if "version:" not in text:
        errors.append("missing `version:`")
    if "workflow:" not in text:
        errors.append("missing `workflow:` block")
    name_match = re.search(r"^\s*name:\s*([A-Za-z0-9_-]+)", text, re.MULTILINE)
    if not name_match:
        errors.append("missing `app.name`")
    elif not name_match.group(1).startswith("jw_"):
        errors.append(f"workflow name `{name_match.group(1)}` must start with `jw_`")

    if SECRET_RE.search(text):
        errors.append("potential hardcoded secret detected")

    return LintResult(file_path=path.as_posix(), passed=len(errors) == 0, errors=errors)


def lint_n8n_json(path: Path) -> LintResult:
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        return LintResult(file_path=path.as_posix(), passed=False, errors=[f"invalid JSON: {exc.msg}"])

    name = str(data.get("name", ""))
    if not name.startswith("jw_"):
        errors.append(f"n8n workflow name `{name}` must start with `jw_`")
    if not isinstance(data.get("nodes"), list) or len(data["nodes"]) == 0:
        errors.append("`nodes` must be a non-empty list")
    if not isinstance(data.get("connections"), dict):
        errors.append("`connections` must be an object")
    if SECRET_RE.search(text):
        errors.append("potential hardcoded secret detected")

    return LintResult(file_path=path.as_posix(), passed=len(errors) == 0, errors=errors)


def lint_workspace(root: str | Path) -> list[LintResult]:
    base = Path(root)
    results: list[LintResult] = []
    for yml in sorted((base / "dify").glob("*.yml")):
        results.append(lint_dify_yaml(yml))
    for js in sorted((base / "n8n").glob("*.json")):
        results.append(lint_n8n_json(js))
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint Dify DSL and n8n workflow templates.")
    parser.add_argument("--root", default=".", help="Repository root containing dify/ and n8n/")
    args = parser.parse_args()

    results = lint_workspace(args.root)
    failed = [r for r in results if not r.passed]
    for r in results:
        status = "PASS" if r.passed else "FAIL"
        print(f"[{status}] {r.file_path}" + (f" -> {', '.join(r.errors)}" if r.errors else ""))

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
