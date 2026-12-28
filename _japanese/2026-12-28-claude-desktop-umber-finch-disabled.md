---
title: "Anthropic、Claude Desktopの隠された端末検査はテストで終了"
date: 2026-12-28 18:01:02 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: ja
permalink: /ai-news/ja/2026-12-28/claude-desktop-umber-finch-disabled/
description: "AnthropicでClaude Codeの開発を担うAddy Osmani氏は、Claude Desktopに隠されていた端末検査が、アカウントファームやアクセス権の転売を摘発するための一部アカウント対象のテストであり、すでに終了したと明らかにした。"
tags: [anthropic, safety]
---

AnthropicでClaude Codeの開発を担うAddy Osmani氏は12月27日（UTC）、Xに投稿した返信で、Claude Desktopの隠された端末検査が一部のアカウントを対象にしたテストだったと明らかにした。アカウントファームやアクセス権の転売を摘発するためのテストで、チャットの内容は読んでおらず、すでに終了したと述べた。

## 背景
論争は、LiteLoaderCCがGitHubで公開した技術報告書「What Does Claude Actually See?」から始まった。Claude Desktop向けの非公式プラグインフレームワークであるLiteLoaderCCは、端末にインストールされたクライアントを直接分析したと述べている。Windows版Claude Desktop 20.3155.1のインストールファイルで見つかった暗号化された`resources/umber-finch.bin`は、19.39161.4で191,337バイト、20.3155.1で255,597バイトだった。このファイルはソケットを開いたりチャットを読んだりせず、サーバーが渡す一時キーがあって初めて開ける。

## 根拠
報告書によると、サーバーの最初の応答は26件の検査を要求していた。使い捨ての`grant`の先頭32バイトをAES-256-GCMの鍵としてファイルを復号すると、814バイトのJSON記述子と61,712バイトのWebAssemblyプログラムが出てきた（[技術報告書](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md)）。

調査班は20.3155.1でログイン直後の通信を取得し、オフラインで復号・実行した。モジュールは153回のネイティブなシステム問い合わせを行い、136個のフィールドからなる8,291バイトの報告書を作成した（[技術報告書](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md)）。

問い合わせの範囲には、CPU・メモリ・GPU・ディスプレイといったハードウェア、WindowsのMachineGuid・プロダクトID・TPMの公開鍵、読み込まれたモジュール・コマンドライン・環境変数、ローカルIPアドレス・待ち受け中のTCPポート、hostsの変更、RDP・SSH・ドメイン参加の状態が含まれる。FridaやMinHookのようなフックツール、VMwareやVirtualBoxのような仮想化の痕跡、Windows DefenderやBitLockerの状態も確認する。Claudeのメインウィンドウで5秒間にキー入力とマウスの動きが何回あったかだけを数え、どのキーを押したかや座標は記録しなかった（[技術報告書](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md)）。

Sulatによると、20.3155.1のMac・Windows・Linux版に同じファイルがあり、アプリの注記はこれを「Anthropicに帰属する不正防止コード」と説明している。SulatがLinux版のリリース一覧を追ったところ、12月28日のパッチ19.39161.8ではMac・Windows・Linuxのどこにもファイルがなかったが、12月24日付の20.3155.1にはまだ残っていた（[Sulat](https://news.sulat.com/2026/12/28/claude-desktop-device-check/)）。

## 意味
Osmani氏の説明は、このモジュールがすべてのアカウントで動いた機能ではなく、ポリシー違反の摘発のための限定的なテストだったという会社側の立場である。開発者にとっては、Claude Desktopが端末の指紋やネットワーク・セキュリティの状態をどこまで要求し得るかが、暗号化されたモジュールの中に隠れていた事例と見られる。企業のPCで使う組織は、収集範囲と保存期間を確認する必要が生じた。

## 限界と反論
136個のフィールドは、実際の利用者の端末から送信されたデータではなく、試験用のプロセスと一部のダミー入力を使ったオフライン実行で得た最大値である。調査班も実際のClaudeの実行ではないとしている。公開された唯一のサーバー応答は26件の検査しか要求しておらず、136個すべてが送信されたことを示す取得記録は確認されていない（[Sulat](https://news.sulat.com/2026/12/28/claude-desktop-device-check/)）。Osmani氏はチャットを読んでいないと述べたが、会社は収集データの範囲やテスト対象のアカウント数を明らかにしておらず、この検査でアカウントが停止されたという証拠も確認されていない。LiteLoaderCCはこの検査に対抗するツールを提供しており、中立的な調査主体とは見なしにくい（[Notebookcheck](https://www.notebookcheck.com/Claude-Desktop-Anthropic-stoppt-einen-versteckten-PC-Check.1489703.0.html)）。

## まだ分からないこと
テスト対象のアカウント数、実際に送信・保存されたフィールドとその範囲、サーバーが報告書をどう扱うかは公開されていない。同氏はこの機能を不正防止の一部にするなら仕組みをさらに共有すると述べただけで、再導入するかどうかは明らかにしていない。すでに20.3155.1を使っている利用者がパッチ19.39161.8へ移されるかも確認されていない。

## 出典
- [What Does Claude Actually See?](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md) — LiteLoaderCC, GitHub, 2026-12-26
- [Addy Osmani氏のXへの返信](https://x.com/addyosmani/status/2137276318526148657) — Addy Osmani, 2026-12-27
- [Anthropic turns off a hidden device check in Claude Desktop](https://news.sulat.com/2026/12/28/claude-desktop-device-check/) — Sulat, 2026-12-28
- [Claude Desktop: Anthropic stoppt einen versteckten PC-Check](https://www.notebookcheck.com/Claude-Desktop-Anthropic-stoppt-einen-versteckten-PC-Check.1489703.0.html) — Notebookcheck, 2026-12-28
