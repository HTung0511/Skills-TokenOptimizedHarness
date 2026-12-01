# AI Rules & Skills (Multi-Agent Harness)

Lightweight Multi-Agent Harness and cross-agent configuration repository for **Antigravity**, **Claude Code**, **OpenAI Codex CLI**, **Cursor**, **VS Code / Windsurf**, and **Web AIs**.

## Architecture (Single Source of Truth)

- `AGENTS.md` — **Single Source of Truth** for all global rules (`<= 50` lines), including Commit Audit Trail, 2nd-Reminder Rule, and External State (`TASKS.md`).
- `GEMINI.md` — Lightweight Antigravity entrypoint pointing to `AGENTS.md` and `.agents/skills/`.
- `CLAUDE.md` — Lightweight Claude Code entrypoint pointing to `@AGENTS.md` and `.claude/skills/`.
- `sync.ps1` — PowerShell sync script copying `AGENTS.md` to `C:\Users\Admin\.gemini\GEMINI.md`, syncing `.agents/skills/` to `C:\Users\Admin\.gemini\config\skills/`, and mirroring `.agents/skills/` to `.claude/skills/` without symlinks.
- `templates/`
  - `project-rule.md` — Reusable project rule template (`Accountability & Commit Audit Trail`, `IT Student & Project Standards`).
  - `TASKS.md` — External state template (`Current Goal`, `Completed`, `In Progress`, `Pending / Blockers`, `Key Technical Decisions`).
- `.agents/rules/` — Active workspace rules (`project-rule.md`).
- `.agents/skills/` & `.claude/skills/` — Mirrored modular agent skills:
  - `research-and-defense/SKILL.md` — Research, data integrity, and slide/report defense protocol.
  - `multi-job-orchestration/SKILL.md` — 5-stage multi-agent orchestration for large or high-risk tasks.
  - `web-and-code-delivery/SKILL.md` — Web & software delivery standards + deterministic `scripts/verify_project.py` check.
  - `grill-me/SKILL.md` — One-question-at-a-time decision/plan interview with incremental markdown logging.
- `AI_WEB_BUNDLE.md` — Single-file bundle for Web AIs (ChatGPT, Claude.ai, Gemini Web).

## Quick Start

- **Sync Global Config & Mirrors:** Run `.\sync.ps1` after editing `AGENTS.md` or `.agents/skills/`.
- **Deterministic Project Check:** Run `python .agents/skills/web-and-code-delivery/scripts/verify_project.py` before handover.
- **New Project Setup:** Copy `templates/project-rule.md` to `<project>/.agents/rules/project-rule.md` and `templates/TASKS.md` to `<project>/TASKS.md`.
- **Web AIs:** Share `https://raw.githubusercontent.com/HTung0511/ai-rules-skills/main/AI_WEB_BUNDLE.md`.
