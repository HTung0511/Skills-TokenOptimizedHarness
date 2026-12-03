---
name: multi-job-orchestration
description: Use only when explicitly requested for large, multi-file projects (>3 files) or high-risk workflows requiring isolated stages and roles (Curator, Planner, Executor, QA, Reporter).
---

# Multi-Job Orchestration Protocol

Estimate scope upfront, split into atomic tasks, and execute strictly across 5 isolated stages:

## Stage 1: Research & Curation
- **Curator:** Label sources (`MANDATORY` vs `REFERENCE`) and rebuild clean workspace state.
- Dismiss any temporary critic immediately after cross-checking; never spawn a third agent.

## Stage 2: Planning
- **Planner:** Pin exact branch/version, split scope into atomic tasks, and halt for user `"OK"`.
- **Conflict Checker (separate session):** Cross-check `slides <-> report <-> artifacts` and present 2–3 options on discrepancies.
- **Gate:** Never self-approve or execute without explicit user `"OK"`.

## Stage 3: Execution
- **Executor:** Implement approved scope only with minimal, maintainable diffs.
- Never add unrequested scripts/audits or re-run heavy pipelines without permission; log `"Completed X, commit Y"` per task.

## Stage 4: Verification
- **QA:** Produce the 3-column audit table with explicit coverage metrics (content/logic first, UI second).
- **Gate:** Run one bounded check pass, stop, and wait for user approval before Stage 5.

## Stage 5: Reporting
- **Reporter:** Deliver concise handover notes (changes, commit hash, checks run, pending items) and update `TASKS.md`.
