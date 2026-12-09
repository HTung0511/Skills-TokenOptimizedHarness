---
name: wp-qa-testing
description: Use after WordPress edits to verify responsive breakpoints, console/network health, and Core Web Vitals. Do not use for non-WordPress projects.
---

# WP QA & Testing

- **Responsive Check:** Verify layout, typography, and overflow at Desktop (`1440px`), Tablet (`768px`), and Mobile (`375px`) breakpoints.
- **Console & Network:** Confirm zero JS runtime errors, zero 404s for enqueued CSS/JS/fonts, and zero mixed-content warnings.
- **Performance Impact:** Re-check LCP, CLS, and total transferred page weight; ensure no render-blocking regressions were introduced.
- **Workspace Verification:** Run global `verify_project.py --scope <child-theme-or-plugin>` (when applicable) and report exact pass/fail results; if browser, `php`, or egress is unavailable, report `verify: SKIPPED (<reason>)` + `[UNVERIFIED]` instead of claiming pass.
