# AI Rules & Skills (Token-Optimized Multi-Agent Harness)

Lightweight, token-optimized Multi-Agent Harness for **Local IDEs** (Antigravity, Claude Code, OpenAI Codex CLI, Cursor, Windsurf), **Connected Cloud Agents** (Arena.ai with GitHub/Drive connectors), and **Zero-Connector Web Chat** (Self-Contained Mode).

## Repository Structure

- `AGENTS.md` (`<= 45` lines) — **Single Source of Truth** enforcing Capability-Flag Runtime Probe, Fast-Track single-file bugfix bypass, 4-Gate Coordinator workflow (Context → Build → Routing → Convergence), 4-Ledger Cap, English `kebab-case` naming, and Loop Breaker.
- `GEMINI.md` / `CLAUDE.md` — Minimal entrypoints pointing to `AGENTS.md` and skill directories.
- `sync.ps1` — Syncs `AGENTS.md` and `.agents/skills/` to local `.claude/skills/` and global `%USERPROFILE%\.gemini\` & `%USERPROFILE%\.claude\` (prunes local orphans by default; pass `-PruneGlobal` to prune global skill folders).
- `push.ps1` / `push.bat` — Manual user-invoked sync, stage, `verify_project.py --self-check` gate, audit-trail commit, and push utility (logs to `logs/push.log`).
- `templates/` — Standardized project starters: `SPEC.md`, `TASKS.md`, `GLOSSARY.md`, `WORKLOG.md`, and `project-rule.md`.
- `.agents/rules/project-rule.md` — Active workspace guardrails for maintaining this harness repo.
- `.agents/skills/` (10 Core Skills + active Stack Pack, `< 35` lines each, mirrored to `.claude/skills/`):
  - **Core & Orchestration (10 Skills):**
    - `environment-and-connector-ops`, `multi-job-orchestration`, `doc-and-knowledge-ops`, `grill-me`, `research-and-defense`, `web-and-code-delivery`, `frontend-ui-design`, `remove-ai-tells`, `luxury-product-copywriting`, `security-audit-guard`.
  - **Stack Packs (`packs/`, 9 Pack Skills):**
    - `wordpress` (5 skills): `wordpress-architect-and-developer`, `wp-audit-and-inventory`, `wp-performance`, `wp-lightweight-ui-standards`, `wp-qa-testing`.
    - `nextjs-fullstack` (4 skills): `ts-nextjs-fullstack`, `db-drizzle-realtime`, `storage-r2-presigned`, `cloudflare-edge-ops`.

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
