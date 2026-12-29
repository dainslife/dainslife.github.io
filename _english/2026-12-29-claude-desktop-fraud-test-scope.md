---
title: "Anthropic says Claude Desktop fraud test reached fewer than 10% of accounts"
date: 2026-12-29 18:00:13 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: en
permalink: /ai-news/en/2026-12-29/claude-desktop-fraud-test-scope/
description: "Anthropic has confirmed that a fraud prevention test in Claude Desktop ran from December 15 to 27 on fewer than 10% of Free, Pro, Max and Ultra accounts, and that it is deleting the collected information and removing the related code."
tags: [anthropic, safety]
---

Anthropic has confirmed that a fraud prevention test in Claude Desktop ran from December 15 to 27 on fewer than 10% of Free, Pro, Max and Ultra accounts, and that it is deleting the collected information and removing the related code. The company's official help page was published after an employee said on December 27 (UTC) that the test had been turned off; it sets out the scope, the information collected and the updates required.

## Background
Anthropic said it had seen a rise in recent months in the bulk creation of fake accounts and their resale to banned users or people in unsupported regions. It described the December test as an effort to find the accounts behind that activity. On December 27 (UTC), Addy Osmani, who works on Claude Code at Anthropic, said on X that the test had covered some accounts and had already been turned off. The company then laid out the dates, scope, data categories and deletion plan on its official help page ([Sulat](https://news.sulat.com/2026/12/28/claude-desktop-device-check/)).

## The evidence
- **Scope and period.** The test ran from December 15 to 27 on fewer than 10% of Free, Pro, Max and Ultra accounts using Claude Desktop. It did not run on Team, Enterprise or API accounts, Claude Code in the terminal, third-party installs or Claude for Government ([official help page](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)).
- **What was collected.** Anthropic said device identifiers such as machine IDs, hardware serial numbers and TPM public keys were hashed on the computer before being included in the report. One public key created by the app was hashed before storage. The company also collected processor, memory, GPU and disk models; OS version, disk encryption and antivirus status; connection type, including VPN or proxy use; time zone, language and country; whether the computer was accessed remotely or managed by an employer or school; and whether tools used to disguise a device were present. It said the test did not read chats, documents or anything typed ([official help page](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)).
- **Overbroad code.** Anthropic acknowledged that the code added for the test created confusion about the purpose of collection, was broader than necessary and could have allowed access to data the company did not collect. It maintained that the intent was limited collection and that only the listed items were collected ([official help page](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)).
- **Removal and updates.** Anthropic said the test is off for all users, the collected data is being deleted and an update removes the inactive code. The required versions are 20.3155.2 on stable, 20.9373.0 or higher on latest and 19.39161.8 or higher on staggered. Updates install automatically except for Linux users and devices managed by an organization. Anthropic told Linux users who installed with apt to run `sudo apt update && sudo apt upgrade` and users on managed devices to ask their IT team to install the update ([official help page](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)).
- **Mobile apps.** The iOS and Android apps also contained code related to a similar test. Anthropic said this code is off, no longer collects data and that associated data is being deleted. Upcoming mobile updates will remove the code ([official help page](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)).

## Why it matters
The official article matters because the company itself disclosed the test period, the share of accounts affected, the data categories and its deletion plan. Anthropic also said a personal plan could have been in scope even on a work device, so corporate administrators and Linux or organization-managed users have reason to check the installed version. The disclosure gives users an official basis for assessing the privacy impact.

## Limits and objections
The public account rests mainly on the company's explanation, and no independent verification shows what was sent or deleted for which accounts. Sulat reported that an offline run showed the module could produce 136 fields, while the only public server response requested 26 checks and no record confirmed that all 136 were sent ([Sulat](https://news.sulat.com/2026/12/28/claude-desktop-device-check/)). Anthropic did not say when deletion would be complete, and Notebookcheck reported that no deadline for erasure was given ([Notebookcheck](https://www.notebookcheck.com/Claude-Desktop-Anthropic-stoppt-einen-versteckten-PC-Check.1489703.0.html)).

## What we don't know yet
The exact number of accounts covered and the date deletion will be completed have not been disclosed. Whether the test was connected to account suspensions has not been confirmed. The release date of the iOS and Android updates that will remove the code, and whether a similar test will return, are also unknown.

## Sources
- [Removing a fraud prevention test from Claude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) — Anthropic Claude Help Center, 2026-12-29
- [Anthropic turns off a hidden device check in Claude Desktop](https://news.sulat.com/2026/12/28/claude-desktop-device-check/) — Sulat, 2026-12-28 (updated 2026-12-29)
- [Claude Desktop: Anthropic stoppt einen versteckten PC-Check](https://www.notebookcheck.com/Claude-Desktop-Anthropic-stoppt-einen-versteckten-PC-Check.1489703.0.html) — Notebookcheck, 2026-12-29
