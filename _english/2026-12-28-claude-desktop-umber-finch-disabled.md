---
title: "Anthropic says hidden Claude Desktop device check was a test and is now off"
date: 2026-12-28 18:01:02 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: en
permalink: /ai-news/en/2026-12-28/claude-desktop-umber-finch-disabled/
description: "Addy Osmani, who works on Claude Code at Anthropic, said a hidden device check in Claude Desktop was a test on some accounts to catch account farms and people reselling access, and that it has already been turned off."
tags: [anthropic, safety]
---

Addy Osmani, who works on Claude Code at Anthropic, said in a reply on X on December 27 (UTC) that a hidden device check in Claude Desktop was a test on some accounts. He said it was meant to catch account farms and people reselling access to Claude, that the test did not read chats, and that it has already been turned off.

## Background
The controversy traces back to a technical report that LiteLoaderCC published on GitHub, titled "What Does Claude Actually See?" LiteLoaderCC, an unofficial plugin framework for Claude Desktop, said it had directly analyzed clients installed on its own devices. An encrypted file it found in the Windows installation of Claude Desktop 20.3155.1, `resources/umber-finch.bin`, measured 191,337 bytes in version 19.39161.4 and 255,597 bytes in version 20.3155.1. The file does not open its own socket or read chats and can be opened only with a temporary key from the server, according to the report.

## The evidence
According to the report, the server's first response requested 26 checks. Using the first 32 bytes of a one-time `grant` as an AES-256-GCM key decrypted the file into an 814-byte JSON descriptor and a 61,712-byte WebAssembly program ([technical report](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md)).

The researchers captured traffic right after sign-in on 20.3155.1, then decrypted and ran the file offline. The module made 153 native system queries and produced an 8,291-byte report with 136 fields ([technical report](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md)).

The scope of the queries includes hardware such as the CPU, memory, GPU and displays; Windows MachineGuid, product ID and TPM public keys; loaded modules, command line and environment variables; local IP addresses and listening TCP ports; changes to the hosts file; and RDP, SSH and domain-join status. It also checks for hooking tools such as Frida and MinHook, virtualization signatures such as VMware and VirtualBox, and Windows Defender and BitLocker status. For key presses and mouse movements in Claude's main window over five seconds, it counted only the number of events and did not record which keys were pressed or the coordinates ([technical report](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md)).

According to Sulat, the same file is in the Mac, Windows and Linux builds of 20.3155.1, and a note in the app describes it as "Anti-fraud code that belongs to Anthropic." Tracing Anthropic's Linux release list, Sulat found that the file was absent from the Mac, Windows and Linux copies of the December 28 patch 19.39161.8, while the December 24 build 20.3155.1 still contained it ([Sulat](https://news.sulat.com/2026/12/28/claude-desktop-device-check/)).

## Why it matters
Osmani's explanation is Anthropic's position that the module was a limited test to catch policy violations, not a feature that ran on every account. For developers, the episode appears to show that a device check reaching into fingerprinting and network and security state could sit inside an encrypted module in Claude Desktop. Organizations using Claude Desktop on corporate PCs now have reason to check its collection scope and retention period.

## Limits and objections
The 136 fields are not data actually sent from users' machines. They are the maximum observed in an offline run with a test process and some placeholder inputs, and the researchers said themselves that it was not a real Claude run. The only public server response requested 26 checks, and no capture showing all 136 fields being sent has been confirmed ([Sulat](https://news.sulat.com/2026/12/28/claude-desktop-device-check/)). Osmani said the test did not read chats, but the company has not disclosed the scope of the data collected or the number of accounts tested, and no evidence has been confirmed that the check led to account suspensions. LiteLoaderCC also offers a tool against the check, which makes it hard to view as a neutral investigator ([Notebookcheck](https://www.notebookcheck.com/Claude-Desktop-Anthropic-stoppt-einen-versteckten-PC-Check.1489703.0.html)).

## What we don't know yet
The number of accounts tested, the fields actually sent or stored and their scope, and how the server handles the reports have not been disclosed. Osmani said the company would share more about how it works if it makes this part of abuse prevention, but did not say whether it will return. It is also unconfirmed whether users already on 20.3155.1 will be moved to patch 19.39161.8.

## Sources
- [What Does Claude Actually See?](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md) — LiteLoaderCC, GitHub, 2026-12-26
- [Addy Osmani's reply on X](https://x.com/addyosmani/status/2137276318526148657) — Addy Osmani, 2026-12-27
- [Anthropic turns off a hidden device check in Claude Desktop](https://news.sulat.com/2026/12/28/claude-desktop-device-check/) — Sulat, 2026-12-28
- [Claude Desktop: Anthropic stoppt einen versteckten PC-Check](https://www.notebookcheck.com/Claude-Desktop-Anthropic-stoppt-einen-versteckten-PC-Check.1489703.0.html) — Notebookcheck, 2026-12-28
