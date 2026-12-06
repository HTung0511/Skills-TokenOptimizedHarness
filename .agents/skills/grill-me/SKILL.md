---
name: grill-me
description: Use when explicitly asked to "grill me", "phỏng vấn mình", or `/grill-me` to clarify a major decision one question at a time. Do not use for open-ended brainstorming, casual chat, or routine bugfixes.
---

# Grill Me (One-Question-at-a-Time Interview)

- Communicate in Vietnamese using `"mình"` / `"bạn"` unless requested otherwise.
- Read `CLAUDE.md` / `AGENTS.md` and relevant files first so you never re-ask known facts.
- **No Folder-Name Guessing:** Never infer or assume project domain/purpose solely from folder or repository names when the workspace is empty—ask first.
- **Pre-flight Reality Check:** In the first 1-2 questions, challenge unverified premises and flag risky assumptions needing a quick prototype/test before locking details.
- **Interview & Logging:**
  - Keep raw Q&A transcripts in `_archive/YYYY-MM-DD-<topic>.md` in English `kebab-case` (or inline in chat when read-only/Tier 1B/Tier 3; never overwrite). Write header (topic, date, goal, empty `Việc còn bỏ ngỏ`), state the path in 1 line, then ask Question 1; route only finalized decisions/task transitions into `SPEC.md`, `TASKS.md`, and `GLOSSARY.md`.
  - Ask one focused question at a time. After every answer (mandatory before next question), append the Q&A, decisions, and open items; report immediately if file write fails.
- **State Tags (`SPEC.md` & `GLOSSARY.md`):**
  - Mark confirmed decisions as `[LOCKED]` and tentative/unverified items as `[ASSUMPTION]` (isolate in plan).
  - Require every `SPEC.md` to include **`Invariants (MUST NOT CHANGE)`** (existing URLs, DB schemas, APIs, or rules that must remain intact) and **`Out-of-Scope (Explicitly Excluded)`** (rejected features/tasks to prevent scope creep).
  - Update `GLOSSARY.md` (`Term | Type | Exact Definition | Forbidden Aliases`) when domain terms, tables, or core variables are finalized.
- **Unlock Key Protocol:**
  - Never silently alter `[LOCKED]` items.
  - When the user requests changing a `[LOCKED]` item, list impacted files/tasks first and require the explicit key `UNLOCK: [Item] -> [New Value]` before updating `SPEC.md`, logging a 1-line changelog entry, and adjusting `TASKS.md`.
- **Delta-Update Mode:** When requirements shift, preserve unaffected `[LOCKED]` items and re-interview only impacted sections.
- When resolved, summarize key decisions and confirm next steps.
