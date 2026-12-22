---
title: "OpenRouter、四半期監査通過の提供者だけを選べるVerified ZDRを開始"
date: 2026-12-23 08:00:17 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: ja
permalink: /ai-news/ja/2026-12-23/openrouter-verified-zdr-privacy-tier/
description: "OpenRouterは四半期の独立監査かStripeのベンダーセキュリティ評価を通過した提供者にだけリクエストを送るVerified ZDR層を開始した。初日から127モデルが対象で、すべてのプランで無料だ。"
tags: [safety]
---

OpenRouterは12月21日、提供者の検証を強化した「Verified ZDR」層を開始した。四半期ごとの独立したセキュリティ監査か、Stripeのベンダーセキュリティ評価を通過した提供者にだけリクエストを送る選択肢で、初日から127モデルが対象だ。ZDRは提供者がリクエスト処理後にプロンプトと応答を保存しない約束であり、Verified ZDRは標準ZDRに外部検証の要件を加えたものだ。

## 背景

OpenRouterはすでに、提供者がプロンプトと応答を保存しないと自ら確認する標準ZDRを運用し、自動のカナリアテストとフィンガープリンティング検査を並行してきた。同社は約束だけでは実際のシステムがそう動くか分からないとして、独立監査かセキュリティ評価を加えたVerified ZDRを作った。ZDRの定義では、プロンプト・補完・画像・ファイル・ツールの入出力が永続保存されたりログや可観測性ツールに記録されたりせず、訓練・評価・人間によるレビューに使われないことが求められる。法律で必要な悪用防止の保存などの許容される例外は、保存期間とともにエンドポイントに表示される。

## 根拠

Verified ZDRの提供者は、四半期ごとの独立したセキュリティ監査を受けるか、大手クラウドとファーストパーティ研究所向けのStripeベンダーセキュリティ評価を通過しなければならない。監査ルートではModalが最初の資格提供者で、Google Vertex、Amazon Bedrock、OpenAIはStripeルートで資格を得た。

監査は承認されたセキュリティ会社が提供者の推論リクエスト経路全体をソースコードを中心に検討し、ログ・キャッシュ・ストレージ・テレメトリ・クラウド設定を確認する方式だ。提供者が監査人に直接費用を払い、OpenRouterは監査・掲載の手数料を受け取らず、報告書全文は提供者とOpenRouterの双方に届く。

Verified ZDRはすべてのプランで無料だ。利用者はプライバシー設定で「Verified ZDR only」を有効にし、対象の提供者にだけリクエストを送れる。企業の管理者は組織全体にこれを強制できる。既存のZDR利用者が変えるものはなく、提供者の選択肢を減らすVerified専用ルーティングは任意で有効にする。

OpenRouterはZDRの有無にかかわらず、すべてのエンドポイントにカナリアプローブとフィンガープリンティング検査を送る。カナリアは権限のない認証情報や固有のリンクなど使い捨てのえさで、応答後に誰かが読めば保存や漏えいの痕跡をとらえる。対象は88社の提供者の1,436エンドポイントに及ぶ。フィンガープリンティングは宣伝されたモデル・チェックポイントの正確さ、隠れた転送やルーティングの混在、キャッシュの動作と分離を確認する。

## 意味

開発者と企業にとっては、OpenRouterで機密性の高いリクエストを送るとき、自己申告にとどまる標準ZDRの提供者と、外部の監査・評価を受けた提供者を区別して選べるようになったという意味だ。Verified専用ルーティングは第三者の検証を通ったエンドポイントだけを残すため選択肢は減るが、データ保存の約束を実際のシステムの水準で確かめる目的に合わせて選べる。同社はこの層をすべてのプランで無料にした。

## 限界と反論

Superpower Dailyは、カナリアのわなは保存されたプロンプトが後で使われることは捕まえられても、誰も触れなかったコピーが削除されたことまでは証明できないと指摘した。同社も、カナリアプローブだけではプロンプトが実際に削除されたことを証明できないため監査を導入したと説明する。

Verified ZDRでも検証経路は同じではない。Modalのように四半期の独立監査を受ける提供者とは異なり、大手クラウドやファーストパーティ研究所はStripeのベンダーセキュリティ評価で資格を得る。監査はある時点のシステムのスナップショットなので、提供者は3か月ごとに再審査を受けなければバッジを維持できない。Verified専用のルーティングは標準ZDRの提供者を除くため、選択肢を狭める。

## まだ分からないこと

Verified専用ルーティングで実際に残るエンドポイント数とモデルの一覧は、公開記事で数値として示されていない。個々の提供者の監査報告書の公開概要や発見事項は確認されていない。監査やStripe評価がデータ削除をどの水準まで確認しているかについての独立した分析も確認されていない。

## 出典
- [Introducing Verified ZDR](https://openrouter.ai/blog/announcements/verified-zdr/) — OpenRouter, 2026-12-21
- [Securing the inference supply chain: how OpenRouter tests and audits providers](https://openrouter.ai/blog/announcements/securing-the-inference-supply-chain/) — OpenRouter, 2026-12-21
- [OpenRouter adds free privacy verification and continuous checks of AI providers](https://superpowerdaily.com/posts/openrouter-adds-free-privacy-verification-and-continuous-checks-of-ai-providers) — Superpower Daily, 2026-12-21
