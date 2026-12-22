---
title: "OpenRouter Launches Verified ZDR Tier for Independently Audited Providers"
date: 2026-12-23 08:00:17 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: en
permalink: /ai-news/en/2026-12-23/openrouter-verified-zdr-privacy-tier/
description: "OpenRouter has launched a Verified ZDR tier that routes requests only to providers that pass quarterly independent audits or Stripe's vendor security assessment. It covers 127 models on day one and is free on every plan."
tags: [safety]
---

OpenRouter launched a tier called Verified ZDR on December 21, strengthening its verification of providers. It is an option that sends requests only to providers that pass a quarterly independent security audit or Stripe's vendor security assessment, and it covers 127 models on day one. ZDR is a provider's commitment not to retain prompts and responses after processing a request, and Verified ZDR adds an external verification requirement to Standard ZDR.

## Background

OpenRouter already operates Standard ZDR, in which providers self-attest that they do not retain prompts and responses, alongside automated canary and fingerprinting tests. It created Verified ZDR after concluding that a promise alone does not show how the actual system behaves. Under the ZDR definition, prompts, completions, images, files and tool inputs and outputs must not be written to persistent storage or logs and observability tools and must not be used for training, evaluation or human review. Allowed exceptions such as legally required abuse retention are listed on the endpoint with their retention period.

## The evidence

Verified ZDR providers must pass a quarterly independent security audit or Stripe's vendor security assessment used for major clouds and first-party labs. Modal is the first provider to qualify through the audit route, while Google Vertex, Amazon Bedrock and OpenAI qualify through the Stripe route.

An audit is conducted by an approved security company, which reviews the provider's full inference request path with a focus on source code and checks logs, caches, storage, telemetry and cloud settings. The provider pays the auditor directly, OpenRouter receives no audit or listing fee, and the full reports go to both the provider and OpenRouter.

Verified ZDR is free on every plan. Users can turn on "Verified ZDR only" in privacy settings to send requests only to those providers, and enterprise administrators can enforce it across an organization. Existing ZDR users have nothing to change, and Verified-only routing, which reduces the provider choices, is optional.

OpenRouter runs canary probes and fingerprinting tests on every endpoint, whether or not it offers ZDR. Canaries use single-use bait such as zero-privilege credentials or unique links to catch traces of retention or leaks if someone reads it after the response, and the scope is 1,436 endpoints across 88 providers. Fingerprinting checks the accuracy of the advertised model and checkpoint, hidden forwarding and routing mixtures, and cache behavior and isolation.

## Why it matters

For developers and companies, this means that when sending sensitive requests through OpenRouter, they can now distinguish providers that only self-attest from those that have undergone external audits or assessments. Verified-only routing leaves only endpoints that passed third-party verification, narrowing the choices but letting users select providers according to the goal of confirming data-retention commitments at the level of the actual system. The company made the tier free on every plan.

## Limits and objections

Superpower Daily noted that canary traps can catch a retained prompt being used later but cannot prove that a copy nobody touched was deleted. The company also says it introduced audits because canary probes alone cannot prove that prompts were actually deleted.

Even among Verified ZDR providers, the verification paths are not the same. Unlike providers that receive quarterly independent audits such as Modal, major clouds and first-party labs qualify through Stripe's vendor security assessment. An audit is a snapshot of a system at a point in time, so providers must be re-audited every three months to keep the badge. Verified-only routing excludes Standard ZDR providers and therefore narrows the choices.

## What we don't know yet

The number of endpoints and the list of models that actually remain under Verified-only routing are not given as figures in the public posts. Public summaries and findings from individual providers' audit reports have not been confirmed. Independent analysis of how far the audits and Stripe assessment verify data deletion has also not been confirmed.

## Sources
- [Introducing Verified ZDR](https://openrouter.ai/blog/announcements/verified-zdr/) — OpenRouter, 2026-12-21
- [Securing the inference supply chain: how OpenRouter tests and audits providers](https://openrouter.ai/blog/announcements/securing-the-inference-supply-chain/) — OpenRouter, 2026-12-21
- [OpenRouter adds free privacy verification and continuous checks of AI providers](https://superpowerdaily.com/posts/openrouter-adds-free-privacy-verification-and-continuous-checks-of-ai-providers) — Superpower Daily, 2026-12-21
