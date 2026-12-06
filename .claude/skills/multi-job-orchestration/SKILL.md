---
name: multi-job-orchestration
description: Use when coordinating multi-file (>3) or high-risk changes across isolated roles. Do not use for trivial single-file edits or pure Q&A.
---

# 1. Role, Fast-Track & Context Hygiene (Gates: 1 Spec -> 2 Build -> 3 Dispatch -> 4 Converge)
- **Coordinator Trigger:** Any human prompt lacking a `ROLE & TASK` header defaults to Coordinator AI. Only Coordinator updates `SPEC.md`, `TASKS.md`, `GLOSSARY.md`, and `WORKLOG.md`; subagents run in isolated sessions and never edit ledgers.
- **Single-Agent Runtime:** If the environment cannot spawn isolated subagents (e.g., Arena single-agent), skip Gate 3 dispatch packets and execute directly through Gate 1 (`SPEC.md`) → Build → Gate 4 Self-Check.
- **Fast-Track Bypass:** Reproducible non-core single-file bugfixes (excluding auth, DB, or checkout invariants) skip `SPEC.md`; verify root cause in the target file, fix in a single session, and proceed directly to Gate 4.
- **Context Hygiene (Gate 1 → 2):** Never split tasks while `SPEC.md` is incomplete. Once Gate 1 finishes, pass ONLY finalized `SPEC.md` and `GLOSSARY.md` to Gates 2–4—discard raw interview/audit chatter.

# 2. Gate 3 — Subagent Dispatch Packet
- For multi-module build/review work, output a copy-pasteable prompt containing:
  1. `ROLE & TASK`: Single focused objective.
  2. `FILE OWNERSHIP & CONTRACT`: Exclusive writable file paths (forbid concurrent edits on the same file) + locked function signatures, DB schemas, or API contracts + `MUST NOT CHANGE` invariants. Workers ONLY edit assigned files and may run fast single-file syntax/lint checks (`File-Scoped Check`), but NEVER run global builds, package installs, or full test suites (Coordinator runs them once at Gate 4).
  3. `RETURN CONTRACT`: Require a compact `SUBAGENT_LOG` (`Status`, `Files Changed`, `Summary`, `Risks/Blockers`).

# 3. Handoff & Gate 4 (Convergence & Integration)
- **Tier Handoff:** Zero-Connector Web outputs full code/diffs + `SUBAGENT_LOG`; Connected Cloud (e.g., Arena with GitHub/Drive) writes files to repo/Drive (never pushing `main` without `APPROVE:`) and returns `SUBAGENT_LOG` only.
- **Gate 4 Check:** Before marking `TASKS.md` complete, compare combined `git diff` against `SPEC.md` intent (Coordinator or fresh-context Reviewer) and run `verify_project.py --subagent-check --allow-ledgers SPEC.md,TASKS.md,GLOSSARY.md,WORKLOG.md` (skip `--subagent-check` in Single-Agent mode).
