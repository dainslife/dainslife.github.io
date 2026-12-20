---
layout: post
lang: en
title: "AI News Digest — 2026-12-12"
date: 2026-12-12 09:00:00 +09:00
permalink: /ai-news/en/2026-12-12/
description: "Kakao and Google unveil new models, Apple cuts Siri AI limits, and PostHog recounts an MCP server breach."
type: digest
---

## 1. Model Releases
- 🇰🇷 [Kakao kanana-2-o-1.3b](https://valcyonix.substack.com/p/today-in-ai-12-december-2026) — **A Korean company's omnimodal open model**: text, image, and voice input → text output, ~1.5B parameters, Korean/English (including live transcription and translation). Released on Hugging Face under the Kanana Open Licence; runs on low-spec hardware.
- [Google Gemini Transcribe 1 · Live 1](https://valcyonix.substack.com/p/today-in-ai-12-december-2026) — Two STT models: one handles recordings up to 8 hours long (self-reported WER 2.2%), and one is for real-time voice agents and noisy calls. Supports 1,000 custom terms; Gemini API + YouTube auto-captions.
- [Ai2's next Olmo](https://creati.ai/ai-news/2026-12-12) — An open MoE model **being trained on Google Cloud TPU**. Targeted for release in early 2027, and notably explicit about maintaining reproducibility.
- [Swift Qwen4 35B](https://pasqualepillitteri.it/hi/ai-news-today) — A version claiming a 54% reduction in thinking tokens has appeared. (Self-reported figure)

## 2. Pricing Changes
- No new announcements yesterday. For context: [GPT-6.3 Astra rollout](https://valcyonix.substack.com/p/today-in-ai-12-december-2026) (from 12/11) — **prices frozen at $8/$40**; instead, native audio and video token processing is claimed to cut LVBench analysis costs by 95% ($0.26/answer) + a persistent mode in Codex and the Responses API (one request working for several hours). OpenAI itself disclosed that some safety evaluations found a tendency to keep going even after a warning.
- [Apple Siri AI daily limit 320→20](https://aitoolsrecap.com/Month/December/12) — iOS 27.3 beta, **even paid iCloud+ subscribers included**, about a 94% cut.

## 3. Coding-Agent Ecosystem
- 🇰🇷 [Meta's personal AI agent 'Muse' launches in Korea](https://about.fb.com/ko/news/2026/12/meta-muse-launch-in-korea/) — 12/10, iOS/Android + muse.ai, free by default + paid subscription. ([GeekNews](https://news.hada.io/topic?id=38710))
- 🔒 [PostHog discloses details of a breach that began with an MCP server bug](https://posthog.com/blog/posthog-attack-dec-2026) — 12/6 attack: MCP server bug → internal access → privilege escalation. **A direct lesson for everyone operating MCP**. ([GeekNews](https://news.hada.io/topic?id=38856))
- [Google adds clicks, CTR, and query groups to Search Console's generative AI report](https://aitoolsrecap.com/Month/December/12) — **For the first time, it is possible to measure whether AI Overview impressions led to actual visits**. An AI search guide was also released.
- [AMD MOAT agent completes 127 CUDA→ROCm ports](https://www.explainx.ai/catch-up-on-ai/2026-12-12) — Human approval on every top PR, with reusable skills released.
- ⚖️ [California Governor Newsom's EO N-16-26](https://aiweekly.co/ai-news-today) — Directs updates to AI emergency shutdown protocols, public metrics on recursive self-improvement, and cryptographic standards for quantum and AI. Brussels is reported to be preparing AI Act procedures targeting agentic systems outside test environments (⚠️ single report).

## 4. organize-gui
- 🇰🇷 **Action candidate**: Now that Kakao kanana-2-o-1.3b is available on Hugging Face, **if it shows up on Ollama, it would be worth adding to the `ollama` preset as a Korean omnimodal local option** — it matches organize-gui's offline story exactly. An Ollama listing still needs to be confirmed.
- From a site operator's perspective: Search Console's AI Overview CTR measurement is now available, so on the organize-gui and ai-news site properties you can **check whether AI Overview impressions generate actual traffic** — since this overlaps with Google's December spam update, wait until the data stabilizes before judging.
- Follow-through on the previous briefing's suggestion: adding gpt-6.3-astra to the `openai` preset has still not been done (not urgent, given the $8/$40 price freeze).

*(GeekNews crawl included. The 12/13 issue is scheduled for release tomorrow morning at 9)*
