---
title: "Google adds cryptanalysis safeguards to Gemini, updates AI policy"
date: 2026-12-28 08:00:10 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: en
permalink: /ai-news/en/2026-12-28/google-gemini-cryptanalysis-safeguards/
description: "Google has begun applying safeguards to its latest Gemini models to prevent them from breaking or weakening widely used cryptography, and said it will make its generative AI policy clearer in prohibiting uses that reduce the security of widely used cryptography."
tags: [google, safety]
---

Google has begun applying safeguards to its latest Gemini models to prevent them from breaking or weakening widely used cryptography, and said it will make its generative AI policy clearer in prohibiting uses that reduce the security of widely used cryptography. The announcement was published on Google DeepMind's blog on December 27, and TechCrunch reported it the same day.

## Background
According to Google DeepMind, rapid recent progress in cryptanalysis is raising the risk that AI-assisted attacks could break widely used encryption. Earlier this month, the U.S. National Security Agency (NSA), the Cybersecurity and Infrastructure Security Agency (CISA), and the Office of the National Cyber Director (ONCD) issued a December 2 advisory urging an accelerated migration to post-quantum encryption, and Google joined other AI and internet companies in pledging to support the transition. According to TechCrunch, Anthropic and OpenAI also said they had found weaknesses in some of the cryptography that protects the internet, and confusion and speculation around the findings led to a major selloff in bitcoin and other cryptocurrencies. Both companies said the weaknesses are not an immediate threat to the public. ⚠️

## The evidence
Google DeepMind said it would revise its Generative AI Prohibited Use Policy after extensive discussions with defenders and engagement with the U.S. government. The update makes it more explicit that using the models to reduce the security of widely used cryptography is prohibited ([Google DeepMind announcement](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/), [TechCrunch](https://techcrunch.com/2026/12/27/google-says-its-adding-guardrails-to-prevent-gemini-from-weakening-cryptography/)).

Alongside the policy change, the company has started rolling out safeguards on its latest Gemini models, presently Carbon and Neon. The safeguards are intended to prevent Gemini from being used to break widely used cryptographic schemes, weaken the hardness assumptions underlying cryptography, or reduce the gap between computational complexity classes in ways that affect cryptography ([Google DeepMind announcement](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)).

Google said it had taken care to minimize the impact on defensive security, education and other parts of science, and that it expects the guardrails to affect "a limited number of very specific requests." Security practitioners can still use Gemini to port code to post-quantum cryptography and to protect software with cryptographic libraries ([Google DeepMind announcement](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/), [TechCrunch](https://techcrunch.com/2026/12/27/google-says-its-adding-guardrails-to-prevent-gemini-from-weakening-cryptography/)).

The company also said it would continue supporting educational, textbook study of cryptography and cryptanalysis algorithms as well as the generation and checking of mathematical proofs. Gemini can still be used for broader mathematical and scientific queries, it said. ⚠️

Google acknowledged that AI guardrails for dual-use fields such as cryptanalysis can occasionally produce unnecessary refusals, and said it is continuously refining the safeguards to reduce false positives ([Google DeepMind announcement](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/), [TechCrunch](https://techcrunch.com/2026/12/27/google-says-its-adding-guardrails-to-prevent-gemini-from-weakening-cryptography/)).

## Why it matters
The announcement can be seen as a case in which concerns that AI could be misused for cryptanalysis and cyberattacks have moved into the models' actual refusal behavior and terms of use. For security researchers and developers, it means Gemini may reject some requests involving cryptographic vulnerabilities or the theoretical foundations of cryptography, so workflows that relied on the model for those purposes may need adjustment. Google expects the impact to be limited, but because whether a request is allowed can depend on its purpose, researchers may find it harder to predict the outcome in advance.

## Limits and objections
The main objection is that legitimate research and defensive work could also be discouraged. Because Google itself acknowledges that unnecessary refusals can occur, the safeguards may in practice block a broader set of requests. TechCrunch reported that Anthropic was widely criticized after announcing new restrictions on how Claude can be used for AI research, and that some social media commenters suggested Google was following a similar path. ⚠️

## What we don't know yet
Which requests the safeguards reject in the Gemini app and in the API, and how often refusals actually occur, has not been disclosed. Neither the final text of the revised policy nor its effective date has been confirmed.

## Sources
- [Dedicated cryptanalysis safeguards for Gemini](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/) — Google DeepMind, 2026-12-27
- [Google says it's adding guardrails to prevent Gemini from weakening cryptography](https://techcrunch.com/2026/12/27/google-says-its-adding-guardrails-to-prevent-gemini-from-weakening-cryptography/) — TechCrunch, 2026-12-27
