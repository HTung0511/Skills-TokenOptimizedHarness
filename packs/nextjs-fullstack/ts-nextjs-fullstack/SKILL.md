---
name: ts-nextjs-fullstack
description: Use when building TypeScript, Next.js App Router, React + Vite + Hono, Zod, or shadcn/ui features. Do not use for WordPress/PHP sites or pure static HTML/CSS prototypes.
---

# TypeScript, Next.js & Vite + Hono

## 1. TypeScript & Validation
- Enforce `strict: true` and `noUncheckedIndexedAccess: true` in `tsconfig.json`; forbid `any` (use `unknown` + narrowing).
- Share `zod` schemas (`z.infer<typeof Schema>`) across client forms and server APIs (Next.js Route Handlers/Server Actions or Hono routes).
- Return structured mutation errors (`{ ok: false, code, message, fieldErrors? }`) with `400`/`401`/`403`/`500`; never leak stack traces.

## 2. UI, Forms & Components
- Build forms with `react-hook-form` + `@hookform/resolvers/zod`, `shadcn/ui` (`src/components/ui/`), and Tailwind CSS paired with `frontend-ui-design` tokens.
- In Next.js App Router, keep Server Components as default; add `'use client'` only on interactive leaf components.
- Handle loading, empty, and error states explicitly in every data-fetching view.

## 3. Verification
- Run `npx tsc --noEmit` and `verify_project.py` (exit code `0`) before reporting completion.
