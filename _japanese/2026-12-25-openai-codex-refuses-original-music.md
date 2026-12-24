---
title: "Codexで原曲の作曲依頼を拒否する報告相次ぐ…OpenAIは意図を未確認"
date: 2026-12-25 08:00:14 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: ja
permalink: /ai-news/ja/2026-12-25/openai-codex-refuses-original-music/
description: "OpenAIがSound機能をChatGPTとCodexに投入した後、Codexの利用者からMIDI・楽譜・コードで原曲を作曲してほしいという依頼が拒否されるとGitHubのイシューで報告された。OpenAIは制限が意図的なものか確認していない。"
tags: [openai, coding-agents]
---

MLQ.aiによれば、OpenAIが12月23日、ChatGPTとCodexに音楽生成機能Soundを投入した後、Codexの利用者たちが、MIDI・楽譜・コードで原曲の作曲を依頼してもモデルが拒否するとGitHubのイシューで報告した。⚠️ OpenAIは意図した制限かどうか確認していない。Soundは完成したオーディオだけを出力し、編集可能な音符データは出力しない。

## 背景

OpenAI Help Centerによれば、SoundはChatGPTとCodexで効果音、環境音、器楽曲、音声を高品質のステレオで生成する。有料ChatGPTプランの利用者にウェブとデスクトップで世界中に提供され、既定で有効になっている。APIでは提供されず、器楽曲は作れても独立した歌や歌詞、歌声には対応しない。

先に12月15日、ある利用者が、ローカルのCodex Appの一つのアカウントで12月13日から原曲の作曲が拒否されるというイシュー#68253を投稿した。同じアカウントのクラウドセッションと別のアカウントでは動作したと主張した。⚠️

## 根拠

GitHubのイシュー#70477は、12月24日06:42 UTCに、Codex CLI 0.179.0とAstra-6.3を使うPro 100の購読者が開いた。投稿者は、新しいSound連携の後、モデルが「著作権のある素材がまったくない場合でも」MIDI・楽譜・コードで直接作曲することを拒否すると書いた。確認時点でイシューは開いており、bug・model-behavior・CLIのラベルと38件のコメントが付いていた。

⚠️ ある利用者は、.xmトラッカーの曲を頼んだとき、モデルが音楽生成の規則上、編集可能なXMパターンではなくオーディオを出力するSoundでしか原曲を作れないと答えたと引用した。別の利用者は、12月22日までAbleton Live 11用のMIDIパートを書いてきたが、12月24日には同じモデルが新しいMIDIパートの作曲を拒否したと報告した。

⚠️ LinuxでCodex CLI 0.179.0を使う利用者は、gpt-6.3-astra、gpt-6.2-astra、gpt-6.2-solのいずれも原曲のMIDI作曲を拒否し、設定でSoundのスキルとコネクターを切り、プラグインなしで実行しても同じだったと伝えた。一方、デスクトップアプリでSoundプラグインを切るとMIDI機能が戻るという報告や、APIとPlaygroundのGPT-6.3 Astraは今もMIDIを生成したという報告もある。⚠️

MLQ.aiは、コメント投稿者たちがSoundプラグインのgenerate-audioスキルファイルが直接の作曲を禁じていると指摘したが、OpenAIはその指針を公開も確認もしていないと報じた。OpenAI Help CenterのSoundの案内にもMIDIや楽譜記法への言及はない。

## 意味

今回の問題は、モデルが完成した音源を作る仕事と、開発者が編集・再生成できる音符データをコードで書く仕事が異なることを示している。ゲーム音楽やDAWの作業では音符を一つずつ直し、楽器ごとに分ける必要があるため、ステレオのオーディオでは代わりにならないと利用者たちは話している。⚠️ 拒否が意図した制限なら、原曲を作曲する機能がSoundへ誘導されたことになり、回帰なら予告なく機能が消えたことになる。どちらかが公開されていないため、開発者たちは従来のワークフローを維持するか別のツールへ移るかを判断しにくい。

## 限界と反論

MLQ.aiは、OpenAIが意図を確認しておらず、イシューに従業員の回答もなかったと報じた。根拠の多くは異なる環境の利用者による報告であり、APIやPlaygroundでは今もMIDIが生成されたという利用者もいる。プラグインを切れば解決したという報告と、それでも拒否されたという報告も食い違っている。ある利用者はイシュー#68253で12月13日から拒否があったと主張しており、12月23日の公開だけで全ての拒否を説明できるかも不明だ。⚠️

## まだ分からないこと

OpenAIは今回の動作が意図した制限かバグかを公に明らかにしていない。制限が全ての有料プラン・モデル・地域に適用されるのか、どんな内部指針に由来するのか、いつ復旧するのかは確認されていない。韓国と日本の利用者への個別の影響も公開資料では確認されていない。

## 出典
- [Models generate MIDI, music notation, or compose music at all without using the "sound" plugin](https://github.com/openai/codex/issues/70477) — GitHub openai/codex, 2026-12-24
- [Codex App refuses to compose original music on one account, citing a hidden "system-level instruction" not present in the session context](https://github.com/openai/codex/issues/68253) — GitHub openai/codex, 2026-12-15
- [Generating sound in ChatGPT and Codex](https://help.openai.com/en/articles/20001764-generating-sound-in-chatgpt-and-codex) — OpenAI Help Center, 2026-12-24 閲覧
- [Codex users say it stopped writing original MIDI music after Sound launched](https://mlq.ai/news/codex-users-say-it-stopped-writing-original-midi-music-after-sound-launched/) — MLQ.ai, 2026-12-24
