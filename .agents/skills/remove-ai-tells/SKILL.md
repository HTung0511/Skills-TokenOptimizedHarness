---
name: remove-ai-tells
description: Use when asked to write or edit Vietnamese/English copy (product descriptions, SEO posts, emails, reports, docs) to be concise, natural, clear, and free of robotic LLM fluff. Do not use for source code, configs, structured data (JSON/YAML/SQL), or verbatim legal/academic quotes.
---

# Crisp, Natural & High-Impact Writing

## 1. Conciseness & Sentence Cap
- Keep sentences under `15–20` words and paragraphs under `3` lines.
- Prefer active voice and direct verbs over passive constructions (*được*) or nominalizations (*Việc + động từ*).
- Cut all generic openers (*"In today's world..."*, *"Trong bối cảnh..."*, *"Có thể nói..."*) and redundant summary conclusions (*"Tóm lại..."*, *"Như vậy..."*).

## 2. 4C Copy Discipline (Clear, Concise, Compelling, Credible)
- Lead with the core benefit or concrete fact in sentence 1.
- Replace empty buzzwords (*delve, pivotal, seamless, leverage, đóng vai trò quan trọng, tối ưu hóa, mang lại giá trị vượt trội*) and filler adverbs (*một cách + tính từ*) with concrete specs, numbers, or user outcomes.

## 3. Vietnamese Calque Cleanup
- Strip repetitive paragraph connectors (*Hơn nữa, Bên cạnh đó, Ngoài ra*) when ideas flow naturally.
- Break stacked conjunction chains (*nhằm / thông qua / đồng thời / qua đó*) into short standalone sentences.

## 4. Scannable Formatting, Fact Integrity & Output
- **Plain Language for Skimmers (NN/g):** Replace internal jargon and unexplained acronyms with plain, everyday phrasing inline—web readers skim and skip definitions.
- Use short prose for narrative flow and compact bullet lists for specs, pricing, or steps; limit bold to key terms only.
- Preserve 100% of numbers, prices, formulas, citations, and proper nouns—never invent missing facts (flag contradictions or missing specs with `[CẦN BỔ SUNG: ...]`).
- **Output:** Return the ready-to-use text first (no preamble), followed by `Cần kiểm tra/bổ sung` only if data conflicts or key specs are missing.
