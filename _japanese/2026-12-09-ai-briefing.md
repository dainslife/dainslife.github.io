---
layout: post
lang: ja
title: "AIニュースダイジェスト — 2026-12-09"
date: 2026-12-09 09:00:00 +09:00
permalink: /ai-news/ja/2026-12-09/
description: "Meta Muse Ember 1.1の正式発表とOpenRouter「State of AI 2026」が中心。ローカルLLMの実験記事も取り上げる。"
type: digest
---

## 1. モデルリリース
- [Meta Muse Ember 1.1が正式公開](https://www.marktechpost.com/2026/12/09/meta-muse-ember-1-1-release/) — **小規模モデル基準で30%安**、エージェントのサブタスク専用に設計。12/8の報道の公式分析版。([sirumors](https://sirumors.com/n/s-511ffad9b356) — 前日のまとめ)
- ⚠️ [Grok 4.8が本日、GPT 6.3 Astraが前倒しで登場との噂](https://x.com/testingcatalog/status/2130590215735525772) — 出典は予測アカウントのため噂。確認できれば次のブリーフィングに載せる。
- [Claude Fable 5.2、5時間で準惑星候補を発見](https://aiweekly.co/ai-news-today/edition/2026-12-09) — 科学探査エージェントの一例。
- 新しいオープンウェイトLLMはなかった。（12月累計：17モデル中11がオープンウェイト — [af.net集計](https://af.net/realtime/ai-model-releases-december-2026/)）

## 2. 料金変動
- 昨日の新発表はない。Muse Ember 1.1の30%安が今週の話題（上の1.参照）。

## 3. コーディングエージェント生態系
- 🔥 [OpenRouter「State of AI 2026」](https://openrouter.ai/state-of-ai/2026) — 1年間で**3,130兆トークン**を処理（前年比約25倍）、支出は約9倍。モデル別シェアのデータも含まれ、ルーティングやプリセット選択に役立つ。([GeekNews](https://news.hada.io/topic?id=38624))
- [ローカルLLMで開発する時代が来たか？](https://blog.klabbet.com/2026/12/07/local-llm-development-is-here/) — ローカルQwen4 35B A3BとGPT Terra 6.1の実使用比較：速度は同程度だが、Qwen4は修正依頼が多かった。([GeekNews](https://news.hada.io/topic?id=38628))
- [World Mechanics](https://mlq.ai/news/world-mechanics-launches-with-30m-a16z-led-pre-seed-to-decode-physical-world-ai-models/) — a16z主導で$30Mのプレシード。物理世界のAIモデルを研究するPBC。
- エージェントCLI（Claude Code・Codex・OpenCode）自体の更新は昨日確認できなかった。⚠️ GrokがホリデーリリースとしてTesla車両に搭載され、テキスト送信に対応 — SNS由来の情報。

## 4. organize-gui
- **実行提案**：OpenRouter State of AI 2026のモデルシェアデータを見て、`openrouter` プリセットの推奨モデル一覧を更新する価値がある — 利用者の多いモデル順に並べればプリセットの実用性が上がる。
- 保留中：Amazon Ergoのネイティブプリセット（Bedrock認証の実装が必要）。

*(GeekNewsのクロールを含む。明日午前9時に12/10号として配信予定)*
