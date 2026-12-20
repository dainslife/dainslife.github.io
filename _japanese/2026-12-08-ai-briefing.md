---
layout: post
lang: ja
title: "AIニュースダイジェスト — 2026-12-08"
date: 2026-12-08 09:00:00 +09:00
permalink: /ai-news/ja/2026-12-08/
description: "Googleの画像モデルNano Banana 3とMeta Muse Ember 1.1の値下げが、新リリースとコーディングエージェント生態系の話題を引っ張った一日。"
type: digest
---

## 1. モデルリリース
- [Google Nano Banana 3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) — 画像モデル。オブジェクト単位の精密編集、レイヤー分離、透過・タイポグラフィ制御、Adobe・Figma連携。([GeekNews](https://news.hada.io/topic?id=38617)、[Yahoo Tech](https://tech.yahoo.com/ai/gemini/articles/google-launches-nano-banana-3-194603302.html))
- [Meta Muse Ember 1.1](https://sirumors.com/n/s-511ffad9b356) — エージェント・コーディング・マルチモーダル性能の向上＋**API値下げと長文プロンプト割増の廃止**（「効率フロンティア」として位置づけ）。([pymnts](https://www.pymnts.com/news/artificial-intelligence/2026/meta-targets-business-workflows-with-efficiency-focused-muse-ember-1-1-model/))
- [Alibaba HappyWan](https://goremy.ai/blog/articles/alibaba-happywan-45-second-video-model) — 45秒のAI動画生成モデル。同じ場で [Qwen4-35B-A3B](https://finance.yahoo.com/technology/ai/articles/alibaba-nyse-baba-unveils-qwen4-151237586.html) も正式発表（オープンウェイト、金融タスク向け）。
- [Tripo H3.5](https://prnewswire.com/news-releases/tripo-ai-introduces-h3-5--a-print-ready-true-fidelity-frontier-3d-native-foundation-model-302958826.html) — 3Dネイティブの基盤モデル（印刷可能な精度）。
- [GigaAIの2つのワールドアクションモデル](https://sintelligent.org/en/tile/cmxewls9l002yzed1b8fgq1k0) — ロボット向け。重みのライセンスは非公開。

## 2. 料金変動
- [Meta Muse Ember 1.1](https://sirumors.com/n/s-511ffad9b356) — API基本料金の引き下げ＋長文プロンプト割増の廃止。今週最大の料金ニュース。
- 他の主要プロバイダーからの料金発表はなかった。（参考：Gemini 4 Carbon/Argonの$4/$20への値上げは12/1施行済み。）

## 3. コーディングエージェント生態系
- [OpenAI Codex「Capture」プラグイン](https://help.openai.com/ko-kr/articles/20001731-capturing-screenshots-and-videos-in-codex) — Codexが実行中のアプリを直接操作してスクリーンショットやデモ動画を撮り、PRに添付する。レビュー担当者はチェックアウトせずに画面を確認できる。([GeekNews](https://news.hada.io/topic?id=38633))
- [GitHub Next「Projections」](https://github.com/githubnext/projections) — コードを読む前に、PRでの公開API・DBスキーマ・サービス依存関係の変化を示すオープンソースのレビューツール。([GeekNews](https://news.hada.io/topic?id=38635))
- [Googleの12月スパムアップデート](https://arrow-ai.us/blog/ai-news-december-2026/)が12/8開始 — サイト運営者は順位変動に注意。
- 韓国コミュニティ：[Node.jsの12/9セキュリティアップデート予告](https://nodejs.org/en/blog/vulnerability/december-2026-security-releases) ([GeekNews](https://news.hada.io/topic?id=38640))

## 4. organize-gui
- 緊急の項目はない。**Meta Muse Ember 1.1** は実用的な候補 — **OpenRouterのカスタムエンドポイント経由ならコード変更なしですでに使える**（カタログの `openrouter` プリセットにモデル名を入れるだけ）。OpenRouterに掲載されたらネイティブプリセットの追加を検討する。
- 注記：検索露出の観点ではGoogleのスパムアップデートが始まったばかりなので、サイト（organize-guiとai-news）のトラフィック変化はロールアウト完了後に判断するのが正確だ。
