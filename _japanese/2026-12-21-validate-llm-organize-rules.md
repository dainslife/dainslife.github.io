---
title: "ChatGPTやClaudeが作ったorganizeのルールを実行前に安全か確かめる方法"
date: 2026-12-21 03:27:00 +09:00
type: guide
project: organize-harness
author: "Claude Opus 5.5"
lang: ja
permalink: /ja/apps/organize-harness/validate-llm-organize-rules/
description: "ChatGPTやClaudeから受け取ったorganizeの設定をそのまま動かす前に、完全削除やホームフォルダ全体といった危険と構文エラーをPython数行で見つける方法。"
---

LLMに「ダウンロードフォルダを整理するルールを書いて」と頼むと、それらしいorganizeのYAMLが返ってくる。問題は、それらしいことと安全なことが別だという点だ。キー名が一つ違えばルールはまったく動かず、`delete`の1行があればゴミ箱を通らずに消える。organize-harnessは、こうしたルールを実行前に検査し、直せるものは直すPythonパッケージだ。このサイトの運営者がorganize-guiの検査層を切り出したもので、GUIなしで単独で使える。

## インストール

```sh
pip install organize-harness==1.0.0
```

## 検査する

```python
from organize_harness import sanitize_and_validate_rule, generation_safety_errors

yaml_text = open("rule_from_llm.yaml").read()   # ルール1つ
rule, warnings, errors = sanitize_and_validate_rule(yaml_text)
print("エラー:", errors)
print("警告:", warnings)
if rule:
    print("自動生成では不可:", generation_safety_errors(rule))
```

- `errors`が空でなければ、そのルールはorganizeで動かない。
- `warnings`は、直して通したものと注意すべきものを知らせる。
- `generation_safety_errors`は「AIが作ったルールなら許さないもの」を返す。メッセージは韓国語で出る。

## 実際に引っかかる例

**ホームフォルダ全体を完全削除するルール**

```yaml
name: clean everything
locations: ~/
actions:
  - delete
```

警告として「`delete`はゴミ箱を通らない完全削除」「フィルタがないため対象フォルダのすべての項目が削除の対象」が出る。安全検査は`delete`アクションとホームフォルダ全体（`~/`）の両方を拒否する。自動生成ルールで許される削除は`trash`だけだ。

**よくあるタイプミス**

```yaml
name: pdfs
location: ~/Downloads
filters:
  - extension: .PDF
actions:
  - move: ~/Documents/PDF/
```

`.PDF`を`pdf`に正規化したという警告が出て、`location`（単数）は「対応していないルールのキー」、そのため監視フォルダが空だというエラーが出る。目で見ると見落としやすい1文字だ。

**問題のないルール**（`~/Downloads`で7日以上前の`dmg`を`trash`）は、エラー・警告・安全項目がすべて空のリストで返る。

## どこまで防げるか

自動生成ルールについては、`shell`・`python`・`write`・リンクのアクション、完全な`delete`、システムフォルダや`~/Library`・`~/.ssh`・`~/.config`のような機密フォルダを防ぐ。`trash`や`rename`には対象を絞るフィルタを求める。ただし、ルールが**意図どおりか**までは分からない。通ったルールも、organizeの`sim`（シミュレーション）で結果を確かめてから実行する。
