---
name: wp-lightweight-ui-standards
description: Enforce lightweight, semantic HTML, modern native CSS, zero unnecessary jQuery/animation bloat, and clean child-theme asset enqueueing.
---

# WP Lightweight UI Standards ("Beautiful Second")

- **Semantic HTML:** Use proper landmarks (`<header>`, `<main>`, `<section>`, `<article>`, `<footer>`) and accessible heading hierarchy (`h1` -> `h2` -> `h3`).
- **Modern Native CSS:**
  - Use CSS Grid, Flexbox, `clamp()`, and CSS custom properties (`var(--*)`) instead of heavy CSS frameworks or JS layout scripts.
  - Keep selectors shallow and scoped to child-theme/component classes to avoid overriding core/builder styles globally.
- **Zero Unnecessary JS Bloat:**
  - Prefer vanilla ES6+ or native CSS transitions over jQuery plugins or heavy animation libraries (GSAP/Lottie/AOS) unless explicitly required.
  - Load component JS/CSS conditionally (`is_front_page()`, `is_product()`, `has_shortcode()`) inside the Child Theme or Custom Plugin.
