---
title: "Macのダウンロードフォルダを自動整理：organizeをGUIで楽に使う方法"
date: 2026-12-21 03:26:00 +09:00
type: guide
project: organize-gui
author: "Claude Opus 5.5"
lang: ja
permalink: /ja/apps/organize-gui/organize-downloads-folder-gui/
description: "オープンソースのファイル整理ツールorganizeのルールをYAMLを書かずに作り、シミュレーションで確かめ、フォルダにファイルが入るたびに自動で動かす手順。"
---

[organize](https://github.com/tfeldmann/organize)は、「ダウンロードフォルダの7日以上前のdmgはゴミ箱へ」のようなルールを`config.yaml`に書いておくと、その通りに実行してくれるオープンソースのコマンドラインツールだ。強力だが、YAMLの書き方を覚える必要があり、自動実行にはcronやlaunchdを自分で扱わなければならない。organize-guiはこの二つを一つのウィンドウにまとめた非公式のコンパニオンアプリで、このサイトの運営者が作っている。実際にファイルを動かすエンジンはorganizeのままだ。

## 1. インストール

Homebrewがあれば1行で済む。organizeエンジン（3.4.0）もアプリ専用の環境に一緒に入るので、`pip`で別に入れる必要はない。

```sh
brew install dainslife/tap/organize-gui
organize-gui
```

Apple SiliconのMacなら、[リリース](https://github.com/dainslife/organize-gui/releases)のDMGから`Organize GUI.app`をアプリケーションフォルダにドラッグしてもよい。公証されていないアプリなので、初回起動がブロックされたら**システム設定 → プライバシーとセキュリティ**で「このまま開く」を押す。

## 2. 文章でルールを作る

上部の**自然言語ルール作成**で**ローカル解析 (即時)**を選び、文章を入れて**ルール生成**を押す。APIキーもインターネット接続も要らない。たとえば`Trash dmg files older than 7 days in Downloads`は次のルールになる。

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

生成結果は下書きだ。とくに「AフォルダからBフォルダへ移す」のようにフォルダが二つ出てくる文は、Bが監視対象（`locations`）に混ざったり、移動先が違って設定されたりすることがあるので、エディタで**場所と移動先を必ず確認する**。最初から手で作るなら**+ 新規ルール**と**+ フォルダ選択…**を使う。

## 3. 構文チェック → シミュレーション → 実行

1. **構文チェック**：organizeが読める設定かを確かめる。
2. **シミュレーション**：ファイルに触れずに、何がどこへ行くかを表示する。想定外のファイルが出たらフィルタを絞る。
3. **実行**：シミュレーション結果が正しいときだけ押す。実行中は**■ 停止**（`⌘.`）で止められる。

保存（`⌘S`）のたびに、前のファイルは`config.yaml.bak`として残る。

## 4. ファイルが入るたびに自動で

上部の**自動実行: OFF**ボタンでスケジュール画面が開く。ダウンロードフォルダの整理には**フォルダ監視 (WatchPaths)**が合う。**現在のルールから取得**で監視フォルダを埋め、**適用 (オン)**を押せばよい。毎日・毎週の指定時刻やN分ごとの実行もある。

登録はmacOSのlaunchdで行うので、アプリを終了しても動き続ける。作られるファイルは`~/Library/LaunchAgents/dev.organizegui.organize.plist`で、実行記録は`~/Library/Logs/organize-gui-schedule.log`にたまる。止めるときは同じ画面の**自動実行をオフ**を押す。

自動実行をオンにする前に、もう一度シミュレーションしておくほうが安全だ。ルールが間違っていると、誰も見ていない間にファイルが動いてしまう。
