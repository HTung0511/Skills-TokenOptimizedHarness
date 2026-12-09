---
name: db-drizzle-realtime
description: Use when designing Drizzle ORM schemas, Turso/libSQL migrations, or realtime channel subscriptions with Optimistic UI. Do not use for WordPress/MySQL or static sites.
---

# Drizzle ORM, Turso & Realtime

## 1. Schema & Migrations (`@libsql/client/web`)
- Define all tables in `src/db/schema.ts` using Drizzle ORM (`sqliteTable`) with explicit primary keys.
- Use `drizzle-kit` (`generate` / `migrate`) for schema changes; never edit production DBs manually.
- Enforce explicit foreign keys (`references(() => ..., { onDelete: 'cascade' })`) on relational tables.

## 2. Required Indexes (`tasks`, `messages`, `attachments`)
- `tasks`: add composite indexes on `(projectId, status)` and `(assigneeId, updatedAt)`.
- `messages`: add composite index on `(channelId, createdAt)` for paginated timeline queries.
- `attachments`: add index on `(entityType, entityId)` and `(uploaderId, createdAt)`.

## 3. Realtime & Optimistic UI
- Subscribe to realtime channels inside `useEffect` and always return a cleanup/unsubscribe function.
- Apply Optimistic UI updates immediately on user action, keyed by temporary client ID.
- On server/network error, roll back the optimistic state cleanly and surface a clear toast/error.

## 4. Verification
- Run `npx tsc --noEmit` and verify migration SQL + `verify_project.py` before reporting done.
