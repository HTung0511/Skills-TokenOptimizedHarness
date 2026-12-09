---
name: ts-nextjs-fullstack
description: Use when building TypeScript, Next.js App Router, shadcn/ui, or Cloudflare R2 upload features. Do not use for WordPress/PHP sites or pure static HTML/CSS prototypes.
---

# TypeScript & Next.js Fullstack

## 1. TypeScript & Validation
- Enforce `strict: true` in `tsconfig.json`; forbid `any` (use `unknown` + narrowing).
- Validate all API routes, Server Actions, and Form inputs with `zod` schemas before processing.
- Return typed error payloads (`400`/`401`/`403`/`500`) without leaking stack traces or secrets.

## 2. UI & Component Standards
- Pair `shadcn/ui` primitives (`src/components/ui/`) with `frontend-ui-design` tokens and contrast rules.
- Keep Server Components as default; add `'use client'` only for interactive leaf components.
- Handle loading, empty, and error states explicitly in every data-fetching view.

## 3. Cloudflare R2 Presigned Uploads
- **Server:** Validate MIME type and max file size, then sign `PutObjectCommand` with short expiry (`<= 300s`).
- **Client:** Upload directly to R2 via `PUT` using the presigned URL (never proxy large binaries through Next.js API).
- **Persistence:** Persist only the verified R2 object key and metadata in the database after upload confirmation.

## 4. Verification
- Run `npx tsc --noEmit` and `verify_project.py` (exit code `0`) before reporting completion.
