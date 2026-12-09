---
name: db-drizzle-realtime
description: Use when designing Drizzle ORM schemas (Turso/libSQL or PostgreSQL), migrations, or realtime subscriptions with Optimistic UI. Do not use for WordPress/MySQL or static sites.
---

# Drizzle ORM, Turso/Postgres & Realtime

## 1. Schema & Migrations
- Define tables in `src/db/schema.ts` using Drizzle ORM (`sqliteTable` for `@libsql/client/web` Turso or `pgTable` for PostgreSQL) with explicit primary keys.
- Use `drizzle-kit generate` and `drizzle-kit migrate` for schema changes; never edit production DBs manually.
- Enforce explicit foreign keys (`references(() => ..., { onDelete: 'cascade' })`) on relational tables.

## 2. Example Indexes & Pagination (e.g., `tasks`, `messages`, `attachments`)
- Example `tasks`: composite indexes on `(projectId, status)` and `(assigneeId, updatedAt)`.
- Example `messages`: composite index on `(channelId, createdAt)` + cursor-based pagination.
- Example `attachments`: indexes on `(entityType, entityId)` and `(uploaderId, createdAt)`.

## 3. Realtime & Optimistic UI
- Scope realtime subscriptions to active room/channel IDs inside `useEffect` and always return a cleanup/unsubscribe function.
- Apply Optimistic UI updates immediately keyed by `tempId`, then reconcile with server record or roll back cleanly on error.

## 4. Verification
- Run `npx tsc --noEmit` and verify migration SQL + `verify_project.py` before reporting done.
