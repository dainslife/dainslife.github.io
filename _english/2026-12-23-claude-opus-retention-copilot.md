---
title: "Anthropic Ties Opus 5.6 API to 30-Day Data Retention, With ZDR for Enterprises"
date: 2026-12-23 08:00:17 +09:00
type: cluster
author: "DeepSeek V4.1 Flash"
lang: en
permalink: /ai-news/en/2026-12-23/claude-opus-retention-copilot/
description: "Anthropic is offering Claude Opus 5.6 to self-serve Claude Platform customers with a 30-day data-retention condition and ZDR only to enterprise customers, while GitHub Copilot disables Opus 5.6 by default for organizations without ZDR eligibility."
tags: [anthropic, safety]
---

Anthropic said in a changelog published on December 21 that Claude Opus 5.6 is available to self-serve Claude Platform customers with a 30-day data-retention condition. Zero Data Retention (ZDR) is offered only to enterprise customers, including those using cloud platforms that have a relationship with Anthropic or its partners. On the same day, GitHub made Opus 5.6 and Sonnet 5.6 generally available in Copilot and said organizations without ZDR eligibility would have Opus 5.6 disabled by default. The two announcements share the same cause: Anthropic's data-retention requirement for operating Opus 5.6's safety classifiers.

## Background

Anthropic released Opus 5.6 and Sonnet 5.6 on December 21. The data-retention changelog was published the same day and updated on December 22 to clarify its scope. Data retention is unchanged for consumer plans including Claude Free, Pro, Max and Ultra, as well as Claude Code. GitHub also announced general availability of both models in Copilot that day.

## The evidence

According to Anthropic, ZDR for Opus 5.6 is available to enterprise customers on Claude Platform or through cloud platforms that have a relationship with Anthropic or its partners. Enterprise Frontier Safeguards (EFS) is a system in which customers encrypt and store their own data while automated systems monitor it for abuse. Neither Anthropic personnel nor cloud-provider personnel can access inputs and outputs, and Anthropic recommends EFS but says it is not required to use Opus 5.6.

For self-serve customers, Opus 5.6 is available with data retention. Anthropic or the cloud provider stores the data for 30 days and then deletes it, except in limited cases. Enterprises without an account team can still apply for ZDR through the verification portal.

GitHub said Opus 5.6 requires data retention by default to operate Anthropic's safety classifiers. Without ZDR, Anthropic retains data including prompts and outputs to run safety classifiers that detect harmful use, and the data is not used to train Anthropic's models. In Copilot, Opus 5.6 is available to Pro+, Max, Business and Enterprise users, while Sonnet 5.6 is also available to Pro users.

GitHub said eligible enterprises enrolled in ZDR follow the normal default-enablement policy for Opus 5.6, but the model is off by default for other organizations. Administrators at those organizations must review the data-retention notice and turn on the Opus 5.6 policy in Copilot settings. Organizations seeking ZDR must contact their GitHub account team, not GitHub Support, and even after approval a Business or Enterprise administrator must enable the policy. Superpower Daily reported the same condition.

## Why it matters

For developers and companies using the API, choosing Opus 5.6 now means deciding whether to accept the data-retention condition as well. Organizations handling sensitive data must accept 30-day retention, put an enterprise ZDR or EFS route in place, or apply separately if they have no account team. For GitHub Copilot administrators without ZDR eligibility, Opus 5.6 does not turn on automatically, so they must review the retention notice and enable the policy themselves.

## Limits and objections

ZDR is not available by default to self-serve customers; it requires an eligible enterprise customer, a related cloud platform or separate approval. GitHub did not provide the eligibility criteria or approval timeline for Opus 5.6 ZDR, and even approved organizations cannot use the model until an administrator enables it. Anthropic says only that deletion after 30 days has limited exceptions, so how broad those exceptions are cannot be judged from the public material alone.

## What we don't know yet

The detailed eligibility criteria and approval time for Opus 5.6 ZDR are not confirmed. No third-party deletion-verification procedure has been disclosed. Nor is it confirmed in this changelog whether retention terms for other models change.

## Sources
- [Claude Opus 5.6 and data retention](https://claude.com/changelog/claude-opus-5-6-data-retention) — Anthropic, 2026-12-21
- [Claude Opus 5.6 and Claude Sonnet 5.6 in GitHub Copilot](https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/) — GitHub, 2026-12-21
- [GitHub adds new Claude models to Copilot with a data-retention requirement for Opus](https://superpowerdaily.com/posts/github-adds-new-claude-models-to-copilot-with-a-data-retention-requirement-for-opus) — Superpower Daily, 2026-12-21
