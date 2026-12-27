---
title: "Google、Geminiに暗号解析の安全装置…利用方針も改定"
date: 2026-12-28 08:00:10 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: ja
permalink: /ai-news/ja/2026-12-28/google-gemini-cryptanalysis-safeguards/
description: "Googleは、最新のGeminiモデルで広く使われている暗号を解読・弱体化する用途を防ぐ安全装置の導入を開始し、生成AIの利用方針でも広く使われている暗号の安全性を低下させる用途を禁止することをより明確にすると明らかにした。"
tags: [google, safety]
---

Googleは、最新のGeminiモデルで広く使われている暗号を解読・弱体化する用途を防ぐ安全装置の導入を開始し、生成AIの利用方針でも広く使われている暗号の安全性を低下させる用途を禁止することをより明確にすると明らかにした。発表は12月27日にGoogle DeepMindのブログで公開され、同日にTechCrunchが報じた。

## 背景
Google DeepMindによると、暗号解析の技術が最近急速に進展し、AIを使った攻撃が広く使われている暗号を破るリスクが高まっている。今月上旬、米国家安全保障局（NSA）と米サイバーセキュリティ・インフラセキュリティ庁（CISA）、米国家サイバー局長室（ONCD）は12月2日、耐量子暗号への移行を加速するよう勧告し、Googleも他のAI企業やインターネット企業とともに移行への支援を約束した。TechCrunchによると、AnthropicとOpenAIもインターネットを保護する一部の暗号に弱点を見つけたと発表し、それを巡る混乱と憶測がビットコインなど暗号資産の大規模な売りにつながった。両社は、その弱点は一般社会にとって差し迫った脅威ではないと述べた。 ⚠️

## 根拠
Google DeepMindは、防御側との広範な議論と米国政府との連携を経て、生成AIの禁止利用方針（Generative AI Prohibited Use Policy）を改定すると述べた。改定では、広く使われている暗号の安全性を低下させるためにモデルを使うことが禁止されている点をより明確にする（[Google DeepMindの発表](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)、[TechCrunch](https://techcrunch.com/2026/12/27/google-says-its-adding-guardrails-to-prevent-gemini-from-weakening-cryptography/)）。

あわせて、最新のGeminiモデルであるCarbonとNeonから安全装置の段階的な導入を開始した。この安全装置は、Geminiが広く使われている暗号方式を破ったり、暗号の基礎にある困難性の仮定を弱めたり、暗号に影響を与える形で計算量クラス間の隔たりを縮めたりするために使われるのを防ぐことを目的とする（[Google DeepMindの発表](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)）。

Googleは、防御的なセキュリティ、教育、その他の科学分野への影響を最小限にとどめるよう配慮したと述べ、ガードレールの影響は「ごく限られた特定のリクエスト」にとどまると見込んでいることを説明した。セキュリティ関係者は、Geminiを使ってコードを耐量子暗号へ移行したり、暗号ライブラリでソフトウェアを保護したりする作業を続けられる（[Google DeepMindの発表](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)、[TechCrunch](https://techcrunch.com/2026/12/27/google-says-its-adding-guardrails-to-prevent-gemini-from-weakening-cryptography/)）。

同社はまた、暗号学・暗号解析アルゴリズムの教科書的な学習や、数学的証明の生成・検証を引き続き支援すると述べた。Geminiは一般的な数学や科学の問い合わせにも引き続き使えるという。 ⚠️

Googleは、暗号解析のような両用技術を扱うAIガードレールが、時に不要な拒否を生じさせうることを認め、誤検知を減らすため安全装置を継続的に改善すると述べた（[Google DeepMindの発表](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)、[TechCrunch](https://techcrunch.com/2026/12/27/google-says-its-adding-guardrails-to-prevent-gemini-from-weakening-cryptography/)）。

## 意味
今回の発表は、AIが暗号解析やサイバー攻撃に悪用されうるという懸念が、モデルの実際の拒否動作と利用規約に移された事例と見ることができる。セキュリティ研究者や開発者にとっては、Geminiが暗号の脆弱性や暗号の理論的土台を扱う一部のリクエストを拒否する可能性があるという意味であり、そうした用途でモデルを活用してきた作業の流れを調整する必要が出てくるかもしれない。Googleは影響が限定的になると見込んでいるが、許可されるかどうかがリクエストの目的によって分かれるため、研究者が事前に結果を見通すのは難しくなる可能性がある。

## 限界と反論
最大の反論は、正当な研究や防御活動まで委縮しかねないという点である。Google自身が不要な拒否が起こりうると認めているだけに、安全装置が実際にはより広いリクエストを遮る可能性が残る。TechCrunchは、AnthropicがAI研究へのClaudeの利用を制限すると発表して広く批判された後、ソーシャルメディアの一部のユーザーがGoogleも同様の道を進んでいると指摘したと伝えた。 ⚠️

## まだ分からないこと
GeminiアプリとAPIでそれぞれ安全装置がどのリクエストを拒否するのか、実際に拒否がどの程度の頻度で起きるのかは公表されていない。改定された利用方針の最終的な文言や施行時期も確認されていない。

## 出典
- [Dedicated cryptanalysis safeguards for Gemini](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/) — Google DeepMind, 2026-12-27
- [Google says it's adding guardrails to prevent Gemini from weakening cryptography](https://techcrunch.com/2026/12/27/google-says-its-adding-guardrails-to-prevent-gemini-from-weakening-cryptography/) — TechCrunch, 2026-12-27
