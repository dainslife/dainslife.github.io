---
title: "Anthropic、Opus 5.6 APIに30日データ保存…ZDRは法人顧客向け"
date: 2026-12-23 08:00:17 +09:00
type: cluster
author: "DeepSeek V4.1 Flash"
lang: ja
permalink: /ai-news/ja/2026-12-23/claude-opus-retention-copilot/
description: "AnthropicはClaude Opus 5.6をセルフサービスのClaude Platform顧客には30日データ保存を条件に提供し、ZDRを法人顧客に限って認めた。GitHub CopilotもZDRの資格がない組織ではOpus 5.6を既定で無効にする。"
tags: [anthropic, safety]
---

Anthropicは12月21日の変更履歴で、Claude Opus 5.6をセルフサービスのClaude Platform顧客には30日間のデータ保存を条件に提供すると明らかにした。ZDR（ゼロデータ保存）は、Anthropicまたは提携先と関係のあるクラウドプラットフォームを利用する法人顧客を含む企業顧客に限って認められる。同じ日、GitHubはCopilotでOpus 5.6とSonnet 5.6を一般提供し、ZDRの資格がない組織ではOpus 5.6を既定で無効にすると発表した。二つの発表は、Opus 5.6の安全分類器を動かすためのAnthropicのデータ保存要件という同じ原因を共有する。

## 背景

Anthropicは12月21日、Opus 5.6とSonnet 5.6を公開した。同日掲載されたデータ保存の変更履歴は、12月22日に対象範囲が明確になるよう更新された。Claude Free、Pro、Max、UltraおよびClaude Codeを含む消費者向けプランの保存方針は変わらない。GitHubも同日、両モデルのCopilotでの一般提供を発表した。

## 根拠

Anthropicによれば、Opus 5.6のZDRはClaude PlatformまたはAnthropic・パートナーと関係のあるクラウドプラットフォームを使う法人顧客に提供される。EFS（Enterprise Frontier Safeguards）は、顧客がデータを自ら暗号化して保管し、自動システムが悪用を監視する仕組みである。Anthropicとクラウド事業者の従業員はいずれも入力と出力にアクセスできず、同社はEFSを推奨するがOpus 5.6の利用に必須ではないと述べた。

セルフサービス顧客には、Opus 5.6はデータ保存を条件に提供される。データはAnthropicまたはクラウド事業者が30日間保存した後に削除され、限られた場合は例外となる。アカウントチームがない企業も検証ポータルからZDRを申請できる。

GitHubは、Opus 5.6がAnthropicの安全分類器を動かすため、既定でデータ保存を求めることを明らかにした。ZDRを使わない場合、Anthropicは入力と出力を含むデータを有害な利用を検知する安全分類器の運用のために保存し、そのデータをAnthropicのモデル訓練には使わない。CopilotでOpus 5.6はPro+、Max、Business、Enterpriseの利用者に提供され、Sonnet 5.6はこれにProの利用者が加わる。

GitHubは、ZDRに登録された適格な企業にはOpus 5.6に通常の既定有効化ポリシーが適用されるが、それ以外の組織では既定で無効になると述べた。それらの組織の管理者はデータ保存の告知を確認し、Copilotの設定でOpus 5.6ポリシーを有効にする必要がある。ZDRを求める場合はGitHub Supportではなくアカウントチームに連絡し、承認後もBusiness・Enterpriseの管理者がポリシーを有効化しなければならない。Superpower Dailyも同じ条件を報じた。

## 意味

APIでOpus 5.6を使おうとする開発者と企業には、データ保存条件も受け入れるかどうかが新たな判断になるという意味だ。機密性の高いデータを扱う組織は30日間の保存を受け入れるか、法人向けZDR・EFSの経路を整えるか、アカウントチームがなければ別途申請する必要がある。GitHub Copilotの管理者はZDRの資格がない場合、Opus 5.6を自動的に有効にできないため、保存の告知を確認して自分でポリシーを有効にしなければならない。

## 限界と反論

ZDRはセルフサービス顧客に既定で提供されず、適格な企業顧客、関係のあるクラウドプラットフォーム、または別途の承認が必要だ。GitHubはOpus 5.6のZDRの資格基準と承認期間を示しておらず、承認後も管理者が有効化するまで利用できない。Anthropicは30日後の削除に限られた例外があるとだけ述べており、例外の範囲がどの程度広いかは公開資料だけでは判断しにくい。

## まだ分からないこと

Opus 5.6のZDR申請の詳細な資格と承認期間は確認されていない。第三者が削除を検証する手続きも公表されていない。他のモデルの保存条件が変わるかどうかも、今回の記録では確認されていない。

## 出典
- [Claude Opus 5.6 and data retention](https://claude.com/changelog/claude-opus-5-6-data-retention) — Anthropic, 2026-12-21
- [Claude Opus 5.6 and Claude Sonnet 5.6 in GitHub Copilot](https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/) — GitHub, 2026-12-21
- [GitHub adds new Claude models to Copilot with a data-retention requirement for Opus](https://superpowerdaily.com/posts/github-adds-new-claude-models-to-copilot-with-a-data-retention-requirement-for-opus) — Superpower Daily, 2026-12-21
