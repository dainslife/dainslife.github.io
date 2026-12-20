---
layout: post
lang: en
title: "AI News Digest — 2026-12-11"
date: 2026-12-11 09:00:00 +09:00
permalink: /ai-news/en/2026-12-11/
description: "OpenAI launches GPT-6.3 Astra and retires older models, while new coding-agent tools and organize-gui notes round out the issue."
type: digest
---

## 1. Model Releases
- 🔥 [OpenAI launches GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) — Flagship. **Understands audio and video directly**, adds a long-running task mode. 67.3% on Terminal-Bench 4.1. ([GeekNews](https://news.hada.io/topic?id=38823))
  - Third-party evaluation: Artificial Analysis Intelligence Index **64 points (2nd place)** — one point below Claude Fable 5.2, but **the cost per task is about 1/4**. ([artificialanalysis](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)) — A case where the 12/9 rumor was actually confirmed.
- [Mistral AI 24B multimodal embedding model](https://af.net/realtime/ai-model-releases-december-2026/) — Open weights (Apache 2.0), image search R@1 80.2.
- [BeevR December roundup](https://beevr.ai/blog/ai-model-releases-december-2026) — 18 releases in total from 12/1–11, with no new entries in the Anthropic, OpenAI, and Gemini 4 text lines. MiniMax M4 has teased a weights release.
- ⚠️ Grok 4.8 — A 12/9 launch was rumored, but it remains unconfirmed.

## 2. Pricing Changes
- 🔥 [OpenAI's largest-ever model retirement](https://theaicontroller.substack.com/p/ai-daily-9-six-models-die-friday) — **As of 12/11, gpt-5, gpt-5-mini/nano/pro, o3, and o3-pro, plus ChatGPT Advanced/Standard voice, are retired**. Replacements: `gpt-6.1-sol`, `gpt-6.1-terra`, and `gpt-6-luna`; voice moves to GPT-Live. Anyone using the gpt-5/o3 family via the API needs to migrate immediately. ([T-Minus AI migration table](https://www.tminusai.com/blog/what-changed-in-ai-november-2026))
- There were no new pricing announcements.

## 3. Coding-Agent Ecosystem
- [unslop-anything](https://github.com/erkamyaman/unslop-anything) — An agent skill that finds and fixes "AI-looking UI" in apps and on the web (supports Claude Code, Codex, Cursor, and OpenCode). ([GeekNews](https://news.hada.io/topic?id=38837))
- [Baton](https://github.com/SongKye) — A local-first dashboard that brings Claude Code, Codex, Antigravity, and OpenCode sessions together in one browser. ([GeekNews](https://news.hada.io/topic?id=38832))
- [Earendil Radius officially launches](https://earendil.com/posts/radius/) — A multi-provider paid-model gateway for the open-source agent Pi. ([GeekNews](https://news.hada.io/topic?id=38830))
- [Cryptography researchers demand access to the latest Anthropic and OpenAI models](https://cryptography-letter.ai) — A statement on model access for security research. ([GeekNews](https://news.hada.io/topic?id=38826))

## 4. organize-gui
- **Immediately actionable**: Add `gpt-6.3-astra` to the recommended model list for the `openai` preset (once verified) + since the gpt-5/o3 family was retired as of 12/11, clean up any references to old models in docs and presets. PROVIDER_CATALOG is in `organize_gui/nl_parser.py`.
- For reference: A "code visualization" approach such as the [Claude Code plugin Atlas](https://news.hada.io/topic?id=38794) is also a useful pattern for understanding organize-gui's structure.

*(GeekNews crawl included. The 12/12 issue is scheduled for release tomorrow morning at 9)*
