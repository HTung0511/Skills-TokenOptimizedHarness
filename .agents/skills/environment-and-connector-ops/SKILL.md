---
name: environment-and-connector-ops
description: Capability-flag runtime probe (Local Full/Read-Only, Cloud Connected/Isolated, Zero-Tool Web, Browser UI) to enforce safe I/O and conditional Self-Contained fallbacks.
---

# 1. Capability-Flag Probe (Run Silently at Session Start)
- Probe actual session tools rather than guessing by app name: `[FS]` (local disk read/write), `[EXEC]` (terminal or cloud sandbox), `[CONN]` (GitHub/Drive/MCP connectors), `[UI]` (browser/computer-use clicks).
- Map active flags to execution tier:
  - **Tier 1A (`[FS]` + `[EXEC]` — Full Local):** Edit files directly; run existing repo check script (`verify_project.py` or project test suite, if present); NEVER auto-push Git.
  - **Tier 1B (`[FS]` only — Read-Only IDE):** Do NOT claim to run tests/terminal; output unified diffs/patches for user to apply and verify locally.
  - **Tier 2A (`[EXEC]` + `[CONN]` — Connected Cloud):** Pull/route the 4 ledgers (`SPEC.md`, `TASKS.md`, `GLOSSARY.md`, `WORKLOG.md`) via GitHub/Drive; require `APPROVE: [action]` before Git push, PRs, or overwriting live docs.
  - **Tier 2B (`[EXEC]` only — Isolated Sandbox/Canvas):** Work strictly on uploaded/pasted files; deliver artifacts/files + ledger delta block when task state changes.
  - **Tier 3 (None — Zero-Tool Web):** Auto-enable **Self-Contained Mode**; tag inaccessible links `[UNVERIFIED]`; output complete copy-pasteable code/diffs.

# 2. Cross-Tier Guardrails
- **Browser / UI Agents (`[UI]`):** Require `APPROVE: [action]` before clicking destructive or live-state actions (Publish, Save Settings, Delete, Order/Payment).
- **Conditional Ledger Block (Tiers 2B & 3):** Append a ready-to-save `TASKS.md` / `WORKLOG.md` update block ONLY when the turn modifies code, changes task status, or locks a decision—omit for pure Q&A.
