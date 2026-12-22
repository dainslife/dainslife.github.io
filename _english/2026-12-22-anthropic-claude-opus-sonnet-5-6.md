---
title: "Anthropic Releases Claude Opus 5.6 and Sonnet 5.6"
date: 2026-12-22 21:37:57 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: en
permalink: /ai-news/en/2026-12-22/anthropic-claude-opus-sonnet-5-6/
description: "Anthropic released Claude Opus 5.6 and Claude Sonnet 5.6 on December 21. Both models keep their predecessors' token prices while improving coding, analysis and 3D design, and they add conservative safeguards that redirect some biology, cybersecurity, cryptography and LLM pretraining requests to earlier models."
tags: [anthropic, benchmarks, safety]
---

Anthropic released Claude Opus 5.6 and Claude Sonnet 5.6 on December 21. Both models keep the same per-token prices as their predecessors while improving coding, analysis and design, and they add safeguards that redirect some high-risk requests to earlier models. Anthropic said it also delayed the general release of Opus 5.6 to strengthen those protections.

## Background
Anthropic announced the two models on December 21. TechCrunch reported that the update came about three months after the September release of Opus 5.5 and Sonnet 5.5. Anthropic had previously said it would block LLM pretraining research starting with its next Opus model, and the new release carries safeguards covering biology, cybersecurity and cryptography as well.

## The evidence
Anthropic said Opus 5.6 is a substantial improvement over Opus 5.5 at the same price: $4 per million input tokens and $20 per million output tokens. Sonnet 5.6 costs $2 per million input tokens and $10 per million output tokens, unchanged from its predecessor. Anthropic said Opus 5.6 reads sources more deeply and checks its work more often, with gains in vision and spatial awareness for simulations, visualizations, front-end web work, dense charts and documents, 3D models, and images and videos. Sonnet 5.6 became the default model on the free plan at claude.ai.

Both models are rolling out in Claude Duet, and their spatial skills contribute to Claude 3D Builds, a new artifact for creating and refining 3D models from instructions. Anthropic said eligible paid plans receive up to twice their usage limits from December 21 through January 3. Both models are available on release day across platforms including AWS, Google Cloud and Microsoft Foundry.

In Anthropic's published table, Opus 5.6 scores 65 on the AA Intelligence Index v5.1 and Sonnet 5.6 scores 59. The same table lists GPT-6.3 Astra at 61, Gemini 4 Neon at 59 and Gemini Helium at 55. On Terminal-Bench 4.1, Opus 5.6 scores 73.0% and Sonnet 5.6 67.9%. Anthropic said Opus 5.6 tops its AA chart at maximum effort and matches GPT-6.3 Astra's best score of 61 at High effort for about one-third of the cost.

The safeguards cover biology, cybersecurity, cryptography and a narrow slice of AI research limited to LLM pretraining, not everyday coding or machine learning. Most affected requests are redirected to an earlier model. Anthropic acknowledged that the safeguards are conservative and may prevent some users from doing valuable work.

## Why it matters
For developers, Opus 5.6 is meant to bring stronger coding and agentic work at the same token price, while Sonnet 5.6 becomes the free-tier default and an option for high-volume jobs. At the same time, stronger classifiers may intercept sensitive requests, so some users receive an answer from an older model instead of the newest one. Anthropic says the restrictions will be narrowed as false positives fall.

## Limits and objections
Anthropic itself said the safeguards are conservative and may block valuable work. TechCrunch noted that how the new 3D modeling system compares with dedicated CAD software in practice remains to be seen.

## What we don't know yet
The actual false-positive rate of the safeguards and their effect on legitimate research have not been published. Anthropic did not give a schedule beyond saying it would narrow the restrictions as false positives are reduced.

## Sources
- [Claude Opus 5.6 and Claude Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) — Anthropic, 2026-12-21
- [Anthropic releases new Sonnet and Opus models with enhanced 3D skills](https://techcrunch.com/2026/12/21/anthropic-releases-new-sonnet-and-opus-models-with-enhanced-3d-skills/) — TechCrunch, 2026-12-21
