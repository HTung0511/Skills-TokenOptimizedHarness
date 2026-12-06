---
name: wp-audit-and-inventory
description: Use when triaging WordPress architecture, templates, plugins, and enqueued assets before editing. Do not use for non-WordPress sites.
---

# WP Audit & Inventory

- **Project Triage:**
  - Inspect `wp-config.php` (`WP_DEBUG`, `WP_CACHE`, DB prefix), PHP version, and active Child/Parent themes.
  - Classify architecture: Classic Theme, Block Theme/FSE (`theme.json`, `templates/*.html`), or Page Builder (Flatsome, Elementor, Bricks, Divi).
  - List active plugins and flag redundant, overlapping, or heavy plugins.
- **Per-Page Asset & Template Inventory:**
  - Map the active template hierarchy (`page.php`, `single.php`, `archive.php`, custom templates) for target URLs.
  - Inventory shortcodes, widgets, and blocks used on target pages.
  - Trace `wp_enqueue_script()` / `wp_enqueue_style()` handles and flag unused global CSS/JS loaded on pages that do not need them.
- **Pre-Edit Output:** Produce a concise inventory table (Template, Builder/Blocks, Bloat/Unused Assets) before writing any code (**Fast-Track:** 1-file CSS/text fixes skip full inventory and verify Child Theme + enqueue order only).
