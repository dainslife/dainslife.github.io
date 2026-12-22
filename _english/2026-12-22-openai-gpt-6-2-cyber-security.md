---
title: "OpenAI Launches GPT-6.2 Cyber and Eases Refusals for Defenders"
date: 2026-12-22 21:37:57 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: en
permalink: /ai-news/en/2026-12-22/openai-gpt-6-2-cyber-security/
description: "OpenAI released the cybersecurity-focused model GPT-6.2 Cyber on December 21 and relaxed refusal limits on some general-purpose models for vetted defenders. The launch targets exploit discovery and patching, but access is restricted to selected programs and pricing was not disclosed."
tags: [openai, safety]
---

OpenAI released the cybersecurity-focused model GPT-6.2 Cyber on December 21 and relaxed refusal limits on some models for vetted defenders. The model is specialized for finding software exploits, patching bugs and red-teaming the robustness of its own patches. OpenAI said it is bringing stronger cyber capabilities to more defenders while tightening controls against misuse.

## Background
OpenAI announced GPT-6.2 Cyber and expanded access to its Daybreak program on December 21. According to TechCrunch, OpenAI pledged $1 billion in subsidized Daybreak access for under-resourced defenders in September, but has not said how much of that support has been used. The announcement came as security professionals face a flood of exploit attempts enabled by AI systems.

## The evidence
OpenAI described GPT-6.2 Cyber as its strongest model for finding exploits, patching associated bugs and red-teaming its own fixes. The company also said it is expanding access to three of its most capable general-purpose models, GPT-6.3 Astra, GPT-6 Astra and GPT-6.1 Sol, with fewer refusals for cybersecurity tasks such as finding, validating and patching zero-day vulnerabilities.

Selected Daybreak Red customers can use GPT-6.2 Cyber through channels including Amazon Bedrock. All Daybreak Red customers also receive access to GPT-6.3 Astra with fewer refusals, though it retains restrictions on certain offensive security tasks. OpenAI is inviting a larger set of individuals and companies into Daybreak Blue to test GPT-6 Astra and GPT-6.1 Sol with fewer refusals.

In OpenAI's evaluations, GPT-6.2 Cyber achieved arbitrary code execution in 82.7% of cases on ExploitBench Plus, which tests whether a model can turn a known flaw into code execution. Gemini Titanium scored 63.5% and Claude Mythos 5.2 scored 36.5%, while GPT-6.2 Cyber used more than five times fewer output tokens than the Gemini model. GPT-6.2 Cyber and GPT-6.3 Astra developed working exploits in more than 75% of attempts on ExploitGym and more than 90% on Binary ExploitBench, and each found Windows kernel vulnerabilities worth more than $1 million in estimated bounties on DeepBinary, according to OpenAI.

OpenAI said that in internal testing GPT-6.2 Cyber found remotely exploitable vulnerabilities in a router and a popular smartphone and patched the router's firmware directly. TechCrunch reported that GPT-6.2 Cyber used twice as many output tokens as GPT-6.3 Astra to complete ExploitBench Plus, and that OpenAI did not answer questions about the new model's cost.

## Why it matters
For vetted security teams, the release adds an option for automating vulnerability analysis and patching. The relaxed refusals may be particularly useful for work on binaries, firmware and reproducing attack paths. Access, however, remains limited to approved organizations, and OpenAI says it has added controls to block high-risk activity even for approved users. The approach also raises a fairness question when security professionals can use comparable open-weight models with few or no such restrictions.

## Limits and objections
GPT-6.2 Cyber is not a public model; users must pass Daybreak Red or Blue vetting and receive an invitation. Pricing has not been disclosed, and its higher output-token use on the reported evaluation could increase costs. GPT-6.3 Astra still retains restrictions on certain offensive security tasks.

## What we don't know yet
The price of GPT-6.2 Cyber, its availability through the general API and the timetable for expanding Daybreak Blue have not been published. Independent reproductions of the company's benchmark results are also not yet available.

## Sources
- [Introducing GPT‑6.2 Cyber and cyber-critical models in Daybreak](https://openai.com/index/introducing-gpt-6-2-cyber) — OpenAI, 2026-12-21
- [OpenAI is loosening restrictions on its models for cybersecurity pros](https://techcrunch.com/2026/12/21/openai-is-loosening-restrictions-on-its-models-for-cybersecurity-pros/) — TechCrunch, 2026-12-21
