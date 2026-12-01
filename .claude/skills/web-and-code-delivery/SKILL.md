---
name: web-and-code-delivery
description: Use when building, modifying, debugging, or deploying websites and software applications. Enforce concrete coding standards, automated checks, and UI verification.
---

# Web & Code Delivery Protocol

## 1. Pre-Code Safety & Scope
- Inspect `git status`, active branch, and project dependencies before writing code.
- Create a clean commit or backup copy before modifying multiple files.
- Never modify `.env` secrets, production databases, or existing test assertions without explicit authorization.

## 2. Concrete Implementation Standards
- Keep functions modular (target under 40 lines per function) and follow existing project naming conventions.
- Wrap all external API calls, file I/O, and database queries in explicit error handling (`try/catch`) with clear fallback states.
- Do not install new third-party packages unless approved by the user.

## 3. Verification Before Handover
- Run `python .agents/skills/web-and-code-delivery/scripts/verify_project.py` (checking staged `.env` files, 0-byte files, and JSON/HTML syntax) and confirm exit code `0` before reporting completion.
- Run the project's syntax check, linter, and build/test command (e.g., `npm run build`, `pytest`) and confirm exit code `0`.
- For web UI changes, verify layout responsiveness across both desktop and mobile viewports; never equate a successful build with browser verification.
- Provide a concise handover summary listing modified files, commands run, and any remaining limitations.