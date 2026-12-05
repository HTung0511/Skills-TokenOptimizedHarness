---
name: doc-and-knowledge-ops
description: Manage project documentation, context, and knowledge updates using index-first linking, superseded-state tracking, section-by-section co-authoring, and post-milestone rule patches.
---

# Doc & Knowledge Ops

- **Index-First & 4-Ledger Cap:**
  - Always inspect existing `README.md`, `SPEC.md`, `GLOSSARY.md`, `TASKS.md`, `WORKLOG.md`, and directory tree before creating new files.
  - Route `/grill-me` drafts and analysis outputs strictly into the 4 ledgers (`SPEC.md`, `TASKS.md`, `GLOSSARY.md`, `WORKLOG.md`) instead of creating new `.md` files.
  - Reference existing sections via relative Markdown links instead of duplicating content; never move or delete files without explicit user approval.
- **Disposition (`_archive/`):** Move obsolete drafts or notes into `_archive/` using English `YYYY-MM-DD-<topic>.md` (`kebab-case`, ASCII lowercase) after milestones. Enforce a **60-line cap** on `WORKLOG.md`: when exceeded, move older entries into `_archive/worklog-YYYY-MM.md`.
- **Supersede Stale Context & Epistemic Tags:**
  - Never leave conflicting versions or silently delete historical decisions; mark outdated entries in `SPEC.md` or `TASKS.md` as `[SUPERSEDED by <new-ref>]`.
  - Tag audit/research claims as `[VERIFIED]` (confirmed in local code/files/DB), `[REPORTED]` (external/third-party, unconfirmed locally), or `[UNVERIFIED]` (route into a local verification checklist instead of guessing).
- **Co-Authoring & Fresh Reader Check:**
  - Draft structured specs and reports section-by-section with user alignment.
  - Verify the final draft using a clean-context reader check to catch ambiguous wording or unstated assumptions.
- **Post-Milestone Knowledge Patch:**
  - After solving non-trivial bugs or completing milestones, propose a 1-2 line patch for `project-rule.md` or the relevant `SKILL.md` (apply only upon user approval).
