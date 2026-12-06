---
name: wordpress-architect-and-developer
description: Use when building, debugging, or maintaining WordPress and WooCommerce themes or plugins. Do not use for non-WordPress web apps.
---

# 1. Pre-Edit Comprehension (Mandatory)
- Inspect `wp-config.php` (`WP_DEBUG`), PHP version, and `wp-content/themes/` vs `wp-content/plugins/`.
- Identify architecture: Classic Theme (`functions.php`, PHP templates), Block Theme/FSE (`theme.json`, `templates/*.html`), or Page Builder (Flatsome, Elementor, Bricks, Divi).
- Edit ONLY inside a **Child Theme** or **Custom Plugin**—never modify WordPress Core or Parent Theme files.
- Trace `add_action()` / `add_filter()` hooks and check plugin or CSS/JS overrides before coding (**Fast-Track:** 1-file CSS/text fixes skip full inventory and verify Child Theme + enqueue order only).

# 2. WordPress & WooCommerce Standards
- **Security:** Sanitize inputs (`sanitize_text_field()`, `absint()`, `wp_kses_post()`); escape outputs (`esc_html()`, `esc_attr()`, `esc_url()`); verify nonces (`wp_nonce_field()`, `check_ajax_referer()`) and capabilities (`current_user_can()`); use `$wpdb->prepare()` for custom SQL.
- **Performance:** Load assets via `wp_enqueue_script()` / `wp_enqueue_style()` with conditional tags (`is_product()`, `is_page()`); optimize `WP_Query` (`no_found_rows => true` when unpaginated, avoid heavy `meta_query`).
- **WooCommerce (HPOS):** Use CRUD APIs (`wc_get_product()`, `wc_get_order()`, `$order->get_meta()`, `$order->update_meta_data()` + `$order->save()`) and `FeaturesUtil::declare_compatibility('custom_order_tables', __FILE__, true)` instead of direct `wp_posts` / `wp_postmeta` queries.

# 3. Delivery & Safety
- Output exact file path, original snippet, and replacement snippet; require a verified backup before modifying DB, `.htaccess`, or `wp-config.php`.
- **Verification:** Run global `verify_project.py --scope wp-content/themes/<child>` (with `PHP_BIN` if configured; tag PHP `[UNVERIFIED]` when `php` is missing).
- **Headless / Code-Only Fallback:** When `php` is missing in a cloud sandbox, hand off multi-file WordPress builds to Tier 1A (LocalWP); for small/isolated deliverables, build an upload-ready child-theme or plugin folder, tag PHP execution `[UNVERIFIED]`, and hand off for manual upload via `wp-admin`/FTP.
- Apply edits locally only; never auto-push to Production or Git without explicit user testing and approval.
