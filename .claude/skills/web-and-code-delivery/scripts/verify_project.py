"""Deterministic project verification script using Python stdlib only."""

from __future__ import annotations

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
    ".next", ".open-next", ".wrangler", ".turbo", ".vercel", "out", "coverage", "_archive",
}
SKIP_REL_PREFIXES = ("wp-content/uploads", "wp-content/cache", "wp-content/upgrade", "src/components/ui", "drizzle")
LEDGER_FILES = {"SPEC.md", "TASKS.md", "GLOSSARY.md", "WORKLOG.md"}
PROTECTED_SUBAGENT_FILES = LEDGER_FILES | {"AGENTS.md", "CLAUDE.md", "GEMINI.md"}
STANDARD_ROOT_DOCS = LEDGER_FILES | {"AGENTS.md", "CLAUDE.md", "GEMINI.md", "README.md"}
ZERO_BYTE_EXEMPT = {"__init__.py", ".gitkeep"}
CODE_DEBUG_EXTS = {".php", ".js", ".ts", ".jsx", ".tsx", ".mjs", ".cjs"}
RASTER_IMG_EXTS = (".jpg", ".jpeg", ".png", ".webp", ".avif", ".gif")
VOID_HTML_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}
OPTIONAL_END_TAGS = {"li", "p", "dt", "dd", "tr", "td", "th", "thead", "tbody", "tfoot", "option"}
P_CLOSING_TAGS = {
    "address", "article", "aside", "blockquote", "details", "div", "dl", "fieldset",
    "figcaption", "figure", "footer", "form", "h1", "h2", "h3", "h4", "h5", "h6",
    "header", "hgroup", "hr", "main", "menu", "nav", "ol", "p", "pre", "section",
    "table", "ul",
}
DIFF_OPTS = ["-U0", "--no-color", "--no-ext-diff", "--src-prefix=a/", "--dst-prefix=b/"]
PHP_BIN = os.environ.get("PHP_BIN") or shutil.which("php")
SECRET_PATTERNS = [
    ("OpenAI/Anthropic-style key", re.compile(r"(?<![A-Za-z0-9_\-])sk-(?=[A-Za-z0-9_\-]*\d)[A-Za-z0-9_\-]{20,}")),
    ("Stripe secret key", re.compile(r"sk_(?:live|test)_[A-Za-z0-9]{20,}")),
    ("WooCommerce API key", re.compile(r"\bc[ks]_[0-9a-f]{40}\b")),
    ("Slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9\-]{10,}")),
    ("GitHub PAT", re.compile(r"ghp_[A-Za-z0-9]{20,}")),
    ("GitHub fine-grained PAT", re.compile(r"github_pat_[A-Za-z0-9_]{20,}")),
    ("Google API key", re.compile(r"AIza[0-9A-Za-z\-_]{35}")),
    ("AWS Access Key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("Hardcoded R2/AWS/Turso secret", re.compile(r"(?:R2_SECRET_ACCESS_KEY|AWS_SECRET_ACCESS_KEY|TURSO_AUTH_TOKEN|DATABASE_AUTH_TOKEN)\s*[:=]\s*[\"'][A-Za-z0-9/+=._-]{16,}[\"']")),
    ("Unquoted Cloudflare/Turso/R2 secret", re.compile(r"(?:CLOUDFLARE_API_TOKEN|TURSO_AUTH_TOKEN|R2_SECRET_ACCESS_KEY)\s*=\s*[A-Za-z0-9/+=._-]{16,}")),
    ("DB URL with embedded password", re.compile(r"(?:postgres(?:ql)?|mysql|mariadb|mongodb(?:\+srv)?|libsql|redis)://[^:\s/]+:[^@\s]{4,}@")),
    ("JWT token literal", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b")),
    ("WP DB_PASSWORD/Salt literal", re.compile(r"define\(\s*['\"](?:DB_PASSWORD|AUTH_KEY|SECURE_AUTH_KEY|LOGGED_IN_KEY|NONCE_KEY|AUTH_SALT|SECURE_AUTH_SALT|LOGGED_IN_SALT|NONCE_SALT)['\"]\s*,\s*['\"][^'\"]{8,}['\"]")),
    ("Private Key block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
]
CONFLICT_PATTERN = ("Git conflict marker", re.compile(r"^(?:<{7}(?:\s|$)|={7}$|>{7}(?:\s|$))"))
CODE_LEFTOVER_PATTERNS = [
    ("PHP debug call", re.compile(r"\b(?:var_dump|print_r)\s*\(")),
    ("JS debugger statement", re.compile(r"\bdebugger\b")),
]
TEXT_SKIP_EXTS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".avif", ".ico", ".zip", ".gz", ".pdf", ".woff", ".woff2"}


class BasicHTMLValidator(HTMLParser):
    """Lightweight HTML5 tag balance and local asset reference collector."""

    def __init__(self) -> None:
        super().__init__()
        self.stack: list[str] = []
        self.errors: list[str] = []
        self.asset_refs: list[str] = []

    def _auto_close_optional(self, incoming: str) -> None:
        if not self.stack:
            return
        top = self.stack[-1]
        if incoming in P_CLOSING_TAGS and top == "p":
            self.stack.pop()
        elif incoming == top and top in {"li", "option", "tr"}:
            self.stack.pop()
        elif incoming in {"dt", "dd"} and top in {"dt", "dd"}:
            self.stack.pop()
        elif incoming in {"td", "th"} and top in {"td", "th"}:
            self.stack.pop()
        elif incoming in {"thead", "tbody", "tfoot"} and top in {"thead", "tbody", "tfoot"}:
            self.stack.pop()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        self._auto_close_optional(t)
        if t not in VOID_HTML_TAGS:
            self.stack.append(t)
        attr_map: dict[str, str] = {}
        for attr, val in attrs:
            if val is not None:
                attr_map[attr.lower()] = val.strip()
        if t in {"img", "script"} and attr_map.get("src"):
            self.asset_refs.append(attr_map["src"])
        elif t == "link" and attr_map.get("href"):
            self.asset_refs.append(attr_map["href"])
        if t == "img":
            src = attr_map.get("src", "")
            if src and not any(tok in src for tok in ("${", "{{", "<%", "{")):
                clean_src = src.split("?", 1)[0].split("#", 1)[0].lower()
                if clean_src.endswith(RASTER_IMG_EXTS):
                    if not (attr_map.get("width") and attr_map.get("height")):
                        self.errors.append(f"Raster <img> missing width/height: {src}")

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t in VOID_HTML_TAGS:
            return
        if t not in self.stack:
            if t not in OPTIONAL_END_TAGS:
                self.errors.append(f"Unexpected closing tag </{t}>")
            return
        while self.stack and self.stack[-1] != t:
            unclosed = self.stack.pop()
            if unclosed not in OPTIONAL_END_TAGS:
                self.errors.append(f"Unclosed tag <{unclosed}> before </{t}>")
        if self.stack and self.stack[-1] == t:
            self.stack.pop()

    def close(self) -> None:
        super().close()
        rem = [t for t in self.stack if t not in OPTIONAL_END_TAGS]
        if rem:
            self.errors.append(f"Unclosed HTML tag(s) at EOF: {', '.join(f'<{t}>' for t in rem)}")


def run_git(target: Path, args: list[str]) -> tuple[bool, list[str]]:
    try:
        res = subprocess.run(
            ["git", "-c", "core.quotepath=off", "-C", str(target), *args],
            capture_output=True, text=True, encoding="utf-8", errors="replace", check=False,
        )
        return (True, res.stdout.splitlines()) if res.returncode == 0 else (False, [])
    except OSError:
        return False, []


def scan_line_patterns(content: str, file_path: str) -> list[tuple[str, re.Pattern[str]]]:
    matches = [pair for pair in (SECRET_PATTERNS + [CONFLICT_PATTERN]) if pair[1].search(content)]
    if Path(file_path).suffix.lower() in CODE_DEBUG_EXTS:
        stripped = re.sub(r"//.*$|/\*.*?\*/", "", content)
        matches.extend(pair for pair in CODE_LEFTOVER_PATTERNS if pair[1].search(stripped))
    return matches


def check_staged_env_and_diff_guards(target: Path) -> tuple[list[str], list[str], bool]:
    """Check staged secret files and scan diff '+' lines & untracked files."""
    issues: list[str] = []
    warnings: list[str] = []

    ok, staged = run_git(target, ["diff", "--relative", "--cached", "--name-only"])
    if not ok:
        warnings.append("WARN: git unavailable — diff/secret scan SKIPPED")
        return issues, warnings, False, True

    for line in staged:
        name = Path(line.strip()).name
        if (
            (name.startswith(".env") and name not in {".env.example", ".env.sample", ".env.template"})
            or name.startswith(".dev.vars")
            or name.endswith((".pem", ".key"))
            or name == "wp-config.php"
        ):
            issues.append(f"Staged secret/config file detected: {line.strip()}")

    self_name = Path(__file__).name
    for diff_args in (["diff", "--relative", *DIFF_OPTS], ["diff", "--relative", "--cached", *DIFF_OPTS]):
        _, diff_lines = run_git(target, diff_args)
        cur_file = ""
        for raw in diff_lines:
            if raw.startswith("+++ b/"):
                cur_file = raw[6:].strip()
                continue
            if not raw.startswith("+") or raw.startswith("+++") or Path(cur_file).name == self_name:
                continue
            for label, _ in scan_line_patterns(raw[1:], cur_file):
                issues.append(f"{label} in diff ({cur_file})")

    _, untracked = run_git(target, ["ls-files", "--others", "--exclude-standard"])
    for rel in untracked:
        fpath = target / rel.strip()
        if not fpath.is_file() or fpath.name == self_name or fpath.suffix.lower() in TEXT_SKIP_EXTS:
            continue
        try:
            for idx, line in enumerate(fpath.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                for label, _ in scan_line_patterns(line, rel.strip()):
                    issues.append(f"{label} in untracked {rel.strip()}:{idx}")
        except OSError:
            continue
    return issues, warnings, False


def load_verifyignore(root: Path) -> list[str]:
    ignore_file = root / ".verifyignore"
    if not ignore_file.is_file():
        return []
    return [
        line.strip().replace("\\", "/").rstrip("/")
        for line in ignore_file.read_text(encoding="utf-8-sig", errors="replace").splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]


def is_ignored(rel_path: Path, patterns: list[str]) -> bool:
    posix = rel_path.as_posix()
    if any(posix == p or posix.startswith(p + "/") for p in SKIP_REL_PREFIXES):
        return True
    return any(
        fnmatch.fnmatch(posix, pat) or fnmatch.fnmatch(rel_path.name, pat) or any(fnmatch.fnmatch(part, pat) for part in rel_path.parts)
        for pat in patterns
    )


def check_css_braces(text: str) -> str | None:
    """Single-pass tokenizer verifying { and } depth order and balance in CSS."""
    i, n, depth = 0, len(text), 0
    in_comment, quote = False, ""
    while i < n:
        ch = text[i]
        nxt = text[i + 1] if i + 1 < n else ""
        if in_comment:
            if ch == "*" and nxt == "/":
                in_comment = False
                i += 2
                continue
        elif quote:
            if ch == "\\":
                i += 2
                continue
            if ch == quote:
                quote = ""
        else:
            if ch == "/" and nxt == "*":
                in_comment = True
                i += 2
                continue
            if ch in ("'", '"'):
                quote = ch
            elif ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth < 0:
                    return "Unbalanced CSS braces (unexpected '}' before '{')"
        i += 1
    if depth != 0:
        return f"Unbalanced CSS braces ({depth} unclosed '{{')"
    return None


def check_local_html_assets(refs: list[str], html_path: Path, base_root: Path) -> list[str]:
    """Verify relative local img/script/link targets exist on disk (including Vite public/ fallback)."""
    issues: list[str] = []
    skip_prefixes = ("http://", "https://", "//", "data:", "mailto:", "tel:", "javascript:", "#")
    for ref in refs:
        if not ref or ref.lower().startswith(skip_prefixes) or any(tok in ref for tok in ("${", "{{", "<%")):
            continue
        clean = ref.split("?", 1)[0].split("#", 1)[0].strip()
        if not clean:
            continue
        if clean.startswith("/"):
            rel_clean = clean.lstrip("/")
            exists = (base_root / rel_clean).exists() or (base_root / "public" / rel_clean).exists()
        else:
            exists = (html_path.parent / clean).exists() or (base_root / "public" / clean).exists()
        if not exists:
            issues.append(f"Dead local asset '{ref}' in {html_path}")
    return issues


def check_files(scan_root: Path, base_root: Path, ignore_patterns: list[str]) -> tuple[list[str], int, bool]:
    """Check 0-byte files, JSON, Python AST, CSS, HTML, and optional PHP syntax."""
    issues: list[str] = []
    checked = 0
    php_skipped = False
    for root, dirs, files in os.walk(scan_root):
        root_path = Path(root)
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not is_ignored((root_path / d).relative_to(base_root), ignore_patterns)]
        for fname in files:
            fpath = root_path / fname
            if is_ignored(fpath.relative_to(base_root), ignore_patterns):
                continue
            checked += 1
            try:
                if fpath.stat().st_size == 0 and fname not in ZERO_BYTE_EXEMPT:
                    issues.append(f"Empty file (0 bytes): {fpath}")
                    continue
            except OSError as exc:
                issues.append(f"Cannot stat {fpath}: {exc}")
                continue

            suffix = fpath.suffix.lower()
            if suffix == ".json":
                if not (fname.startswith(("tsconfig", "jsconfig")) or fname == "wrangler.jsonc"):
                    try:
                        json.loads(fpath.read_text(encoding="utf-8-sig"))
                    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                        issues.append(f"Invalid JSON in {fpath}: {exc}")
            elif suffix == ".py":
                try:
                    ast.parse(fpath.read_text(encoding="utf-8-sig"), filename=str(fpath))
                except (UnicodeDecodeError, SyntaxError) as exc:
                    issues.append(f"Invalid Python syntax in {fpath}: {exc}")
            elif suffix == ".php":
                if PHP_BIN:
                    res = subprocess.run([PHP_BIN, "-l", str(fpath)], capture_output=True, text=True, encoding="utf-8", errors="replace", check=False)
                    if res.returncode != 0:
                        issues.append(f"PHP syntax error in {fpath}: {(res.stderr or res.stdout).strip()}")
                else:
                    php_skipped = True
            elif suffix == ".css":
                try:
                    css_err = check_css_braces(fpath.read_text(encoding="utf-8-sig", errors="replace"))
                    if css_err:
                        issues.append(f"{css_err} in {fpath}")
                except OSError as exc:
                    issues.append(f"Invalid CSS in {fpath}: {exc}")
            elif suffix in {".html", ".htm"}:
                try:
                    parser = BasicHTMLValidator()
                    parser.feed(fpath.read_text(encoding="utf-8-sig", errors="replace"))
                    parser.close()
                    if parser.errors:
                        issues.append(f"HTML syntax issue in {fpath}: {parser.errors[0]}")
                    issues.extend(check_local_html_assets(parser.asset_refs, fpath, base_root))
                except Exception as exc:
                    issues.append(f"Invalid HTML in {fpath}: {exc}")
    return issues, checked, php_skipped


def check_subagent_ledgers(target: Path, allowed: set[str]) -> list[str]:
    ok, wt = run_git(target, ["rev-parse", "--is-inside-work-tree"])
    if not ok or not wt or wt[0].strip().lower() != "true":
        return ["Subagent ledger check failed: target is not inside a git work tree."]
    issues: list[str] = []
    protected = PROTECTED_SUBAGENT_FILES - allowed
    for cmd in (["diff", "--relative", "--name-only"], ["diff", "--relative", "--cached", "--name-only"], ["ls-files", "--others", "--exclude-standard"]):
        _, lines = run_git(target, cmd)
        for line in lines:
            rel = line.strip()
            if rel in protected:
                issues.append(f"Subagent modified/created protected root ledger/entrypoint: {rel}")
    return issues


def validate_skill_md(skill_md: Path, expected_name: str, target: Path) -> list[str]:
    issues: list[str] = []
    raw_bytes = skill_md.read_bytes()
    text = raw_bytes.decode("utf-8-sig", errors="replace")
    s_lines = text.splitlines()
    if len(s_lines) >= 35:
        issues.append(f"{skill_md} must be < 35 lines ({len(s_lines)} lines)")
    if len(raw_bytes) > 3000:
        issues.append(f"{skill_md} exceeds 3000 bytes ({len(raw_bytes)} bytes)")
    fm = re.match(r"^---\s*\n(.*?)\n---", text, re.DOTALL)
    if not fm:
        issues.append(f"Missing YAML frontmatter in {skill_md}")
    else:
        meta = {}
        for row in fm.group(1).splitlines():
            if ":" in row:
                k, v = row.split(":", 1)
                meta[k.strip()] = v.strip()
        if meta.get("name") != expected_name or not re.fullmatch(r"[a-z0-9-]+", meta.get("name", "")):
            issues.append(f"Frontmatter name mismatch in {skill_md}: {meta.get('name')!r} != {expected_name!r}")
        if not meta.get("description"):
            issues.append(f"Empty frontmatter description in {skill_md}")
    for ref in re.compile(r"`((?:scripts|templates)/[A-Za-z0-9_.\-/]+)`").findall(text):
        if not ((skill_md.parent / ref).exists() or (target / ref).exists()):
            issues.append(f"Dead reference `{ref}` in {skill_md}")
    return issues


def check_self_harness(target: Path) -> tuple[list[str], list[str]]:
    """Verify AGENTS.md <= 45 lines / <= 5000 bytes, SKILL.md < 35 lines / <= 3000 bytes, sync, and root docs."""
    issues: list[str] = []
    warnings: list[str] = []
    agents_md = target / "AGENTS.md"
    if not agents_md.is_file():
        issues.append(f"Self-check missing AGENTS.md at {agents_md}")
    else:
        raw_bytes = agents_md.read_bytes()
        lines = len(raw_bytes.decode("utf-8-sig", errors="replace").splitlines())
        if lines > 45:
            issues.append(f"AGENTS.md exceeds 45 lines ({lines} lines)")
        if len(raw_bytes) > 5000:
            issues.append(f"AGENTS.md exceeds 5000 bytes ({len(raw_bytes)} bytes)")

    worklog = target / "WORKLOG.md"
    if worklog.is_file():
        wl_lines = len(worklog.read_text(encoding="utf-8-sig", errors="replace").splitlines())
        if wl_lines > 60:
            warnings.append(f"WARN: WORKLOG.md exceeds 60 lines ({wl_lines} lines) — archive older entries")

    for md in sorted(target.glob("*.md")):
        if md.name not in STANDARD_ROOT_DOCS:
            warnings.append(f"WARN: Extra root markdown file outside 4 ledgers/standard docs: {md.name}")

    agents_skills, claude_skills = target / ".agents" / "skills", target / ".claude" / "skills"
    if not agents_skills.is_dir():
        return issues + [f"Self-check missing .agents/skills at {agents_skills}"], warnings

    agent_rel: dict[str, bytes] = {}
    for skill_dir in sorted(d for d in agents_skills.iterdir() if d.is_dir()):
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            issues.append(f"Missing SKILL.md in {skill_dir}")
        else:
            issues.extend(validate_skill_md(skill_md, skill_dir.name, target))
        for f in skill_dir.rglob("*"):
            if f.is_file() and "__pycache__" not in f.parts:
                agent_rel[f.relative_to(agents_skills).as_posix()] = f.read_bytes()

    packs_dir = target / "packs"
    if packs_dir.is_dir():
        for pack_skill_md in sorted(packs_dir.glob("*/*/SKILL.md")):
            issues.extend(validate_skill_md(pack_skill_md, pack_skill_md.parent.name, target))

    if not claude_skills.is_dir():
        issues.append(f"Missing mirrored .claude/skills at {claude_skills} (run .\\sync.ps1)")
    else:
        claude_rel = {f.relative_to(claude_skills).as_posix(): f.read_bytes() for f in claude_skills.rglob("*") if f.is_file() and "__pycache__" not in f.parts}
        if agent_rel != claude_rel:
            issues.append(".agents/skills and .claude/skills are out of sync (run .\\sync.ps1)")
    return issues, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description="Deterministic project verification.")
    parser.add_argument("target", nargs="?", default=".", help="Target directory to verify.")
    parser.add_argument("--scope", default="", help="Optional relative subpath within target to scan.")
    parser.add_argument("--subagent-check", action="store_true", help="Fail if Worker subagent modified/created root ledgers.")
    parser.add_argument("--allow-ledgers", default="", help="Comma-separated root ledgers allowed during --subagent-check.")
    parser.add_argument("--self-check", action="store_true", help="Verify AGENTS.md/SKILL.md limits, frontmatter, and sync.")
    args = parser.parse_args()

    target = Path(args.target).resolve()
    if not target.is_dir():
        print(f"ERROR: Target directory does not exist: {target}")
        return 1
    scan_root = (target / args.scope).resolve() if args.scope else target
    try:
        scan_root.relative_to(target)
    except ValueError:
        print(f"ERROR: --scope escapes target directory: {args.scope}")
        return 1
    if not scan_root.is_dir():
        print(f"ERROR: Scope directory does not exist: {scan_root}")
        return 1

    issues, warnings, secret_skipped = check_staged_env_and_diff_guards(target)
    if args.subagent_check:
        allowed = {item.strip() for item in args.allow_ledgers.split(",") if item.strip()}
        issues.extend(check_subagent_ledgers(target, allowed))
    if args.self_check or ((target / "AGENTS.md").is_file() and (target / ".agents" / "skills").is_dir()):
        self_issues, self_warns = check_self_harness(target)
        issues.extend(self_issues)
        warnings.extend(self_warns)

    file_issues, checked, php_skipped = check_files(scan_root, target, load_verifyignore(target))
    issues.extend(file_issues)
    if not PHP_BIN and php_skipped:
        warnings.append("WARN: php not on PATH - PHP syntax scan SKIPPED [UNVERIFIED]")

    if (target / "tsconfig.json").is_file():
        local_tsc = target / "node_modules" / ".bin" / ("tsc.cmd" if os.name == "nt" else "tsc")
        if local_tsc.is_file():
            try:
                res = subprocess.run([str(local_tsc), "--noEmit"], cwd=str(target), capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120, check=False)
                if res.returncode != 0:
                    issues.append(f"TypeScript check (tsc --noEmit) failed:\n{(res.stdout or res.stderr).strip()}")
            except subprocess.TimeoutExpired:
                issues.append("TypeScript check (tsc --noEmit) timed out after 120s")
        else:
            warnings.append("WARN: local typescript not installed - TypeScript check SKIPPED [UNVERIFIED]")

    for w in warnings:
        print(w)
    if issues:
        print(f"FAILED ({len(issues)} issue(s) across {checked} file(s)):")
        for item in issues:
            print(f"  - {item}")
        return 1

    lang_list = "JSON, Python, PHP, CSS, or HTML" if PHP_BIN else "JSON, Python, CSS, or HTML"
    prefix = "PASSED (secret scan SKIPPED [UNVERIFIED])" if secret_skipped else "PASSED"
    print(f"{prefix}: Checked {checked} file(s) in {scan_root}; no leftover, 0-byte, {lang_list} issues.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
