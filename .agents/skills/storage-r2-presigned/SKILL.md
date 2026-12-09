---
name: storage-r2-presigned
description: Use when implementing Cloudflare R2 direct browser uploads via presigned PUT URLs and attachment persistence. Do not use for WordPress media uploads or local-only static files.
---

# Cloudflare R2 Presigned Uploads

## 1. Server-Side Presign Endpoint
- Verify user session/permissions before issuing any upload URL.
- Validate `fileName`, `mimeType` (strict allowlist), and `fileSize` (max cap) with `zod`.
- Generate a server-side UUID object key (never trust raw client paths); lock `ContentType` and `ContentLength` on `PutObjectCommand` (`expiresIn: 120`; use `aws4fetch` or `nodejs_compat` in Workers).

## 2. Direct Browser Upload & CORS
- Configure R2 bucket CORS to allow `PUT` from the app origin with `Content-Type` header.
- Upload directly from browser to R2 via `PUT` using the presigned URL (never proxy file binaries through Next.js serverless routes).

## 3. DB Persistence & Verification
- Persist the record in `attachments` only after `PUT` succeeds and `HeadObjectCommand` verifies object ownership/size.
- Run `npx tsc --noEmit` and `verify_project.py` before reporting completion.
