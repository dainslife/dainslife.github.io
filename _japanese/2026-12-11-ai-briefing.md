---
layout: post
lang: ja
title: "AIニュースダイジェスト — 2026-12-11"
date: 2026-12-11 09:00:00 +09:00
permalink: /ai-news/ja/2026-12-11/
description: "OpenAIがGPT-6.3 Astraを公開し旧モデルを退役させる一方、新しいコーディングエージェントツールやorganize-gui関連の話題も並んだ。"
type: digest
---

## 1. モデルリリース
- 🔥 [OpenAI、GPT-6.3 Astraを公開](https://openai.com/index/introducing-gpt-6-3-astra/) — フラッグシップ。**音声と動画を直接理解**し、長時間作業モードを追加。Terminal-Bench 4.1で67.3%。([GeekNews](https://news.hada.io/topic?id=38823))
  - 第三者評価：Artificial Analysis Intelligence Index **64点（2位）** — Claude Fable 5.2より1点低いが、**タスクあたりのコストは約1/4**。([artificialanalysis](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)) — 12/9の噂が実際に確認された事例。
- [Mistral AIの24Bマルチモーダル埋め込みモデル](https://af.net/realtime/ai-model-releases-december-2026/) — オープンウェイト（Apache 2.0）、画像検索R@1 80.2。
- [BeevR 12月まとめ](https://beevr.ai/blog/ai-model-releases-december-2026) — 12/1〜11で計18件のリリース。Anthropic、OpenAI、Gemini 4のテキスト系ラインに新規はなし。MiniMax M4は重み公開を予告している。
- ⚠️ Grok 4.8 — 12/9リリース説があったが、依然未確認。

## 2. 料金変動
- 🔥 [OpenAI、史上最大規模のモデル退役](https://theaicontroller.substack.com/p/ai-daily-9-six-models-die-friday) — **12/11付でgpt-5、gpt-5-mini/nano/pro、o3、o3-pro、さらにChatGPT Advanced/Standardの音声が終了**。代替は `gpt-6.1-sol`、`gpt-6.1-terra`、`gpt-6-luna`、音声はGPT-Liveへ移行。APIでgpt-5/o3系を使っている場合は直ちに移行が必要。([T-Minus AI移行表](https://www.tminusai.com/blog/what-changed-in-ai-november-2026))
- 新しい料金発表はなかった。

## 3. コーディングエージェント生態系
- [unslop-anything](https://github.com/erkamyaman/unslop-anything) — アプリやウェブの「AIっぽいUI」を見つけて直すエージェントスキル（Claude Code、Codex、Cursor、OpenCode対応）。([GeekNews](https://news.hada.io/topic?id=38837))
- [Baton](https://github.com/SongKye) — Claude Code、Codex、Antigravity、OpenCodeのセッションを1つのブラウザに集めるローカルファーストのダッシュボード。([GeekNews](https://news.hada.io/topic?id=38832))
- [Earendil Radiusが正式リリース](https://earendil.com/posts/radius/) — オープンソースエージェントPi向けの、複数プロバイダーの有料モデルゲートウェイ。([GeekNews](https://news.hada.io/topic?id=38830))
- [暗号学研究家がAnthropicとOpenAIの最新モデルへのアクセスを要求](https://cryptography-letter.ai) — セキュリティ研究のためのモデルアクセスに関する声明。([GeekNews](https://news.hada.io/topic?id=38826))

## 4. organize-gui
- **すぐ実行可能**：`openai` プリセットの推奨モデル一覧に `gpt-6.3-astra` を追加する（確認後）＋gpt-5/o3系が12/11付で退役したため、ドキュメントとプリセットに残る旧モデルへの言及を整理する。PROVIDER_CATALOGは `organize_gui/nl_parser.py` にある。
- 参考：[Claude CodeプラグインAtlas](https://news.hada.io/topic?id=38794)のような「コード可視化」アプローチも、organize-guiの構造を理解するうえで有用なパターンだ。

*(GeekNewsのクロールを含む。12/12号は明日午前9時に配信予定)*
