---
name: frontend-ui-design
description: Use when designing or redesigning web interfaces, landing pages, or visual layouts (HTML/CSS/React or WordPress themes). Do not use for backend APIs, database logic, or pure PHP/performance audits.
---

# Frontend UI Design

## 1. Visual Direction & Color
- Derive the palette from the subject instead of defaulting to generic beige/terracotta or dark-slate/neon-purple.
- Keep desktop navigation on a single compact line with strong brand presence.
- Define clean theme tokens meeting WCAG AA `4.5:1` text contrast.

## 2. Opening Viewport & Layout
- Open directly into live content/controls for blogs, docs, dashboards, and tools (no `100vh` marketing hero).
- For hero-led pages, use full-bleed or centered bold compositions (`<= 25` words supporting copy) instead of `50/50` split templates or bottom KPI/spec strips.

## 3. Typography & Motion
- Max `2` font families (use `font-variant-numeric: tabular-nums` instead of a 3rd monospace font) and max `3` body font-size steps below hero.
- Never use `< 13px` text above the fold; cap body prose at `<= 65ch`.
- Use explicit CSS transitions (`140ms-240ms`, never `transition: all`) and honor `@media (prefers-reduced-motion: reduce)`.

## 4. Anti-Clutter & Copy Hygiene
- No pre-heading eyebrow/kicker labels, no non-interactive decorative badges/chips, and no decorative `01`/`02` heading prefixes.
- Max `1` primary CTA per section (use tabs, segmented controls, or selects for options) and no nested card-in-card borders.
- **User-Centric Microcopy (NN/g):** Write all button labels, headings, placeholders, and error/cart feedback in plain, user-centric language—never internal maker jargon or unexplained acronyms.
- Write benefit-led headings without filler adjectives.
