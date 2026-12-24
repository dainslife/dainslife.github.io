---
title: "Codex Users Report Refusals to Compose Original Music in MIDI and Code"
date: 2026-12-25 08:00:14 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: en
permalink: /ai-news/en/2026-12-25/openai-codex-refuses-original-music/
description: "After OpenAI released its Sound feature for ChatGPT and Codex, users reported on a GitHub issue that Codex refuses requests to write original music in MIDI, notation or code. OpenAI has not confirmed whether the restriction is intentional."
tags: [openai, coding-agents]
---

According to MLQ.ai, after OpenAI released its music-generation feature Sound for ChatGPT and Codex on December 23, Codex users reported on a GitHub issue that the model refuses requests to compose original music in MIDI, notation or code. ⚠️ OpenAI has not confirmed whether this is an intended restriction. Sound produces only finished audio, not editable note data.

## Background

According to the OpenAI Help Center, Sound generates sound effects, ambience, instrumental music and speech in high-fidelity stereo in ChatGPT and Codex. It is available worldwide to paid ChatGPT plan users on the web and desktop and is enabled by default. It is not currently offered through the API, and while it can create instrumental music, it does not support standalone songs, lyrics or singing.

Earlier, on December 15, a user opened issue #68253 saying that original music composition had been refused since December 13 on one account in the local Codex App. The user said the same request worked in a cloud session for the same account and on a different account. ⚠️

## The evidence

GitHub issue #70477 was opened at 06:42 UTC on December 24 by a Pro 100 subscriber using Codex CLI 0.179.0 with Astra-6.3. The author wrote that after the new Sound integration, the model refuses to compose directly in MIDI, notation or code "even when no copyrighted material is involved." At the time of checking, the issue was open and carried the labels bug, model-behavior and CLI, with 38 comments.

⚠️ One user quoted the model as answering a request for an .xm tracker song that under its music-generation rules it could create original music only through Sound, which outputs audio rather than editable XM patterns. Another user reported having written MIDI parts for Ableton Live 11 until December 22, but said the same model refused to compose new MIDI parts on December 24.

⚠️ A Linux user of Codex CLI 0.179.0 said gpt-6.3-astra, gpt-6.2-astra and gpt-6.2-sol all refused original MIDI composition, and that the result was the same when Sound skills and connectors were disabled in the configuration and the CLI was run without plugins. On the other hand, there are reports that turning off the Sound plugin in the desktop app restores MIDI capability, and reports that GPT-6.3 Astra in the API and Playground still generated MIDI.

MLQ.ai reported that commenters pointed to the Sound plugin's generate-audio skill file as prohibiting direct composition, but that OpenAI has neither published nor confirmed that instruction. The OpenAI Help Center's Sound guide also makes no mention of MIDI or musical notation.

## Why it matters

This case shows the difference between a model producing a finished recording and writing code that expresses note data developers can edit and regenerate. For game music or DAW work, users say a stereo audio file is hard to substitute because each note has to be editable and each instrument separated. ⚠️ If the refusals are an intended restriction, a songwriting feature has been steered toward Sound; if they are a regression, the capability disappeared without notice. With no public explanation of which is the case, developers find it hard to decide whether to keep their workflow or move to another tool.

## Limits and objections

MLQ.ai reported that OpenAI has not confirmed its intent and that there was no staff reply in the issue. Much of the evidence consists of reports from users in different environments, and some users said MIDI was still generated through the API and Playground. Reports are also split on whether disabling the plugin fixed the problem or refusals continued. One user said in issue #68253 that refusals had occurred since December 13, so it is unclear whether the December 23 release alone explains all the refusals. ⚠️

## What we don't know yet

OpenAI has not publicly said whether this behavior is an intended limit or a bug. It is not confirmed whether the restriction applies to all paid plans, models and regions, where in its internal instructions it originates, or when it will be restored. Public materials also do not indicate any separate impact on users in Korea and Japan.

## Sources
- [Models generate MIDI, music notation, or compose music at all without using the "sound" plugin](https://github.com/openai/codex/issues/70477) — GitHub openai/codex, 2026-12-24
- [Codex App refuses to compose original music on one account, citing a hidden "system-level instruction" not present in the session context](https://github.com/openai/codex/issues/68253) — GitHub openai/codex, 2026-12-15
- [Generating sound in ChatGPT and Codex](https://help.openai.com/en/articles/20001764-generating-sound-in-chatgpt-and-codex) — OpenAI Help Center, 2026-12-24 (accessed)
- [Codex users say it stopped writing original MIDI music after Sound launched](https://mlq.ai/news/codex-users-say-it-stopped-writing-original-midi-music-after-sound-launched/) — MLQ.ai, 2026-12-24
