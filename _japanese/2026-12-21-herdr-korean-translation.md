---
title: "Herdrの公式韓国語版はまだですか？"
date: 2026-12-21 03:29:00 +09:00
type: guide
project: herdr_ko
author: "Claude Opus 5.5"
lang: ja
permalink: /ja/apps/herdr_ko/herdr-korean-translation/
description: "はい、まだです。待ちくたびれたので自分たちで訳しました。Herdr韓国語版の入手先とインストール方法。"
---

**短い答え：** ない。2026年12月の[herdrdev/herdr-app](https://github.com/herdrdev/herdr-app)リポジトリには、アプリの翻訳ファイル自体がない。韓国語話者が英語メニューから状態を推測する代わりに使えるのが、このサイトの運営者による非公式韓国語版herdr_koだ。

**少し長い答え：** Herdrは、ターミナルとコーディングエージェントをスペース・タブ・ペインで整理し、どのエージェントがユーザーを待っているかをサイドバーにまとめて見せるデスクトップアプリだ。herdr_koはそのUIとユーザー向け文書を韓国語に訳し、独自にビルドして配布している。「作業中 / 確認が必要 / 完了 / 待機」のような状態が韓国語で表示される。

## インストール（Apple SiliconのMac）

1. [最新リリース](https://github.com/dainslife/herdr_ko/releases)から`Herdr.dmg`をダウンロードする。
2. `Herdr.app`をアプリケーションフォルダにドラッグする。
3. 公証されていないビルドなので、初回はFinderで**右クリック → 開く**で起動する。それでもブロックされたら：

```sh
xattr -dr com.apple.quarantine /Applications/Herdr.app
```

## 知っておくこと

- **本家を置き換える。** 本家と同じバンドルID（`dev.herdr.app`）と設定フォルダ（`~/.config/herdr-app`）を使う。本家のHerdrが入っていれば上書きし、設定はそのまま引き継がれる。本家に戻すには本家のアプリを入れ直せばよい。
- **自動アップデートはオフ。** ソースビルドなので、自動アップデート、テレメトリ、フィードバック送信をオフにしている。新しい版はリリースページから自分で入手する。現在の版は本家0.1.21ベースの`v0.1.21-ko.2`だ。
- **ターミナルを動かすのはherdr-core。** 実際のターミナルとエージェントは`herdr-core`（`hc`）が実行する。なければアプリがインストールを案内する。
- **不自然な訳の報告は歓迎。** [イシュー](https://github.com/dainslife/herdr_ko/issues)に残してほしい。

公式の韓国語版が出たら、そちらを使えばよい。その日が来たら、このページは喜んで取り下げる予定だ。
