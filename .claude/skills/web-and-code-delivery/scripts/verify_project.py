"""Deterministic project verification script using Python stdlib only."""

import argparse
import fnmatch
import json
import os
import subprocess
from html.parser import HTMLParser
from pathlib import Path

SKIP_DIRS = {
    ".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build",
    "wp-admin", "wp-includes", "vendor", ".claude", ".gemini",
}
LEDGER_FILES = {"SPEC.md", "TASKS.md", "GLOSSARY.md", "WORKLOG.md"}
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


def load_verifyignore(root: Path) -> list[str]:
    """Load optional .verifyignore glob patterns from target root."""
    ignore_file = root / ".verifyignore"
    if not ignore_file.is_file():
        return []
    patterns: list[str] = []
    for raw in ignore_file.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if line and not line.startswith("#"):
            patterns.append(line.rstrip("/"))
    return patterns


def is_ignored(rel_path: Path, patterns: list[str]) -> bool:
    """Return True if relative POSIX path or any part matches .verifyignore."""
    posix = rel_path.as_posix()
    for pat in patterns:
        if fnmatch.fnmatch(posix, pat) or fnmatch.fnmatch(rel_path.name, pat):
            return True
        if any(fnmatch.fnmatch(part, pat) for part in rel_path.parts):
            return True
    return False


def check_files(scan_root: Path, base_root: Path, ignore_patterns: list[str]) -> tuple[list[str], int]:
    """Check for 0-byte files and invalid JSON/HTML files."""
    issues: list[str] = []
    checked = 0
    for root, dirs, files in os.walk(scan_root):
        root_path = Path(root)
        dirs[:] = [
            d for d in dirs
            if d not in SKIP_DIRS and not is_ignored((root_path / d).relative_to(base_root), ignore_patterns)
        ]
        for fname in files:
            fpath = root_path / fname
            if is_ignored(fpath.relative_to(base_root), ignore_patterns):
                continue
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


def check_subagent_ledgers(target: Path) -> list[str]:
    """Fail if any root ledger file was modified in working tree or staging."""
    issues: list[str] = []
    for cmd in (["git", "-C", str(target), "diff", "--name-only"], ["git", "-C", str(target), "diff", "--cached", "--name-only"]):
        try:
            res = subprocess.run(cmd, capture_output=True, text=True, check=False)
        except OSError:
            continue
        if res.returncode != 0:
            continue
        for line in res.stdout.splitlines():
            p = line.strip()
            if Path(p).name in LEDGER_FILES:
                issues.append(f"Subagent modified protected ledger: {p}")
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Deterministic project verification.")
    parser.add_argument("target", nargs="?", default=".", help="Target directory to verify.")
    parser.add_argument("--scope", default="", help="Optional relative subpath within target to scan.")
    parser.add_argument("--subagent-check", action="store_true", help="Fail if Worker subagent modified root ledgers.")
    args = parser.parse_args()

    target = Path(args.target).resolve()
    if not target.is_dir():
        print(f"ERROR: Target directory does not exist: {target}")
        return 1

    scan_root = (target / args.scope).resolve() if args.scope else target
    if not scan_root.is_dir():
        print(f"ERROR: Scope directory does not exist: {scan_root}")
        return 1

    issues = check_staged_env_files(target)
    if args.subagent_check:
        issues.extend(check_subagent_ledgers(target))
    ignore_patterns = load_verifyignore(target)
    file_issues, checked = check_files(scan_root, target, ignore_patterns)
    issues.extend(file_issues)

    if issues:
        print(f"FAILED ({len(issues)} issue(s) across {checked} file(s)):")
        for item in issues:
            print(f"  - {item}")
        return 1

    print(f"PASSED: Checked {checked} file(s) in {scan_root}; no staged .env, 0-byte, JSON, or HTML issues.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
