---
name: cloudflare-edge-ops
description: Use when building, configuring, or deploying Cloudflare Workers, Pages, D1, KV, R2, Durable Objects, or Wrangler bindings/secrets. Do not use for WordPress/PHP or non-Cloudflare Docker/VPS setups.
---

# Cloudflare Edge Ops

## 1. Workers, Frameworks & Bindings
- Configure bindings (`R2`, `D1`, `KV`, `DO`) in `wrangler.jsonc` and generate strict `Env` types via `npx wrangler types` instead of hand-writing `env` interfaces.
- Store secrets via `wrangler secret put` (prod) and `.dev.vars` (local, gitignored); never commit secrets to `wrangler.jsonc`.
- Avoid Node.js-only APIs unless `nodejs_compat` is enabled; keep edge handlers stateless and deploy Next.js via OpenNext/Workers (not deprecated `next-on-pages`).

## 2. Durable Objects, D1 & R2 Edge Rules
- Use Durable Objects for stateful realtime rooms/WebSockets with transactional storage/SQLite and socket cleanup.
- Apply D1 migrations via `wrangler d1 migrations apply`.
- Bind R2 via `env.BUCKET` in Workers or short-lived Presigned `PUT` URLs from browsers.
