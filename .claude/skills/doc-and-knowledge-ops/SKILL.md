---
name: doc-and-knowledge-ops
description: Use when managing project docs, ledgers, or knowledge updates with index-first linking. Do not use for pure Q&A or capability-probe turns.
---

# Doc & Knowledge Ops

- **Index-First & 4-Ledger Cap:**
  - Always inspect existing `README.md`, `SPEC.md`, `GLOSSARY.md`, `TASKS.md`, `WORKLOG.md`, and directory tree before creating new files.
  - Keep raw `/grill-me` Q&A transcripts in `_archive/` (or inline in chat when read-only/Tier 3); route only finalized decisions and task transitions into the 4 root ledgers (`SPEC.md`, `TASKS.md`, `GLOSSARY.md`, `WORKLOG.md`).
  - **Ad-Hoc User Docs:** Keep the 4-ledger cap at project root, but allow extra summaries/logs explicitly requested by the user and save them under `_archive/` by default.
  - Reference existing sections via relative Markdown links instead of duplicating content; never move or delete files without explicit user approval.
- **Disposition (`_archive/`):** Move obsolete drafts or notes into `_archive/` using English `YYYY-MM-DD-<topic>.md` (`kebab-case`, ASCII lowercase) after milestones. Enforce a **60-line cap** on `WORKLOG.md`: when exceeded, move older entries into `_archive/worklog-YYYY-MM.md`.
- **WORKLOG Discipline:** Do NOT modify `WORKLOG.md` on pure Q&A, audit-only, or capability-probe turns; update `WORKLOG.md` (keeping `<= 60` lines) only when code files change or `SPEC.md`/`TASKS.md` decisions lock.
- **Supersede Stale Context & Epistemic Tags:**
  - Never leave conflicting versions or silently delete historical decisions; mark outdated entries in `SPEC.md` or `TASKS.md` as `[SUPERSEDED by <new-ref>]`.
  - Update `[ASSUMPTION]` items in `SPEC.md` immediately when replaced during implementation; `GLOSSARY.md` may be skipped for tiny prototypes (< 5 files).
  - Tag audit/research claims as `[VERIFIED]` (confirmed in local code/files/DB), `[REPORTED]` (external/third-party, unconfirmed locally), or `[UNVERIFIED]` (route into a local verification checklist instead of guessing).
- **Co-Authoring & Fresh Reader Check:**
  - Draft structured specs and reports section-by-section with user alignment.
  - Verify the final draft using a clean-context reader check to catch ambiguous wording or unstated assumptions.
- **Post-Milestone Knowledge Patch:**
  - After solving non-trivial bugs or completing milestones, propose a 1-2 line patch for `project-rule.md` or the relevant `SKILL.md` (apply only upon user approval).
