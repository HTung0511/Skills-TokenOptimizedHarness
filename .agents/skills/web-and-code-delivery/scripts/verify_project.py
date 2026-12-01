"""Deterministic project verification script using Python stdlib only."""

import json
import os
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build"}
VOID_HTML_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}


class BasicHTMLValidator(HTMLParser):
    """Lightweight HTML tag balance checker."""

    def __init__(self) -> None:
        super().__init__()
        self.stack: list[str] = []
        self.errors: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        if t not in VOID_HTML_TAGS:
            self.stack.append(t)

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t in VOID_HTML_TAGS:
            return
        if t not in self.stack:
            self.errors.append(f"Unexpected closing tag </{t}>")
            return
        while self.stack and self.stack[-1] != t:
            unclosed = self.stack.pop()
            self.errors.append(f"Unclosed tag <{unclosed}> before </{t}>")
        if self.stack and self.stack[-1] == t:
            self.stack.pop()


def check_staged_env_files(target: Path) -> list[str]:
    """Return any staged .env* files (excluding .env.example/.env.sample)."""
    try:
        res = subprocess.run(
            ["git", "-C", str(target), "diff", "--cached", "--name-only"],
            capture_output=True,
            text=True,
            check=False,
        )
    except OSError:
        return []
    if res.returncode != 0:
        return []
    issues: list[str] = []
    for line in res.stdout.splitlines():
        name = Path(line.strip()).name
        if name.startswith(".env") and name not in {".env.example", ".env.sample", ".env.template"}:
            issues.append(f"Staged secret file detected: {line.strip()}")
    return issues


def check_files(target: Path) -> tuple[list[str], int]:
    """Check for 0-byte files and invalid JSON/HTML files."""
    issues: list[str] = []
    checked = 0
    for root, dirs, files in os.walk(target):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for fname in files:
            fpath = Path(root) / fname
            checked += 1
            try:
                size = fpath.stat().st_size
            except OSError as exc:
                issues.append(f"Cannot stat {fpath}: {exc}")
                continue
            if size == 0:
                issues.append(f"Empty file (0 bytes): {fpath}")
                continue

            suffix = fpath.suffix.lower()
            if suffix == ".json":
                try:
                    json.loads(fpath.read_text(encoding="utf-8"))
                except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                    issues.append(f"Invalid JSON in {fpath}: {exc}")
            elif suffix in {".html", ".htm"}:
                try:
                    content = fpath.read_text(encoding="utf-8")
                    parser = BasicHTMLValidator()
                    parser.feed(content)
                    parser.close()
                    if parser.errors:
                        issues.append(f"HTML syntax issue in {fpath}: {parser.errors[0]}")
                except (UnicodeDecodeError, Exception) as exc:
                    issues.append(f"Invalid HTML in {fpath}: {exc}")
    return issues, checked


def main() -> int:
    target = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    if not target.is_dir():
        print(f"ERROR: Target directory does not exist: {target}")
        return 1

    issues = check_staged_env_files(target)
    file_issues, checked = check_files(target)
    issues.extend(file_issues)

    if issues:
        print(f"FAILED ({len(issues)} issue(s) across {checked} file(s)):")
        for item in issues:
            print(f"  - {item}")
        return 1

    print(f"PASSED: Checked {checked} file(s) in {target}; no staged .env, 0-byte, JSON, or HTML issues.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
