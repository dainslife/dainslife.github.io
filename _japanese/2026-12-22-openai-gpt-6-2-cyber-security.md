---
title: "OpenAI、セキュリティ特化GPT-6.2 Cyber公開…拒否制限を緩和"
date: 2026-12-22 21:37:57 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: ja
permalink: /ai-news/ja/2026-12-22/openai-gpt-6-2-cyber-security/
description: "OpenAIは12月21日、サイバーセキュリティ特化モデルGPT-6.2 Cyberを公開し、審査済みの防御チーム向けに一部汎用モデルの拒否制限を緩和した。エクスプロイト発見と修正を狙うが、利用は選別されたプログラムに限られ、価格は非公開だ。"
tags: [openai, safety]
---

OpenAIは12月21日、サイバーセキュリティ特化モデルGPT-6.2 Cyberを公開し、審査済みの防御チーム向けに一部モデルの拒否制限を緩和した。新モデルは脆弱性のエクスプロイト発見、修正、自ら作った修正の堅牢性を試すレッドチーミングに特化する。同社は強力なサイバー能力をより多くの防御者に届けつつ、悪用への統制も強めたと述べた。

## 背景
OpenAIは12月21日、GPT-6.2 CyberとDaybreakプログラムの利用拡大を発表した。TechCrunchによると、同社は9月に脆弱な防御者のためDaybreakへのアクセスを10億ドル規模で支援すると約束したが、そのうちどれだけ使われたかは明らかにしていない。AIによって増えた攻撃試行にセキュリティ担当者が直面する中での発表だった。

## 根拠
OpenAIはGPT-6.2 Cyberを、エクスプロイトの発見、関連バグの修正、自らの修正の堅牢性を試すレッドチーミングで最も強力なモデルだと説明した。またGPT-6.3 Astra、GPT-6 Astra、GPT-6.1 Solという最も有能な汎用モデル3種について、ゼロデイ脆弱性の発見・検証・修正などのサイバーセキュリティ作業に対する拒否を減らし、利用を広げるとした。

Daybreak Redの選ばれた顧客はAmazon Bedrockを含む経路でGPT-6.2 Cyberを利用できる。すべてのDaybreak Red顧客は拒否が減ったGPT-6.3 Astraにもアクセスできるが、特定の攻撃的セキュリティ作業への制限は残る。Daybreak Blueにはより多くの個人と企業を招き、GPT-6 AstraとGPT-6.1 Solを拒否制限を緩めた状態で試させる。

OpenAIの評価では、GPT-6.2 Cyberは既知の脆弱性から任意コード実行に至れるかを試すExploitBench Plusで82.7%の事例で任意コード実行に成功した。同じ評価でGemini Titaniumは63.5%、Claude Mythos 5.2は36.5%で、GPT-6.2 CyberはGeminiモデルより出力トークンを5倍以上少なく使った。GPT-6.2 CyberとGPT-6.3 AstraはExploitGymで75%超、Binary ExploitBenchで90%超の試行で動作するエクスプロイトを作り、DeepBinaryで推定報奨金100万ドル超のWindowsカーネル脆弱性をそれぞれ発見したと同社はいう。

OpenAIは内部試験でGPT-6.2 Cyberがルーターや最新ソフトウェアのスマートフォンに遠隔から悪用可能な脆弱性を見つけ、ルーターのファームウェアを直接修正したとも述べた。TechCrunchによると、GPT-6.2 CyberはExploitBench Plusを完了するのにGPT-6.3 Astraの2倍の出力トークンを使い、OpenAIはコストに関する質問に答えなかった。

## 意味
審査済みのセキュリティチームには、防御作業に必要な脆弱性分析や修正を自動化する選択肢が増えるという意味だ。特にバイナリやファームウェアを扱い、攻撃経路を再現する作業では拒否制限の緩和が役立つ可能性がある。一方、利用は承認済み組織に限られ、OpenAIは承認済みの利用者にも高リスク活動を防ぐ統制を加えたとしている。同様の能力を持つオープンウェイトモデルを防御者が使える状況で、防御者にだけ制限を課す公平性の問題も指摘される。

## 限界と反論
GPT-6.2 Cyberは誰でも使える公開モデルではなく、Daybreak RedまたはBlueの審査と招待が必要だ。価格は公開されておらず、評価で出力トークンをより多く使う点は費用負担を増やし得る。GPT-6.3 Astraには特定の攻撃的セキュリティ作業への制限が残る。

## まだ分からないこと
GPT-6.2 Cyberの価格、一般APIでの提供有無、Daybreak Blueをより多くの組織へ広げる時期は公表されていない。同社が公開したベンチマークの独立した再現結果もまだ確認されていない。

## 出典
- [Introducing GPT‑6.2 Cyber and cyber-critical models in Daybreak](https://openai.com/index/introducing-gpt-6-2-cyber) — OpenAI, 2026-12-21
- [OpenAI is loosening restrictions on its models for cybersecurity pros](https://techcrunch.com/2026/12/21/openai-is-loosening-restrictions-on-its-models-for-cybersecurity-pros/) — TechCrunch, 2026-12-21
