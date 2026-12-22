---
title: "Proton Launches Private Translator for 75 Languages and API"
date: 2026-12-22 21:37:57 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: en
permalink: /ai-news/en/2026-12-22/proton-private-translate-api/
description: "Proton launched its Lumo-powered private translation service Proton Translate and a developer API on December 21. The company says it translates text, images and documents across 75 languages while encrypting inputs in the browser and not storing translations to train AI models."
---

Proton launched its Lumo-powered private translation service Proton Translate and a developer API on December 21. The company says it translates text, images and documents across 75 languages, encrypts inputs in the browser and does not store translation data to train AI models. The service is free to start on the web, with higher limits for account holders and paid users.

## Background
Proton is a Switzerland-based provider of privacy-focused online services. According to TechCrunch, the company built its own translation tool because it did not want to upload sensitive material such as contracts or medical and financial records to conventional translation services. Internal demand also came from subsidiaries in about a dozen countries and teams working in multiple languages.

## The evidence
Proton says Proton Translate handles text, images, PDFs, Word documents and PowerPoint presentations, showing the original and translation side by side. For longer documents it identifies recurring terms and translates them consistently, and users can dictate speech for transcription and translation. Users can choose a literal or natural translation and adjust formality and gender preferences.

According to Proton, the browser encrypts the input on the device before sending it; Lumo translates it and returns an encrypted result that the browser decrypts. For documents, the browser rebuilds the translated layout in memory without writing the contents to disk. Proton says it keeps no server-side logs of requests, runs on Lumo infrastructure in Switzerland and Europe, and does not collect and store the data to train AI models.

The Proton Translate API lets developers add private translation to their apps and services. Proton says it is compatible with the Google Translate and DeepL APIs to ease switching. The API costs five credits per million characters and uses the same balance as the Lumo API. With $5 in Lumo API credits, a developer can translate 1 million characters, according to the company.

On the web, users can translate up to 2,000 characters at a time for free without an account. Registered users get 5,000 characters and subscribers to any paid Proton plan get 10,000 characters per request, subject to anti-abuse rate limits. Proton said that in a blind test across 13 language pairs and 187 head-to-head comparisons, participants preferred its output over Google Translate more than twice as often, rating each service from 1 to 5 without knowing which produced it.

## Why it matters
The service gives people handling sensitive medical, financial or legal documents, and developers adding translation to their apps, another option. API compatibility with Google Translate and DeepL could lower switching costs for developers. Free use is limited to shorter passages, while longer documents and work use lead to accounts, paid plans or API credits.

## Limits and objections
The quality comparison was run by Proton itself and has not been independently verified. TechCrunch noted that the AI server must temporarily decrypt material to translate it and then re-encrypt the result, so plaintext does not stay entirely on the device. At launch, the service is available only on the web.

## What we don't know yet
The announcement did not detail translation quality or the exact supported-language list for individual languages such as Korean and Japanese. Proton has not decided whether or when to build dedicated mobile apps; it said it would consider them if there is enough interest.

## Sources
- [Introducing Proton Translate, a private way to translate across 75 languages](https://proton.me/blog/proton-translate) — Proton, 2026-12-21
- [Proton takes on Google Translate with a privacy-focused translation service](https://techcrunch.com/2026/12/21/proton-takes-on-google-translate-with-a-privacy-focused-translation-service/) — TechCrunch, 2026-12-21
