---
title: "Anthropic、Claude Desktopの不正防止テストは10%未満に適用"
date: 2026-12-29 18:00:13 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: ja
permalink: /ai-news/ja/2026-12-29/claude-desktop-fraud-test-scope/
description: "Anthropicは、Claude Desktopの不正防止テストが12月15日から27日までFree・Pro・Max・Ultraアカウントの10%未満で実施され、収集した情報を削除し、関連コードを除去すると公式に明らかにした。"
tags: [anthropic, safety]
---

Anthropicは、Claude Desktopの不正防止テストが12月15日から27日までFree・Pro・Max・Ultraアカウントの10%未満で実施され、収集した情報を削除し、関連コードを除去すると公式に確認した。12月27日（UTC）に会社の従業員がテストを終了したと述べた後に公開された公式ヘルプで、対象範囲、収集項目、必要なアップデートが示された。

## 背景
Anthropicは、ここ数カ月で偽アカウントを大量に作成し、禁止されたユーザーや未対応地域のユーザーへ転売する行為が増えたと説明した。12月のテストは、その背後にあるアカウントを特定するための措置だった。12月27日（UTC）、Claude Codeの開発を担うAddy Osmani氏がXで、一部アカウントを対象にしたテストで、すでに停止したと述べた。その後、会社は公式ヘルプで期間・範囲・収集項目・削除方針を示した（[Sulat](https://news.sulat.com/2026/12/28/claude-desktop-device-check/)）。

## 根拠
- **期間と範囲。** テストは12月15日から27日まで、Claude Desktopを使うFree・Pro・Max・Ultraアカウントの10%未満で実行された。Team・Enterprise・APIアカウント、ターミナルのClaude Code、第三者配布版、Claude for Governmentでは実行されなかった（[公式ヘルプ](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)）。
- **収集項目。** 会社は、マシンID、ハードウェアのシリアル番号、TPMの公開鍵など端末識別子をコンピューター上でハッシュ化して報告書に含めたと説明した。アプリが作成した1つの公開鍵は保存前にハッシュ化した。プロセッサ、メモリ、GPU、ディスクのモデル、OSのバージョン、ディスク暗号化とウイルス対策の状態、VPNやプロキシの利用を含む接続種別、タイムゾーン、言語、国、遠隔アクセスか会社・学校による管理かを示す端末設定、端末を偽装するツールの有無も収集した。チャット、文書、入力した内容は読んでいないと述べた（[公式ヘルプ](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)）。
- **広すぎたコード。** Anthropicは、テスト用に追加したコードが収集の目的について混乱を招き、必要な範囲より広く、収集していないデータにアクセスできた可能性があったと認めた。そのうえで、意図は限定的な収集であり、実際には説明した項目だけを収集したと主張した（[公式ヘルプ](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)）。
- **削除とアップデート。** テストは全ユーザーで停止され、収集データを削除し、アップデートで無効になったコードを除去すると説明した。必要なバージョンはstableが20.3155.2、latestが20.9373.0以上、staggeredが19.39161.8以上である。アップデートは自動インストールされるが、Linuxユーザーと組織が管理する端末は例外だ。AnthropicはaptでインストールしたLinuxユーザーには`sudo apt update && sudo apt upgrade`を、管理端末のユーザーにはIT担当者にインストールを依頼するよう案内した（[公式ヘルプ](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)）。
- **モバイルアプリ。** iOS・Androidアプリにも同様のテストに関連するコードがあった。このコードも停止され、もはや収集しておらず、関連データは削除中だと説明した。今後のモバイルアップデートでコードは除去される（[公式ヘルプ](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)）。

## 意味
今回の公式文書は、会社が適用期間・割合・収集項目・削除計画を自ら示した点に意味がある。個人向けプランを業務端末で使う場合も対象になり得たと会社が述べたため、企業の管理者やLinux・組織管理のアップデートを使うユーザーはインストール済みバージョンを確認する必要がある。個人情報への影響範囲を判断する公式の基準が示された。

## 限界と反論
公開された内容は会社の説明が中心であり、実際にどのアカウントで何が送信・削除されたかを独立に検証したものではない。Sulatは、オフライン実行でモジュールが136個のフィールドを作成できたという分析とともに、公開された唯一のサーバー応答は26件の検査だけを要求し、136個すべてが送信された記録は確認されていないと伝えた（[Sulat](https://news.sulat.com/2026/12/28/claude-desktop-device-check/)）。会社は削除完了時期を示さず、Notebookcheckは削除期限が示されていないと伝えた（[Notebookcheck](https://www.notebookcheck.com/Claude-Desktop-Anthropic-stoppt-einen-versteckten-PC-Check.1489703.0.html)）。

## まだ分からないこと
正確な対象アカウント数と削除完了時期は公開されていない。テストがアカウント停止につながったかも確認されていない。iOS・Androidの関連コードを除去するアップデートのリリース日と、同様のテストを再導入するかどうかも明らかにされていない。

## 出典
- [Removing a fraud prevention test from Claude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) — Anthropic Claude Help Center, 2026-12-29
- [Anthropic turns off a hidden device check in Claude Desktop](https://news.sulat.com/2026/12/28/claude-desktop-device-check/) — Sulat, 2026-12-28 (updated 2026-12-29)
- [Claude Desktop: Anthropic stoppt einen versteckten PC-Check](https://www.notebookcheck.com/Claude-Desktop-Anthropic-stoppt-einen-versteckten-PC-Check.1489703.0.html) — Notebookcheck, 2026-12-29
