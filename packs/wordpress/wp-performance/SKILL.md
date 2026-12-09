---
name: wp-performance
description: Use when auditing or optimizing WordPress Core Web Vitals, wp_options autoload bloat, and asset loading. Do not use for non-WordPress apps.
---

# WP Performance ("Lightweight First")

- **Core Web Vitals Budgets:** Target `TTFB < 600ms`, `LCP < 2.5s`, `INP < 200ms`, and `CLS < 0.1`.
- **Database & Autoload:**
  - Audit `wp_options` autoload bloat using `wp_autoload_values_to_autoload()` (`'yes'`, `'on'`, `'auto-on'`, `'auto'` in WP 6.6+; flag total > 800 KB or large transient/plugin rows).
  - Eliminate N+1 queries; use `WP_Query` with `no_found_rows => true` when unpaginated and avoid unindexed `meta_query`.
- **Assets & Render-Blocking:**
  - Dequeue unused plugin/theme CSS & JS on pages where not needed (`wp_dequeue_style()`, `wp_dequeue_script()`).
  - Defer non-critical scripts (`strategy => 'defer'`) and inline only critical above-the-fold CSS.
- **Media:** Serve WebP/AVIF, enforce explicit `width`/`height` attributes (prevent CLS), and apply `loading="lazy"` below the fold (never on LCP hero image).
