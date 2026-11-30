---
name: research-and-defense
description: Use when analyzing datasets, verifying experimental numbers, writing academic/project reports, or building presentation slides and Q&A scripts. Do not use for routine web UI styling or simple coding tasks.
---

# Research, Data Integrity & Defense Protocol

## 1. Source Separation & Recovery
- Classify all inputs immediately into three labels: `[MANDATORY SOURCE]`, `[IMPLEMENTATION REPO]`, and `[REFERENCE]`.
- Reconstruct sources from scratch if the sandbox resets (re-clone repo, re-extract PDFs); never trust cached `/tmp` memory.
- If a `[REFERENCE]` file fails to load, proceed strictly using `[MANDATORY SOURCE]` and explicitly report `"Missing X, no inference made."`

## 2. Zero-Tolerance Number Integrity
- Extract every metric directly from raw repository artifacts (CSV outputs, run logs, notebook outputs). Never trust intermediate summary files.
- Verify numbers by substituting values and checking boundary conditions; if `grep` finds no match, treat the claim as non-existent.
- Never round, alter, or hide unfavorable metrics (e.g., `-19.49%`). Never insert placeholders like `[fill here]`.
- Format academic captions strictly as `"Bảng n"` and `"Hình n"`. Place full hashes and raw run logs only in the Appendix, never in the main body.

## 3. Audit Table & Slide Synchronization
- Verify data in a single pass using a 3-column table: `Match / Mismatch / Unverified` + exact source path + true value. State exact coverage (e.g., `"Verified 8/20 items"`).
- Copy numbers verbatim from the final report to slides; attach the artifact source to every metric.
- **Hard Stop:** If any slide number conflicts with the report or artifact, stop immediately, list 2–3 resolution options, and wait for user approval.
- Write presentation scripts and Q&A guides in natural language for domain experts (omit basic definitions like `(train)`, SMOTENC, or SHAP, and strip meta-labels like `(required)`).