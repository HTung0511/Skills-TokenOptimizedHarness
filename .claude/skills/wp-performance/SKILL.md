---
name: wp-performance
description: Enforce WordPress Core Web Vitals budgets, audit slow DB queries and wp_options autoload bloat, dequeue render-blocking assets, and optimize media.
---

# WP Performance ("Lightweight First")

- **Core Web Vitals Budgets:** Target `TTFB < 600ms`, `LCP < 2.5s`, `INP < 200ms`, and `CLS < 0.1`.
- **Database & Autoload:**
  - Audit `wp_options` for `autoload = 'yes'` bloat (flag total autoload > 800 KB or large transient/plugin rows).
  - Eliminate N+1 queries; use `WP_Query` with `no_found_rows => true` when unpaginated and avoid unindexed `meta_query`.
- **Assets & Render-Blocking:**
  - Dequeue unused plugin/theme CSS & JS on pages where not needed (`wp_dequeue_style()`, `wp_dequeue_script()`).
  - Defer non-critical scripts (`strategy => 'defer'`) and inline only critical above-the-fold CSS.
- **Media:** Serve WebP/AVIF, enforce explicit `width`/`height` attributes (prevent CLS), and apply `loading="lazy"` below the fold (never on LCP hero image).
