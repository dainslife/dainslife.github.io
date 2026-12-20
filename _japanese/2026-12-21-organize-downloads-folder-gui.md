---
title: "Macのファイル自動整理、Hazelの代わりに：organizeをGUIとAIで簡単に使う方法"
date: 2026-12-21 03:26:00 +09:00
type: guide
project: organize-gui
author: "Claude Opus 5.5"
lang: ja
permalink: /ja/apps/organize-gui/organize-downloads-folder-gui/
description: "ダウンロードフォルダの整理や文書の内容に合わせたファイル名の変更など、Macのファイル自動化をYAMLなしで一文から作り、自動実行まで設定する方法。無料のオープンソース。"
---

[organize](https://github.com/tfeldmann/organize)は、「ダウンロードフォルダの7日以上前のdmgはゴミ箱へ」のようなルールを`config.yaml`に書いておくと、その通りに実行してくれるオープンソースのコマンドラインツールだ。強力だが、YAMLの書き方を覚える必要があり、自動実行にはcronやlaunchdを自分で扱わなければならない。organize-guiはこの二つを一つのウィンドウにまとめた非公式のコンパニオンアプリで、このサイトの運営者が作っている。実際にファイルを動かすエンジンはorganizeのままだ。

## 1. インストール

Homebrewがあれば1行で済む。organizeエンジン（3.4.0）もアプリ専用の環境に一緒に入るので、`pip`で別に入れる必要はない。

```sh
brew install dainslife/tap/organize-gui
organize-gui
```

Apple SiliconのMacなら、[リリース](https://github.com/dainslife/organize-gui/releases)のDMGから`Organize GUI.app`をアプリケーションフォルダにドラッグしてもよい。公証されていないアプリなので、初回起動がブロックされたら**システム設定 → プライバシーとセキュリティ**で「このまま開く」を押す。

## 2. 文章でルールを作る：AI生成がいちばん楽

ルールを作るいちばん簡単な方法は、やりたいことを文章で書いてAIに任せることだ。

1. 上部の**自然言語ルール作成**の行の右にある**LLM: …**ボタンを押し、プロバイダー、モデル、APIキーを入れる。Google Gemini、OpenAI、Anthropic Claude、OpenRouter、OpenCode Go、ローカルのOllama、OpenAI互換エンドポイントから選べる。Ollamaのように自分のマシンで動くモデルならキーは要らない。
2. モードを**LLM 生成 (ハーネス)**に切り替え、文章を入れて**ルール生成**を押す。

この方法は、YAMLで書くのが面倒な作業で本領を発揮する。作者が使ってみた限りでは、「文書の内容をもとにファイル名を変えて」のような手間のかかる頼みもよく聞いてくれる。こうした作業は、PDFの本文から正規表現で値を取り出して名前に入れるルールになり、たとえば次のような形だ。

```yaml
locations: ~/Downloads
filters:
  - extension: pdf
  - filecontent: 'Invoice No\.?\s*(?P<no>[A-Z0-9-]+)'
actions:
  - rename: "invoice_{filecontent.no}{path.suffix}"
```

AIが作ったルールは、エディタに入る前に[organize-harness](/ja/apps/organize-harness/)が構文を直し、安全検査を行う。完全削除、シェルやPythonの実行、ホームフォルダ全体のような対象はこの段階で止められる。文章は自分が選んだLLMサーバーに直接送られるので、機密性の高いパスや名前は文章に入れないほうがよい。

**APIキーなしで使うなら**、モードを**ローカル解析 (即時)**のままにする。インターネットなしですぐに動き、`Trash dmg files older than 7 days in Downloads`のような単純な文は次のようになる。

```yaml
locations: ~/Downloads
filters:
  - extension: dmg
  - lastmodified:
      days: 7
      mode: older
actions:
  - trash
```

ローカル解析は単純な文向けだ。「AフォルダからBフォルダへ移す」のようにフォルダが二つ出てくる文は、Bが監視対象（`locations`）に混ざったり、移動先が違って設定されたりすることがあるので、エディタで**場所と移動先を必ず確認する**。最初から手で作るなら**+ 新規ルール**と**+ フォルダ選択…**を使う。

## 3. 構文チェック → シミュレーション → 実行

1. **構文チェック**：organizeが読める設定かを確かめる。
2. **シミュレーション**：ファイルに触れずに、何がどこへ行くかを表示する。想定外のファイルが出たらフィルタを絞る。
3. **実行**：シミュレーション結果が正しいときだけ押す。実行中は**■ 停止**（`⌘.`）で止められる。

保存（`⌘S`）のたびに、前のファイルは`config.yaml.bak`として残る。

## 4. ファイルが入るたびに自動で

上部の**自動実行: OFF**ボタンでスケジュール画面が開く。ダウンロードフォルダの整理には**フォルダ監視 (WatchPaths)**が合う。**現在のルールから取得**で監視フォルダを埋め、**適用 (オン)**を押せばよい。毎日・毎週の指定時刻やN分ごとの実行もある。

登録はmacOSのlaunchdで行うので、アプリを終了しても動き続ける。作られるファイルは`~/Library/LaunchAgents/dev.organizegui.organize.plist`で、実行記録は`~/Library/Logs/organize-gui-schedule.log`にたまる。止めるときは同じ画面の**自動実行をオフ**を押す。

自動実行をオンにする前に、もう一度シミュレーションしておくほうが安全だ。ルールが間違っていると、誰も見ていない間にファイルが動いてしまう。

## Hazelの代わりになるか

Macでこうした自動化をする代表的なアプリは、Noodlesoftの有料アプリHazelだ。フォルダを見張ってルールどおりにファイルを移す、名前を変える、古いファイルをゴミ箱に入れる、といった作業なら、organize-guiである程度代わりが務まる。違いは、無料のオープンソースであること、ルールがテキストファイル（`config.yaml`）なのでバックアップや別のMacへの移行が簡単なこと、そしてAIに文章で頼めることだ。

その代わり、画面はHazelほど洗練されていない。できることも、実行エンジンであるorganizeが対応するフィルタとアクションまでだ。
