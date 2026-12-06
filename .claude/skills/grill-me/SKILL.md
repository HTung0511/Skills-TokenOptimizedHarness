---
name: grill-me
description: Interview the user one question at a time about a decision, plan, or idea, logging every answer immediately to a markdown file. Use when asked to "grill me", "phỏng vấn mình", or clarify a major decision before implementation.
---

# Grill Me (One-Question-at-a-Time Interview)

- Communicate in Vietnamese using `"mình"` / `"bạn"` unless requested otherwise.
- Read `CLAUDE.md` / `AGENTS.md` and relevant files first so you never re-ask known facts.
- **No Folder-Name Guessing:** Never infer or assume project domain/purpose solely from folder or repository names when the workspace is empty—ask first.
- **Pre-flight Reality Check:** In the first 1-2 questions, challenge unverified premises and flag risky assumptions needing a quick prototype/test before locking details.
- **Interview & Logging:**
  - Create `_archive/YYYY-MM-DD-<topic>.md` in English `kebab-case` (add time suffix if it already exists; never overwrite, never use Vietnamese folder/file names). Write header (topic, date, goal, empty `Việc còn bỏ ngỏ`), state the path in 1 line, then ask Question 1.
  - Ask one focused question at a time. After every answer (mandatory before next question), append the Q&A, decisions, and open items; report immediately if file write fails.
- **State Tags (`SPEC.md` & `GLOSSARY.md`):**
  - Mark confirmed decisions as `[LOCKED]` and tentative/unverified items as `[ASSUMPTION]` (isolate in plan).
  - Require every `SPEC.md` to include **`Invariants (MUST NOT CHANGE)`** (existing URLs, DB schemas, APIs, or rules that must remain intact) and **`Out-of-Scope (Explicitly Excluded)`** (rejected features/tasks to prevent scope creep).
  - Update `GLOSSARY.md` (matching `templates/GLOSSARY.md`) when domain terms, tables, or core variables are finalized.
- **Unlock Key Protocol:**
  - Never silently alter `[LOCKED]` items.
  - When the user requests changing a `[LOCKED]` item, list impacted files/tasks first and require the explicit key `UNLOCK: [Item] -> [New Value]` before updating `SPEC.md`, logging a 1-line changelog entry, and adjusting `TASKS.md`.
- **Delta-Update Mode:** When requirements shift, preserve unaffected `[LOCKED]` items and re-interview only impacted sections.
- When resolved, summarize key decisions and confirm next steps.
