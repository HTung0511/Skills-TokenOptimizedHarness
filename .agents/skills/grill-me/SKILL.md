---
name: grill-me
description: Interview the user one question at a time about a decision, plan, or idea, logging every answer immediately to a markdown file. Use when asked to "grill me", "phỏng vấn mình", or clarify a major decision before implementation.
---

# Grill Me (One-Question-at-a-Time Interview)

- Communicate in Vietnamese using `"mình"` / `"bạn"` unless the user requests otherwise.
- Read `CLAUDE.md` / `AGENTS.md` and relevant files first so you never re-ask known facts.
- Create `phong-van/YYYY-MM-DD-chu-de.md` (add time suffix if it already exists; never overwrite).
- Write header (topic, date, goal, empty `Việc còn bỏ ngỏ` section), state the file path in 1 line, then ask Question 1.
- **After every answer (mandatory before next question):**
  - Append the question, confirmed decisions (keep exact phrasing when critical), and open items with potential owners.
  - If a new answer supersedes an old one, update the summary and note the change while keeping the original record.
  - If file write fails, report immediately and do not continue as if saved.
- Never ask multiple questions at once; keep each question focused and concise.
- When resolved, summarize key decisions in the file and confirm next steps.
