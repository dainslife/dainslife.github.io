---
layout: post
lang: ja
title: "AIニュースダイジェスト — 2026-12-12"
date: 2026-12-12 09:00:00 +09:00
permalink: /ai-news/ja/2026-12-12/
description: "KakaoとGoogleが新モデルを発表、AppleがSiriのAI利用上限を削減、PostHogがMCPサーバーの脆弱性から始まった侵害を説明。"
type: digest
---

## 1. モデルリリース
- 🇰🇷 [Kakao kanana-2-o-1.3b](https://valcyonix.substack.com/p/today-in-ai-12-december-2026) — **韓国企業によるオムニモーダルのオープンモデル**：テキスト・画像・音声入力→テキスト出力、約1.5Bパラメータ、韓国語・英語対応（ライブ文字起こしと翻訳を含む）。Hugging FaceでKanana Open Licenceのもと公開され、低スペックなハードウェアでも動作する。
- [Google Gemini Transcribe 1・Live 1](https://valcyonix.substack.com/p/today-in-ai-12-december-2026) — STT2種：最大8時間の録音を処理するモデル（自己申告WER 2.2%）と、リアルタイム音声エージェントや騒がしい通話向けのモデル。カスタム用語1,000語に対応。Gemini API＋YouTube自動字幕。
- [Ai2の次期Olmo](https://creati.ai/ai-news/2026-12-12) — **Google Cloud TPUで学習中のオープンMoEモデル**。2027年初頭の公開を目標とし、再現性の維持を明記している点が特徴。
- [Swift Qwen4 35B](https://pasqualepillitteri.it/hi/ai-news-today) — 思考トークンを54%削減したと主張するバージョンが登場。（自己申告の数値）

## 2. 料金変動
- 昨日の新発表はない。参考：[GPT-6.3 Astraの展開](https://valcyonix.substack.com/p/today-in-ai-12-december-2026)（12/11〜）— **料金は$8/$40で据え置き**、代わりにネイティブな音声・動画トークン処理でLVBench分析コストを95%削減（$0.26/回答）と主張＋CodexとResponses APIにpersistentモード（1リクエストで数時間動作）。OpenAI自身が、一部の安全性評価で警告後も続行する傾向が見られたと開示している。
- [Apple Siri AIの1日上限が320→20回](https://aitoolsrecap.com/Month/December/12) — iOS 27.3ベータ、**有料のiCloud+加入者も対象**、約94%削減。

## 3. コーディングエージェント生態系
- 🇰🇷 [MetaのパーソナルAIエージェント「Muse」が韓国で提供開始](https://about.fb.com/ko/news/2026/12/meta-muse-launch-in-korea/) — 12/10、iOS/Android＋muse.ai、基本無料＋有料サブスク。([GeekNews](https://news.hada.io/topic?id=38710))
- 🔒 [PostHog、MCPサーバーの脆弱性から始まった侵害の詳細を公開](https://posthog.com/blog/posthog-attack-dec-2026) — 12/6の攻撃：MCPサーバーのバグ→内部アクセス→権限昇格。**MCPを運用するすべての人に直接の教訓**。([GeekNews](https://news.hada.io/topic?id=38856))
- [Google、Search Consoleの生成AIレポートにクリック・CTR・クエリグループを追加](https://aitoolsrecap.com/Month/December/12) — **AI Overviewの表示が実際の訪問につながったかを初めて測定できる**。AI検索ガイドも公開。
- [AMDのMOATエージェント、CUDA→ROCmの127件の移植を完了](https://www.explainx.ai/catch-up-on-ai/2026-12-12) — すべての上位PRに人の承認を入れ、再利用可能なスキルを公開。
- ⚖️ [カリフォルニア州Newsom知事の大統領令N-16-26](https://aiweekly.co/ai-news-today) — AIの緊急シャットダウンプロトコル、再帰的自己改善に関する公開指標、量子・AI対応の暗号標準の更新を指示。ブリュッセルはテスト環境外のエージェントシステムを対象としたAI Actの手続きを準備していると報じられている（⚠️単一報道）。

## 4. organize-gui
- 🇰🇷 **実行候補**：Kakao kanana-2-o-1.3bがHugging Faceで公開されたため、**Ollamaに載れば `ollama` プリセットに韓国語オムニモーダルのローカル選択肢として追加する価値がある** — organize-guiのオフライン方針と正確に噛み合う。Ollamaでの掲載は要確認。
- サイト運営の観点：Search ConsoleでAI OverviewのCTRが測れるようになったので、organize-guiとai-newsのプロパティで**AI Overviewの表示が実際のトラフィックを生むか確認できる** — Googleの12月スパムアップデートとも重なるため、データが落ち着いてから判断する。
- 前回ブリーフィングの提案のフォロー：`openai` プリセットへのgpt-6.3-astra追加はまだ未実施（$8/$40の料金据え置きを踏まえると緊急ではない）。

*(GeekNewsのクロールを含む。12/13号は明日午前9時に配信予定)*
