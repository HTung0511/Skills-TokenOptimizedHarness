# AI Rules & Skills (Token-Optimized Harness)

Lightweight Multi-Agent Harness for **Antigravity**, **Claude Code**, **OpenAI Codex CLI**, **Cursor**, and **VS Code / Windsurf**.

## Structure

- `AGENTS.md` — **Single Source of Truth** for all global rules (`<= 45` lines), 5 engineering principles, single-session default (`<= 3` files), and `TASKS.md` handoff.
- `GEMINI.md` / `CLAUDE.md` — Minimal entrypoints pointing to `AGENTS.md` and `.agents/skills/` (or `.claude/skills/`).
- `sync.ps1` — Syncs `AGENTS.md` and `.agents/skills/` to `C:\Users\Admin\.gemini\` and `.claude\skills\`.
- `templates/` — `SPEC.md`, `project-rule.md`, `TASKS.md`, `GLOSSARY.md`, `WORKLOG.md`.
- `.agents/rules/` — Active workspace rules (`project-rule.md`).
- `.agents/skills/` & `.claude/skills/` — 11 compressed modular skills:
  - `environment-and-connector-ops/SKILL.md`
  - `doc-and-knowledge-ops/SKILL.md`
  - `research-and-defense/SKILL.md`
  - `multi-job-orchestration/SKILL.md`
  - `web-and-code-delivery/SKILL.md` (+ `scripts/verify_project.py`)
  - `grill-me/SKILL.md`
  - WordPress skills: `wordpress-architect-and-developer`, `wp-audit-and-inventory`, `wp-performance`, `wp-lightweight-ui-standards`, `wp-qa-testing`

## Quick Start

- **Sync:** `.\sync.ps1`
- **Verify:** `python .agents/skills/web-and-code-delivery/scripts/verify_project.py`
