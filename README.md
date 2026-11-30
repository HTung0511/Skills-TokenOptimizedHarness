# AI Rules & Skills

Cross-agent configuration repository for **Antigravity**, **Claude Code**, **OpenAI Codex CLI**, **Cursor**, **VS Code / Windsurf**, and **Web AIs** (ChatGPT, Claude.ai, Gemini Web).

## Structure

- `GEMINI.md` — Global rules for Antigravity (`<= 50` lines).
- `AGENTS.md` — Identical global rules in the standard `AGENTS.md` format (Codex CLI, Cursor, Windsurf, newer Claude Code).
- `CLAUDE.md` — Claude Code entrypoint (`@AGENTS.md` + pointer to `.claude/skills/`).
- `AI_WEB_BUNDLE.md` — Single-file bundle combining `GEMINI.md`, `templates/project-rule.md`, and all 3 `SKILL.md` files for Web AIs.
- `templates/project-rule.md` — Reusable project rule template for new repositories.
- `.agents/rules/` — Active workspace rules (`project-rule.md`).
- `.agents/skills/` & `.claude/skills/` — Mirrored modular agent skills:
  - `research-and-defense/SKILL.md` — Research, data integrity, and slide/report defense protocol.
  - `multi-job-orchestration/SKILL.md` — 5-stage multi-agent orchestration for large or high-risk tasks.
  - `web-and-code-delivery/SKILL.md` — Web & software delivery standards and verification.

## Quick Start

- **Antigravity:** Copy `GEMINI.md` to `~/.gemini/GEMINI.md` and `.agents/skills/*` to `~/.gemini/config/skills/` (or open this repo directly as a workspace).
- **Claude Code:** Clone or copy `CLAUDE.md`, `AGENTS.md`, and `.claude/skills/` into your project root; Claude Code auto-loads `CLAUDE.md` and discovers `.claude/skills/*/SKILL.md`.
- **OpenAI Codex CLI / Cursor / Windsurf / VS Code:** Place `AGENTS.md` and `.agents/skills/` in your project root (or global config directory) for automatic rule and skill discovery.
- **Web AIs (ChatGPT / Claude.ai / Gemini Web):** Share or paste the raw link to `AI_WEB_BUNDLE.md` at the start of a chat/project.
