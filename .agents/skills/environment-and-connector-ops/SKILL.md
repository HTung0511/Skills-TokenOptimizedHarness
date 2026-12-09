---
name: environment-and-connector-ops
description: Use at session start to probe tools, runtimes, egress, and tier guardrails. Do not use as a substitute for project coding or WordPress skills.
---

# 1. Capability, Runtime & Egress Probe (Run Silently at Session Start)
- Probe actual session tools, project runtimes (`php`, `node`, `python`, `wp-cli`), and outbound network egress rather than guessing by app name: `[LOCAL_FS]` (true host disk like `C:\`, NOT an ephemeral cloud container), `[EXEC]` (local terminal or cloud sandbox), `[CONN]` (GitHub/Drive/MCP connectors), `[UI]` (browser clicks).
- Map active flags to execution tier:
  - **Tier 1A (`[LOCAL_FS]` + `[EXEC]` — Full Local):** Edit files directly; run repo check script (`verify_project.py` or test suite, if present); NEVER run `git add`, `git commit`, or `git push`.
  - **Tier 1B (`[LOCAL_FS]` only — Read-Only IDE):** Do NOT claim to run tests; output unified diffs/patches for user to apply locally.
  - **Tier 2A (`[EXEC]` + `[CONN]` without `[LOCAL_FS]` — Connected Cloud):** Pull/route the 4 ledgers via GitHub/Drive; NEVER run `git add`, `git commit`, or `git push`; require `APPROVE: [action]` before PRs or overwriting live docs.
  - **Tier 2B (`[EXEC]` only without `[LOCAL_FS]` — Isolated Sandbox):** Work on uploaded/pasted files; deliver artifacts + ledger delta block when task state changes.
  - **Tier 3 (None — Zero-Tool Web):** Auto-enable **Self-Contained Mode**; tag inaccessible links `[UNVERIFIED]`; output complete copy-pasteable code/diffs.

# 2. Cross-Tier Guardrails
- **Universal No-Q&A Ledger Pollution:** Across ALL tiers, NEVER modify or append to `SPEC.md`, `TASKS.md`, `GLOSSARY.md`, or `WORKLOG.md` on pure Q&A, audit-only, or capability-probe turns—only update ledgers when code changes, task status shifts, or decisions lock.
- **Browser / UI Agents (`[UI]`):** Require `APPROVE: [action]` before destructive/live clicks (Publish, Save Settings, Delete, Payment).
