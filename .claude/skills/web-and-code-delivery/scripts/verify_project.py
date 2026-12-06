"""Deterministic project verification script using Python stdlib only."""

import argparse
import ast
import fnmatch
import json
import os
import re
import shutil
import subprocess
from html.parser import HTMLParser
from pathlib import Path

SKIP_DIRS = {
    ".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build",
    "wp-admin", "wp-includes", "vendor", ".claude", ".gemini",
}
LEDGER_FILES = {"SPEC.md", "TASKS.md", "GLOSSARY.md", "WORKLOG.md"}
SECRET_PATTERNS = [
    ("OpenAI/Stripe-style key", re.compile(r"sk-[A-Za-z0-9]{20,}")),
    ("GitHub PAT", re.compile(r"ghp_[A-Za-z0-9]{20,}")),
    ("Google API key", re.compile(r"AIza[0-9A-Za-z\-_]{35}")),
    ("AWS Access Key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("Private Key block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
]
LEFTOVER_PATTERNS = [
    ("Git conflict marker", re.compile(r"^(?:<{7}(?:\s|$)|={7}$|>{7}(?:\s|$))")),
    ("PHP debug call", re.compile(r"\b(?:var_dump|print_r)\s*\(")),
    ("JS debugger statement", re.compile(r"\bdebugger\b")),
]
TEXT_SKIP_EXTS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".avif", ".ico", ".zip", ".gz", ".pdf", ".woff", ".woff2"}


class BasicHTMLValidator(HTMLParser):
    """Lightweight HTML tag balance and local asset reference collector."""

    def __init__(self) -> None:
        super().__init__()
        self.stack: list[str] = []
        self.errors: list[str] = []
        self.asset_refs: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        if t not in {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}:
            self.stack.append(t)
        attr_map: dict[str, str] = {}
        for attr, val in attrs:
            key = attr.lower()
            if val is not None:
                attr_map[key] = val.strip()
            if key in {"src", "href"} and val:
                self.asset_refs.append(val.strip())
        if t == "img":
            src = attr_map.get("src", "")
            if src and not any(tok in src for tok in ("${", "{{", "<%", "{")):
                clean_src = src.split("?", 1)[0].split("#", 1)[0].lower()
                if clean_src.endswith((".jpg", ".jpeg", ".png", ".webp")):
                    if not (attr_map.get("width") and attr_map.get("height")):
                        self.errors.append(f"Raster <img> missing width/height: {src}")

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t in {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}:
            return
        if t not in self.stack:
            self.errors.append(f"Unexpected closing tag </{t}>")
            return
        while self.stack and self.stack[-1] != t:
            self.errors.append(f"Unclosed tag <{self.stack.pop()}> before </{t}>")
        if self.stack and self.stack[-1] == t:
            self.stack.pop()


def run_git(target: Path, args: list[str]) -> list[str]:
    try:
        res = subprocess.run(["git", "-C", str(target), *args], capture_output=True, text=True, check=False)
        return res.stdout.splitlines() if res.returncode == 0 else []
    except OSError:
        return []


def check_staged_env_and_diff_guards(target: Path) -> list[str]:
    """Check staged .env files and scan diff '+' lines & untracked files for secrets/leftovers."""
    issues: list[str] = []
    for line in run_git(target, ["diff", "--cached", "--name-only"]):
        name = Path(line.strip()).name
        if name.startswith(".env") and name not in {".env.example", ".env.sample", ".env.template"}:
            issues.append(f"Staged secret file detected: {line.strip()}")

    self_name = Path(__file__).name
    for diff_args in (["diff", "-U0"], ["diff", "--cached", "-U0"]):
        cur_file = ""
        for raw in run_git(target, diff_args):
            if raw.startswith("+++ b/"):
                cur_file = raw[6:].strip()
                continue
            if not raw.startswith("+") or raw.startswith("+++") or Path(cur_file).name == self_name:
                continue
            content = raw[1:]
            for label, pat in SECRET_PATTERNS + LEFTOVER_PATTERNS:
                if pat.search(content):
                    issues.append(f"{label} in diff ({cur_file})")

    for rel in run_git(target, ["ls-files", "--others", "--exclude-standard"]):
        fpath = target / rel.strip()
        if not fpath.is_file() or fpath.name == self_name or fpath.suffix.lower() in TEXT_SKIP_EXTS:
            continue
        try:
            for idx, line in enumerate(fpath.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
                for label, pat in SECRET_PATTERNS + LEFTOVER_PATTERNS:
                    if pat.search(line):
                        issues.append(f"{label} in untracked {rel.strip()}:{idx}")
        except OSError:
            continue
    return issues


def load_verifyignore(root: Path) -> list[str]:
    ignore_file = root / ".verifyignore"
    if not ignore_file.is_file():
        return []
    return [line.strip().rstrip("/") for line in ignore_file.read_text(encoding="utf-8").splitlines() if line.strip() and not line.strip().startswith("#")]


def is_ignored(rel_path: Path, patterns: list[str]) -> bool:
    posix = rel_path.as_posix()
    return any(
        fnmatch.fnmatch(posix, pat) or fnmatch.fnmatch(rel_path.name, pat) or any(fnmatch.fnmatch(part, pat) for part in rel_path.parts)
        for pat in patterns
    )


def check_css_braces(text: str) -> str | None:
    """Count { vs } in CSS ignoring comments and quoted strings."""
    cleaned = re.sub(r"/\*.*?\*/", "", text, flags=re.DOTALL)
    cleaned = re.sub(r"'(?:\\.|[^'\\])*'|\"(?:\\.|[^\"\\])*\"", "", cleaned)
    opens, closes = cleaned.count("{"), cleaned.count("}")
    if opens != closes:
        return f"Unbalanced CSS braces ({opens} '{{' vs {closes} '}}')"
    return None


def check_local_html_assets(refs: list[str], html_path: Path, base_root: Path) -> list[str]:
    """Verify relative local src/href targets exist on disk."""
    issues: list[str] = []
    skip_prefixes = ("http://", "https://", "//", "data:", "mailto:", "tel:", "javascript:", "#")
    for ref in refs:
        if not ref or ref.lower().startswith(skip_prefixes):
            continue
        clean = ref.split("?", 1)[0].split("#", 1)[0].strip()
        if not clean:
            continue
        resolved = (base_root / clean.lstrip("/")) if clean.startswith("/") else (html_path.parent / clean)
        if not resolved.exists():
            issues.append(f"Dead local asset '{ref}' in {html_path}")
    return issues


def check_files(scan_root: Path, base_root: Path, ignore_patterns: list[str]) -> tuple[list[str], int]:
    """Check for 0-byte files, invalid JSON, Python AST, HTML, and optional PHP syntax."""
    issues: list[str] = []
    checked = 0
    php_bin = shutil.which("php")
    for root, dirs, files in os.walk(scan_root):
        root_path = Path(root)
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not is_ignored((root_path / d).relative_to(base_root), ignore_patterns)]
        for fname in files:
            fpath = root_path / fname
            if is_ignored(fpath.relative_to(base_root), ignore_patterns):
                continue
            checked += 1
            try:
                if fpath.stat().st_size == 0:
                    issues.append(f"Empty file (0 bytes): {fpath}")
                    continue
            except OSError as exc:
                issues.append(f"Cannot stat {fpath}: {exc}")
                continue

            suffix = fpath.suffix.lower()
            if suffix == ".json":
                try:
                    json.loads(fpath.read_text(encoding="utf-8"))
                except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                    issues.append(f"Invalid JSON in {fpath}: {exc}")
            elif suffix == ".py":
                try:
                    ast.parse(fpath.read_text(encoding="utf-8"), filename=str(fpath))
                except (UnicodeDecodeError, SyntaxError) as exc:
                    issues.append(f"Invalid Python syntax in {fpath}: {exc}")
            elif suffix == ".php" and php_bin:
                res = subprocess.run([php_bin, "-l", str(fpath)], capture_output=True, text=True, check=False)
                if res.returncode != 0:
                    issues.append(f"PHP syntax error in {fpath}: {(res.stderr or res.stdout).strip()}")
            elif suffix == ".css":
                try:
                    css_err = check_css_braces(fpath.read_text(encoding="utf-8"))
                    if css_err:
                        issues.append(f"{css_err} in {fpath}")
                except (UnicodeDecodeError, OSError) as exc:
                    issues.append(f"Invalid CSS in {fpath}: {exc}")
            elif suffix in {".html", ".htm"}:
                try:
                    parser = BasicHTMLValidator()
                    parser.feed(fpath.read_text(encoding="utf-8"))
                    parser.close()
                    if parser.errors:
                        issues.append(f"HTML syntax issue in {fpath}: {parser.errors[0]}")
                    issues.extend(check_local_html_assets(parser.asset_refs, fpath, base_root))
                except (UnicodeDecodeError, Exception) as exc:
                    issues.append(f"Invalid HTML in {fpath}: {exc}")
    return issues, checked


def check_subagent_ledgers(target: Path) -> list[str]:
    issues: list[str] = []
    for cmd in (["diff", "--name-only"], ["diff", "--cached", "--name-only"], ["ls-files", "--others", "--exclude-standard"]):
        for line in run_git(target, cmd):
            if Path(line.strip()).name in LEDGER_FILES:
                issues.append(f"Subagent modified/created protected ledger: {line.strip()}")
    return issues


def check_self_harness(target: Path) -> list[str]:
    """Verify AGENTS.md <= 45, SKILL.md < 35, YAML frontmatter, .claude/skills sync, and internal refs."""
    issues: list[str] = []
    agents_md = target / "AGENTS.md"
    if not agents_md.is_file():
        issues.append(f"Self-check missing AGENTS.md at {agents_md}")
    else:
        lines = len(agents_md.read_text(encoding="utf-8").splitlines())
        if lines > 45:
            issues.append(f"AGENTS.md exceeds 45 lines ({lines} lines)")

    agents_skills, claude_skills = target / ".agents" / "skills", target / ".claude" / "skills"
    if not agents_skills.is_dir():
        return issues + [f"Self-check missing .agents/skills at {agents_skills}"]

    agent_rel: dict[str, bytes] = {}
    ref_pat = re.compile(r"`((?:scripts|templates)/[A-Za-z0-9_.\-/]+)`")
    for skill_dir in sorted(d for d in agents_skills.iterdir() if d.is_dir()):
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            issues.append(f"Missing SKILL.md in {skill_dir}")
        else:
            text = skill_md.read_text(encoding="utf-8")
            s_lines = text.splitlines()
            if len(s_lines) >= 35:
                issues.append(f"{skill_md} must be < 35 lines ({len(s_lines)} lines)")
            fm = re.match(r"^---\s*\n(.*?)\n---", text, re.DOTALL)
            if not fm:
                issues.append(f"Missing YAML frontmatter in {skill_md}")
            else:
                meta = {}
                for row in fm.group(1).splitlines():
                    if ":" in row:
                        k, v = row.split(":", 1)
                        meta[k.strip()] = v.strip()
                if meta.get("name") != skill_dir.name or not re.fullmatch(r"[a-z0-9-]+", meta.get("name", "")):
                    issues.append(f"Frontmatter name mismatch in {skill_md}: {meta.get('name')!r} != {skill_dir.name!r}")
                if not meta.get("description"):
                    issues.append(f"Empty frontmatter description in {skill_md}")
            for ref in ref_pat.findall(text):
                if not ((skill_dir / ref).exists() or (target / ref).exists()):
                    issues.append(f"Dead reference `{ref}` in {skill_md}")
        for f in skill_dir.rglob("*"):
            if f.is_file() and "__pycache__" not in f.parts:
                agent_rel[f.relative_to(agents_skills).as_posix()] = f.read_bytes()

    if not claude_skills.is_dir():
        issues.append(f"Missing mirrored .claude/skills at {claude_skills} (run .\\sync.ps1)")
    else:
        claude_rel = {f.relative_to(claude_skills).as_posix(): f.read_bytes() for f in claude_skills.rglob("*") if f.is_file() and "__pycache__" not in f.parts}
        if agent_rel != claude_rel:
            issues.append(".agents/skills and .claude/skills are out of sync (run .\\sync.ps1)")
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Deterministic project verification.")
    parser.add_argument("target", nargs="?", default=".", help="Target directory to verify.")
    parser.add_argument("--scope", default="", help="Optional relative subpath within target to scan.")
    parser.add_argument("--subagent-check", action="store_true", help="Fail if Worker subagent modified/created root ledgers.")
    parser.add_argument("--self-check", action="store_true", help="Verify AGENTS.md/SKILL.md line limits, frontmatter, and sync.")
    args = parser.parse_args()

    target = Path(args.target).resolve()
    if not target.is_dir():
        print(f"ERROR: Target directory does not exist: {target}")
        return 1
    scan_root = (target / args.scope).resolve() if args.scope else target
    if not scan_root.is_dir():
        print(f"ERROR: Scope directory does not exist: {scan_root}")
        return 1

    issues = check_staged_env_and_diff_guards(target)
    if args.subagent_check:
        issues.extend(check_subagent_ledgers(target))
    if args.self_check or ((target / "AGENTS.md").is_file() and (target / ".agents" / "skills").is_dir()):
        issues.extend(check_self_harness(target))
    file_issues, checked = check_files(scan_root, target, load_verifyignore(target))
    issues.extend(file_issues)

    if issues:
        print(f"FAILED ({len(issues)} issue(s) across {checked} file(s)):")
        for item in issues:
            print(f"  - {item}")
        return 1
    print(f"PASSED: Checked {checked} file(s) in {scan_root}; no secret, leftover, 0-byte, JSON, Python/PHP, or HTML issues.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
