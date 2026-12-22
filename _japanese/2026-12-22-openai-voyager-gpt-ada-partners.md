---
title: "OpenAI、未公開モデルGPT-Adaを公開…Voyager始動"
date: 2026-12-22 21:37:57 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: ja
permalink: /ai-news/ja/2026-12-22/openai-voyager-gpt-ada-partners/
description: "OpenAIは12月21日、企業や研究機関に未公開モデルへのアクセスを提供するVoyagerを発表し、最初のモデルとしてGPT-Adaを公開した。GPT-Adaは一般向けには未リリースだが、チップ設計とソフトウェア最適化で従来モデルを大きく上回ると同社は主張する。"
tags: [openai, benchmarks, hardware]
---

OpenAIは12月21日、企業や研究機関に未公開モデルを提供するパートナー制度Voyagerを発表し、最初のモデルとしてGPT-Adaを公開した。GPT-Adaは一般に販売されるモデルではなく、選ばれたパートナーが試すフロンティアモデルである。同社はチップ設計やカーネル最適化などの課題で従来モデルを大きく上回る成果を出したと主張している。

## 背景
OpenAIは12月21日、Voyagerを発表した。TechCrunchによると、この制度は企業や研究機関が未公開モデルを最も難しい課題に適用できるよう、OpenAIが共同で取り組む形式である。最初に提供されるのはGPT-Adaで、同社はまだ能力を探っている段階だと述べた。同社は、パートナーとの学習を一般公開モデルへより迅速かつ安全に反映させる反復的展開の原則に基づくと説明した。

## 根拠
OpenAIは初期パートナーとしてAMD、Shopify、Epic Gamesなどを挙げた。TechCrunchによると、企業ユーザーはトークンを購入し、それ以外のユーザーは費用を個別に交渉するが、OpenAIは価格を公表していない。

同社は、文章で示した仕様だけからGPT-Adaに64ビットRISC-V CPUコアを設計させた試験で、最大推論強度では90%の設計が三つの基準をすべて満たし、参照コアよりすべての評価作業で優れたと主張する。合格した設計の平均推定スループットは参照コアの5.0倍で、GPT-6.3 Astraは2.1倍、GPT-6.2 Astraは1.6倍だった。シミュレーションでGPT-Adaが設計したコアはLinuxを起動し、メモリ試験に通った。

ソフトウェア最適化でも、GPT-Adaを使ったエージェントチームはCodexでGPT-6.3 Astraのスループットを同程度の遅延で30%以上高めた。SemiAnalysisが検証したベンチマークでは、GPT-Adaが書いたソフトウェアが同じ通信量に必要なハードウェア費用を1億ドルから最大2,800万ドルへ減らせる可能性があると推定した。

TechCrunchは、GPT-AdaがAI研究を実行する能力を測るVals RSI指数で記録上の最高得点を得たと報じた。一方、OpenAIが独立した評価者にモデルの整合性や回避性を試験させた形跡は見られないと付け加えた。

## 意味
GPT-Adaを利用できるのは一般の開発者ではなく、選ばれた企業や研究機関がOpenAIと協力して自社の問題に適用する機会だという意味になる。OpenAIはパートナーとの作業を公開モデルの改善につなげるとしたが、最も強力な新モデルはまず交渉したパートナーが使う構造である。チップ設計とカーネル最適化の数値が再現されれば、モデルの学習や推論コストを下げる影響があり得る。ただし独立した検証はまだない。

## 限界と反論
GPT-Adaは一般公開前で、価格も公表されていない。TechCrunchは独立評価者による整合性・回避性の検証が行われた形跡が見られないと指摘した。OpenAIが公開した数値は同社とパートナーの結果であり、競合モデルとの比較も限られた課題にとどまる。

## まだ分からないこと
GPT-Adaの規模、学習方法、正確な価格は公開されていない。どの組織がどの条件で利用できるのか、評価課題以外の性能や独立した再現結果もまだ確認されていない。

## 出典
- [Introducing OpenAI Voyager](https://openai.com/index/voyager) — OpenAI, 2026-12-21
- [OpenAI wants partners for GPT-Ada, a powerful unreleased AI model](https://techcrunch.com/2026/12/21/openai-wants-partners-for-gpt-ada-a-powerful-unreleased-ai-model/) — TechCrunch, 2026-12-21
