# AI Rules & Skills (Token-Optimized Multi-Agent Harness)

Lightweight, token-optimized Multi-Agent Harness for **Local IDEs** (Antigravity, Claude Code, OpenAI Codex CLI, Cursor, Windsurf), **Connected Cloud Agents** (Arena.ai with GitHub/Drive connectors), and **Zero-Connector Web Chat** (Self-Contained Mode).

## Repository Structure

- `AGENTS.md` (`<= 45` lines) — **Single Source of Truth** enforcing Capability-Flag Runtime Probe, Fast-Track single-file bugfix bypass, 4-Gate Coordinator workflow (Context → Build → Routing → Convergence), 4-Ledger Cap, English `kebab-case` naming, and Loop Breaker.
- `GEMINI.md` / `CLAUDE.md` — Minimal entrypoints pointing to `AGENTS.md` and skill directories.
- `sync.ps1` — Syncs `AGENTS.md` and `.agents/skills/` to local `.claude/skills/` and global `%USERPROFILE%\.gemini\` & `%USERPROFILE%\.claude\` (prunes local orphans by default; pass `-PruneGlobal` to prune global skill folders).
- `push.ps1` / `push.bat` — Manual user-invoked sync, stage, `verify_project.py --self-check` gate, audit-trail commit, and push utility (logs to `logs/push.log`).
- `templates/` — Standardized project starters: `SPEC.md`, `TASKS.md`, `GLOSSARY.md`, `WORKLOG.md`, and `project-rule.md`.
- `.agents/rules/project-rule.md` — Active workspace guardrails for maintaining this harness repo.
- `.agents/skills/` (11 compressed skills, `< 35` lines each, mirrored to `.claude/skills/`):
  - **Core & Orchestration:**
    - `environment-and-connector-ops` — Capability-flag runtime probe (Tiers 1A, 1B, 2A, 2B, 3) & cross-tier guardrails.
    - `multi-job-orchestration` — 4-Gate Coordinator-Subagent protocol with Fast-Track bypass, file ownership locks, and Gate 4 convergence.
    - `doc-and-knowledge-ops` — Index-first linking, 4-Ledger Cap, `WORKLOG.md` 60-line pruning, `[VERIFIED]`/`[REPORTED]`/`[UNVERIFIED]` tags, and `_archive/` disposition.
    - `grill-me` — One-question-at-a-time interview with `[LOCKED]`/`[ASSUMPTION]` state tags, `UNLOCK:` protocol, `Invariants`, and `Out-of-Scope`.
    - `research-and-defense` — Source separation, raw number integrity, epistemic tagging, and slide/report audit.
    - `web-and-code-delivery` (+ `scripts/verify_project.py`) — Repo Map First, modular code standards, and deterministic verification.
  - **WordPress / WooCommerce Pack:**
    - `wordpress-architect-and-developer` — Pre-edit comprehension, WP/WooCommerce HPOS standards, and child-theme/plugin safety.
    - `wp-audit-and-inventory` — Architecture triage and per-page template/plugin/asset bloat inventory.
    - `wp-performance` — Core Web Vitals budgets, `wp_options` autoload audit, asset dequeueing, and media optimization.
    - `wp-lightweight-ui-standards` — Semantic HTML, modern native CSS, zero unnecessary JS bloat, and conditional child-theme enqueueing.
    - `wp-qa-testing` — Post-edit responsive, console/network, CWV, and project verification checklist.

## Quick Start & Usage

1. **Sync rules & skills locally:**
   ```powershell
   .\sync.ps1
   ```
2. **Bootstrap a new project (with active Stack Pack):**
   ```powershell
   .\sync.ps1 -Pack nextjs-fullstack -TargetDir "<path>"
   ```
   *(Scaffolds `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.agents/skills/`, `.claude/skills/`, `.agents/rules/project-rule.md`, and `SPEC.md`/`TASKS.md`/`GLOSSARY.md`/`WORKLOG.md` without overwriting existing project state.)*
3. **Verify workspace or project:**
   ```powershell
   # Standard check (staged .env, 0-byte, JSON, HTML, Python AST; auto-runs self-check in AI_WorkSpace)
   python .agents/skills/web-and-code-delivery/scripts/verify_project.py

   # Explicit harness self-check (AGENTS.md <= 45, SKILL.md < 35, .agents/skills == .claude/skills)
   python .agents/skills/web-and-code-delivery/scripts/verify_project.py --self-check

   # Scoped check (e.g., WordPress child theme or subfolder)
   python .agents/skills/web-and-code-delivery/scripts/verify_project.py --scope wp-content/themes/flatsome-child

   # Guard root ledgers during Worker subagent runs
   python .agents/skills/web-and-code-delivery/scripts/verify_project.py --subagent-check
   ```
