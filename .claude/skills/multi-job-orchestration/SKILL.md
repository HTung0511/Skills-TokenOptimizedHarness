---
name: multi-job-orchestration
description: Use when executing large, multi-file projects or high-risk workflows that require splitting work into isolated stages and independent roles (Curator, Planner, Executor, QA, Reporter) to prevent context drift and token exhaustion.
---

# Multi-Job Orchestration Protocol

When a task spans multiple modules or risks high token consumption, estimate scope upfront, split into small tasks, and execute strictly across 5 isolated stages:

## Stage 1: Research & Ideation
- **Source Curator:** Label sources (`MANDATORY` vs `REFERENCE`).
- **Recovery Agent:** Rebuild clean workspace state and document every file origin.
- **Rule:** Do not spawn a third agent; dismiss any temporary critic immediately after cross-checking.

## Stage 2: Planning & Task Splitting
- **Planner:** Identify exact branch/version, define scope, split into atomic tasks, and halt for user `"OK"`.
- **Conflict Checker (Separate session/prompt):** Cross-check `slides <-> report <-> artifacts` and present 2–3 options for any discrepancy.
- **Gate:** Planner must never self-approve or execute without explicit user `"OK"`.

## Stage 3: Execution
- **Executor:** Implement only the approved scope using minimal, maintainable changes.
- **Hard Constraints:** Do not add unrequested scripts/audits. Do not re-run heavy models, notebooks, or pipelines if reading artifacts suffices—ask permission first. Log a milestone after each task (`"Completed X, commit Y"`).

## Stage 4: Verification
- **QA:** Produce the 3-column verification table with explicit coverage metrics.
- **Risk Triage:** Prioritize content/logic integrity first, UI/interaction second (`build pass != browser tested`).
- **Gate:** Run one bounded check pass and stop. User must approve the audit table before Stage 5.

## Stage 5: Reporting & Presentation
- **Reporter:** Deliver concise handover notes (changes made, commit hash, tests executed, pending checklist).
- **Slide Builder & Storyteller:** Sync verbatim numbers with sources and draft Q&A scripts.
- **Consistency Checker:** Perform final `slide <-> report <-> artifact` check before delivery.