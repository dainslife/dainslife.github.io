---
layout: post
lang: ja
title: "AIニュースダイジェスト — 2026-12-07"
date: 2026-12-07 09:00:00 +09:00
permalink: /ai-news/ja/2026-12-07/
description: "Cohereの新しい音声認識モデルを筆頭に、Gemini APIの値上げ、エージェント相互運用の取り組み、耐量子暗号への動きが並んだ一日。"
type: digest
---

## 1. モデルリリース
- [Cohere Transcribe 2 + Nano](https://cryptobriefing.com/cohere-launches-transcribe-2-nano-models) — 第2世代のSTT。4億5000万パラメータのNanoはオープンウェイトで、ノートPCでも動く。新しいテキストLLM・コーディングモデルのリリースはなかった。
- ⚠️ [Meta Muse AIエージェント、EUで提供開始](https://arrow-ai.us/blog/ai-news-december-2026/) — 単一ソースのため未確認。

## 2. 料金変動
- [Gemini 4 Carbon/Argon](https://www.maximem.ai/blog/gemini-api-pricing-2026) の導入価格が終了：$2/$10 → $4/$20（キャッシュ$0.20、バッチ2倍）— 12/1より適用。

## 3. コーディングエージェント生態系
- [NVIDIA、OpenAI、Microsoft（＋Notion）がエージェント相互運用コンソーシアムを結成](https://finance.yahoo.com/news/nvidia-openai-microsoft-form-consortium-173107909.html) — 「Interoperable Context」標準を通じてスキル、プラグイン、指示を共有する。
- [AnthropicとOpenAI、耐量子暗号への移行を加速](https://finance.yahoo.com/news/anthropic-openai-advance-post-quantum-115841166.html) — 2027年前半へ前倒し（「AIが暗号の脆弱性を発見」の続報）。
- エージェントCLIのバージョン更新はなかった。

## 4. organize-gui
- 緊急の項目はない。カタログ追加の最有力候補は [Amazon Ergo](https://opencode.ai/data/amazon/ergo-1-0)（$1/$3、Bedrock）— AWS認証の実装が必要な別タスク。
- 注記：上記の値上げは `gemini` プリセットの利用者に影響する（アプリ側の変更は不要）。
