---
layout: post
lang: en
title: "AI News Digest — 2026-12-09"
date: 2026-12-09 09:00:00 +09:00
permalink: /ai-news/en/2026-12-09/
description: "Meta's official Muse Ember 1.1 reveal and OpenRouter's State of AI 2026 report lead an issue that also covers a local-LLM experiment."
type: digest
---

## 1. Model Releases
- [Meta Muse Ember 1.1 officially unveiled](https://www.marktechpost.com/2026/12/09/meta-muse-ember-1-1-release/) — **30% cheaper by small-model standards**, designed specifically for agent subtasks. The official analysis version of the 12/8 coverage. ([sirumors](https://sirumors.com/n/s-511ffad9b356) — previous day's summary)
- ⚠️ [Rumors of Grok 4.8 launching today and GPT 6.3 Astra launching early](https://x.com/testingcatalog/status/2130590215735525772) — The source is a prediction account, so these are rumors. If confirmed, we will include them in the next briefing.
- [Claude Fable 5.2 finds a dwarf planet candidate in 5 hours](https://aiweekly.co/ai-news-today/edition/2026-12-09) — An example of a scientific exploration agent.
- There were no new open-weight LLMs. (December cumulative: 11 of 17 models are open-weight — [af.net tally](https://af.net/realtime/ai-model-releases-december-2026/))

## 2. Pricing Changes
- No new announcements yesterday. Muse Ember 1.1's 30% lower price is this week's talking point (see item 1 above).

## 3. Coding-Agent Ecosystem
- 🔥 [OpenRouter "State of AI 2026"](https://openrouter.ai/state-of-ai/2026) — **3,130 trillion tokens** processed over one year (~25x year-over-year), with spending up ~9x. Includes per-model share data, which is useful for routing and preset selection. ([GeekNews](https://news.hada.io/topic?id=38624))
- [Has the era of developing with local LLMs arrived?](https://blog.klabbet.com/2026/12/07/local-llm-development-is-here/) — A real-world comparison of local Qwen4 35B A3B vs. GPT Terra 6.1: similar speed, but Qwen4 requires more revision requests. ([GeekNews](https://news.hada.io/topic?id=38628))
- [World Mechanics](https://mlq.ai/news/world-mechanics-launches-with-30m-a16z-led-pre-seed-to-decode-physical-world-ai-models/) — $30M pre-seed led by a16z; a PBC researching physical-world AI models.
- No updates to the agent CLIs themselves (Claude Code, Codex, OpenCode) were confirmed yesterday. ⚠️ Grok ships in Tesla vehicles as a holiday release with support for sending text messages — social media source.

## 4. organize-gui
- **Suggested action**: It is worth reviewing the model share data in the OpenRouter State of AI 2026 report and updating the recommended model list in the `openrouter` preset — sorting by the models users use most would make the preset more useful.
- Still pending: an Amazon Ergo native preset (requires implementing Bedrock authentication).

*(Includes GeekNews crawling. Scheduled for release at 9 a.m. tomorrow, for the 12/10 issue.)*
