---
name: research-and-defense
description: Use when analyzing datasets, verifying experimental numbers, writing academic/project reports, or building presentation slides and Q&A scripts. Do not use for routine web UI styling or simple coding tasks.
---

# Research & Defense Protocol

## 1. Source Separation
- Label all inputs immediately: `[MANDATORY SOURCE]`, `[IMPLEMENTATION REPO]`, `[REFERENCE]`.
- Tag claims epistemically: `[VERIFIED]` (confirmed in local code/files/DB), `[REPORTED]` (external/third-party, unconfirmed locally), or `[UNVERIFIED]` (route into a local verification checklist instead of guessing).
- Reconstruct state from raw sources after sandbox resets; never trust cached `/tmp` memory.
- If a `[REFERENCE]` fails to load, proceed strictly with `[MANDATORY SOURCE]` and state `"Missing X, no inference made."`
- Reject dark-pattern aggregator/checker sites with fabricated cross-scan logs or inflated scores; verify claims against primary benchmarks.
- **Parallel Tracks:** Cap parallel research subagents at `3–5` non-overlapping tracks (`8–12` tool/search steps per track; fall back to direct sequential search if subagent tools are unavailable) and cancel stalled straggler tracks rather than blocking synthesis.

## 2. Number Integrity
- Extract metrics strictly from raw artifacts (CSVs, run logs, notebook outputs); ignore intermediate summaries.
- Verify values directly; if `grep` finds no match, treat the claim as non-existent.
- Never round, alter, or hide unfavorable metrics, and never insert placeholders like `[fill here]`.
- Use `"Bảng n"` / `"Hình n"` captions; move full hashes and raw logs to the Appendix.

## 3. Audit & Slide Sync
- Run one verification pass using a 3-column table (`Match / Mismatch / Unverified` | source path | true value) with exact coverage (e.g., `"8/20"`).
- Copy numbers verbatim from report to slides with artifact citations.
- **Hard Stop:** On any report/slide/artifact mismatch, halt immediately, list 2–3 options, and wait for approval.
- Include a brief `Unresolved` section whenever primary sources conflict or data remains missing.
- Write Q&A/scripts in natural domain language; omit basic definitions and meta-labels.
