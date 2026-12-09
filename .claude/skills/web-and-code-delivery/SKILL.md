---
name: web-and-code-delivery
description: Use when building, modifying, debugging, or deploying non-WordPress web apps and software. Do not use for WordPress/WooCommerce — delegate to wp-* pack.
---

# Web & Code Delivery Protocol

## 1. Pre-Code Safety
- **Repo Map First:** Inspect directory tree and entry points/symbols before reading full source files in JS/Python/C++ projects.
- Surface assumptions, inspect `git status`/branch/dependencies, and stop on conflicting requirements.
- Touch only requested files; ask the user for a clean commit or local backup (never auto-run `git add`/`commit`/`push`) before multi-file edits.
- Never modify `.env` secrets, production DBs, or existing test assertions without explicit authorization.

## 2. Implementation Standards
- Prefer simple, obvious solutions; keep functions modular (< 40 lines) following project conventions.
- Wrap external APIs, file I/O, and DB queries in explicit error handling (`try/catch`) with clear fallbacks.
- Do not install new third-party packages without user approval.

## 3. Verification & Handover
- **Role-Aware Verification:** `Coordinator` runs `python .agents/skills/web-and-code-delivery/scripts/verify_project.py` (which already runs `tsc --noEmit` when `tsconfig.json` exists; fallback: `~/.claude/skills/web-and-code-delivery/scripts/verify_project.py`, or report `verify: SKIPPED (<reason>)`) + lint/build/test (exit `0`); `Workers` run file-scoped checks only.
- Verify web UI layout on both desktop and mobile viewports (`build pass != browser tested`).
- **Vietnamese Font & Headless Guard:** Put Vietnamese-capable primary fonts (`Be Vietnam Pro`, `Inter`, `system-ui`) before decorative ASCII fonts; serve previews with `Cache-Control: no-store`, `charset=utf-8`, and `?v=` cache-busting, verifying HTTP 200/MIME in headless Gate 4.
- **Image & UI Edge-Case Guard:** Require explicit `width`/`height` on raster `<img>` tags and test UI data edge cases (e.g., cross-category filters like `unisex`, empty states).
- Provide 3–5 bullet technical explanation after core code changes and update `TASKS.md` at major milestones.

## 4. Anti-Rationalization Table
| Excuse / Rationalization | Reality & Mandatory Action |
| :--- | :--- |
| "Tiny edit, no need to run `verify_project.py`." | Run `verify_project.py` every time before reporting done; zero exceptions. |
| "Still in progress, I'll update `TASKS.md` later." | Update `TASKS.md` immediately after any milestone or before session switch. |
| "The code is self-explanatory, skip explanation." | Always give a 3–5 bullet technical explanation after core code changes. |
