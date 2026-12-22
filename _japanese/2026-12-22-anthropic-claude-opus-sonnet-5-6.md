---
title: "Anthropic、Claude Opus 5.6とSonnet 5.6を公開"
date: 2026-12-22 21:37:57 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: ja
permalink: /ai-news/ja/2026-12-22/anthropic-claude-opus-sonnet-5-6/
description: "Anthropicは12月21日、Claude Opus 5.6とClaude Sonnet 5.6を公開した。両モデルは前世代と同じトークン価格を維持しながらコーディング・分析・3D設計を高め、生物学・サイバーセキュリティ・暗号・LLMの事前学習の一部を旧モデルへ回す保守的なセーフガードを備えた。"
tags: [anthropic, benchmarks, safety]
---

Anthropicは12月21日、Claude Opus 5.6とClaude Sonnet 5.6を公開した。両モデルは前世代と同じトークン価格を維持しながらコーディング・分析・デザインの性能を高め、高リスクの一部リクエストを以前のモデルへ回すセーフガードも備えた。同社はOpus 5.6の一般公開も保護を強化するため遅らせたと述べた。

## 背景
Anthropicは12月21日に両モデルを発表した。TechCrunchによると、9月にOpus 5.5とSonnet 5.5を公開してから約3か月ぶりの更新である。同社は以前、次のOpusからLLMの事前学習研究を遮断すると予告しており、今回のモデルには生物学・サイバーセキュリティ・暗号も含むセーフガードが適用された。

## 根拠
Anthropicは、Opus 5.6がOpus 5.5より大きく向上しつつ価格は同じだと述べた。入力100万トークン当たり4ドル、出力100万トークン当たり20ドルである。Sonnet 5.6は入力100万トークン当たり2ドル、出力100万トークン当たり10ドルで前世代と同じだ。Opus 5.6は資料をより深く読み、作業をより多く検証し、視覚・空間認識の改善によりシミュレーション、可視化、フロントエンドのウェブ作業、密度の高い図表や文書、3Dモデル、画像・動画の制作で向上したという。Sonnet 5.6はclaude.aiの無料プランの既定モデルになった。

両モデルはClaude Duetへ順次展開され、空間能力の向上は指示から3Dモデルを作成・調整する新しいアーティファクトClaude 3D Buildsに生かされる。同社は対象の有料プランで12月21日から1月3日まで利用上限を最大2倍にすると述べた。両モデルはAWS、Google Cloud、Microsoft Foundryを含む各プラットフォームで公開当日から利用できる。

Anthropicが公開した表では、Opus 5.6はAA Intelligence Index v5.1で65点、Sonnet 5.6は59点である。同じ表でGPT-6.3 Astraは61点、Gemini 4 Neonは59点、Gemini Heliumは55点だった。Terminal-Bench 4.1ではOpus 5.6が73.0%、Sonnet 5.6が67.9%である。同社はOpus 5.6が最大推論強度で自社AAチャートの首位に立ち、HighではGPT-6.3 Astraの最高点61と同等の点数を約3分の1のコストで出したと説明した。

セーフガードは生物学、サイバーセキュリティ、暗号、LLMの事前学習に限った狭いAI研究分野を対象とする。日常的なコーディングや一般的な機械学習は事前学習の遮断対象ではない。多くの場合、対象リクエストは以前のモデルへ転送される。Anthropicは保守的すぎて価値ある作業の一部を妨げる可能性があると認めた。

## 意味
開発者にとってOpus 5.6は同じトークン単価でコーディングやエージェント作業の向上を期待でき、Sonnet 5.6は無料ユーザーと大量処理の既定の選択肢になるという意味だ。同時に、より積極的な分類器が高リスクの依頼に介入し、一部の利用者は最新モデルではなく旧モデルの回答を受け取る可能性がある。Anthropicは誤検知の削減に伴って制限を狭めていくと説明している。

## 限界と反論
Anthropic自身、セーフガードが保守的で価値ある作業を妨げうると認めた。TechCrunchは、新しい3Dモデリング機能が実際の現場で専用CADソフトウェアとどう渡り合うかは見極めが必要だと指摘した。

## まだ分からないこと
新しいセーフガードの実際の誤検知率や正当な研究への影響は公表されていない。Anthropicは誤検知を減らしながら制限を緩めるとしたが、具体的な日程は示していない。

## 出典
- [Claude Opus 5.6 and Claude Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) — Anthropic, 2026-12-21
- [Anthropic releases new Sonnet and Opus models with enhanced 3D skills](https://techcrunch.com/2026/12/21/anthropic-releases-new-sonnet-and-opus-models-with-enhanced-3d-skills/) — TechCrunch, 2026-12-21
