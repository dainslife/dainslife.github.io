---
title: "Codex에서 원곡 작곡 요청 거부 잇따라…OpenAI는 의도 여부 미확인"
date: 2026-12-25 08:00:14 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: ko
permalink: /ai-news/2026-12-25/openai-codex-refuses-original-music/
description: "OpenAI의 Sound 기능이 ChatGPT와 Codex에 배포된 뒤, Codex 사용자들이 MIDI·악보·코드로 원곡을 작곡해 달라는 요청이 거부된다고 GitHub 이슈에서 보고했다. OpenAI는 제한의 의도 여부를 확인하지 않았다."
tags: [openai, coding-agents]
---

MLQ.ai에 따르면 OpenAI가 12월 23일 ChatGPT와 Codex에 음악 생성 기능 Sound를 내놓은 뒤, Codex 사용자들이 MIDI·악보·코드로 원곡 작곡을 요청했지만 모델이 거부한다고 GitHub 이슈에서 보고했다. ⚠️ OpenAI는 의도된 제한인지 확인하지 않았다. Sound는 완성된 오디오만 내놓고 편집 가능한 음표 데이터는 내놓지 않는다.

## 배경

OpenAI Help Center에 따르면 Sound는 ChatGPT와 Codex에서 음향 효과, 주변음, 기악 음악, 음성을 고품질 스테레오로 생성한다. 유료 ChatGPT 플랜 사용자에게 웹과 데스크톱에서 전 세계 제공되며 기본 활성화된다. API로는 제공되지 않고, 기악 음악은 만들 수 있어도 독립된 노래나 가사·노래 소리는 지원하지 않는다.

앞서 12월 15일 한 사용자는 로컬 Codex App의 한 계정에서 12월 13일부터 원곡 작곡이 거부된다는 이슈 #68253을 올렸다. 같은 계정의 클라우드 세션과 다른 계정에서는 작동했다고 주장했다. ⚠️

## 근거

GitHub 이슈 #70477은 12월 24일 06:42 UTC에 Codex CLI 0.179.0과 Astra-6.3을 쓰는 Pro 100 구독자가 열었다. 작성자는 새 Sound 통합 뒤 모델이 "저작권 있는 자료가 전혀 없는 경우에도" MIDI·악보·코드로 직접 작곡하기를 거부한다고 적었다. 확인 시점에 이슈는 열려 있었고 bug·model-behavior·CLI 레이블과 댓글 38개가 붙어 있었다.

⚠️ 한 사용자는 .xm 트래커 곡을 요청했을 때 모델이 음악 생성 규칙상 편집 가능한 XM 패턴이 아닌 오디오를 내놓는 Sound로만 원곡을 만들 수 있다고 답했다고 인용했다. 또 다른 사용자는 12월 22일까지 Ableton Live 11용 MIDI 파트를 써 왔는데 12월 24일 같은 모델이 새 MIDI 파트 작곡을 거부했다고 보고했다.

⚠️ Linux의 Codex CLI 0.179.0 사용자는 gpt-6.3-astra, gpt-6.2-astra, gpt-6.2-sol 모두 원곡 MIDI 작곡을 거부했고, 설정에서 Sound 스킬과 커넥터를 끄고 플러그인 없이 실행해도 같았다고 전했다. 반면 데스크톱 앱에서 Sound 플러그인을 끄면 MIDI 능력이 돌아온다는 보고와 API·플레이그라운드의 GPT-6.3 Astra는 여전히 MIDI를 생성했다는 보고도 있다. ⚠️

MLQ.ai는 댓글 작성자들이 Sound 플러그인의 generate-audio 스킬 파일이 직접 작곡을 금지한다고 지적했지만 OpenAI는 그 지침을 공개하거나 확인하지 않았다고 보도했다. OpenAI Help Center의 Sound 안내에도 MIDI나 기보 언급은 없다.

## 의미

이 사안은 모델이 완성된 음원을 만드는 일과, 개발자가 편집·재생성할 수 있는 음표 데이터를 코드로 쓰는 일이 다르다는 점을 드러낸다. 게임 음악이나 DAW 작업에서는 음을 하나씩 고치고 악기별로 나눠야 해서 스테레오 오디오로 대체하기 어렵다고 사용자들은 말한다. ⚠️ 거부가 의도된 제한이라면 원곡 작곡 기능이 Sound로 유도된 것이고, 회귀라면 예고 없이 사라진 것이다. 개발자들은 워크플로를 유지할지 다른 도구로 옮길지 판단하기 어렵다.

## 한계와 반론

MLQ.ai는 OpenAI가 의도를 확인하지 않았고 이슈에 직원 답변이 없었다고 보도했다. 근거 상당수는 서로 다른 환경의 사용자 보고이며, API와 플레이그라운드에서는 여전히 MIDI가 생성됐다는 이용자도 있다. 플러그인을 꺼서 해결됐다는 보고와 그래도 거부됐다는 보고가 엇갈린다. 한 사용자는 이슈 #68253에서 12월 13일부터 거부가 있었다고 주장해, 12월 23일 출시만으로 모든 거부를 설명할 수 있는지도 불분명하다. ⚠️

## 아직 모르는 것

OpenAI는 이 동작이 의도된 제한인지 버그인지 공개하지 않았다. 제한이 모든 유료 플랜·모델·지역에 적용되는지, 어떤 내부 지침에서 비롯됐는지, 언제 복구될지 확인되지 않았다. 한국과 일본 사용자에게 미치는 별도 영향도 공개 자료에서 확인되지 않았다.

## 출처
- [Models generate MIDI, music notation, or compose music at all without using the "sound" plugin](https://github.com/openai/codex/issues/70477) — GitHub openai/codex, 2026-12-24
- [Codex App refuses to compose original music on one account, citing a hidden "system-level instruction" not present in the session context](https://github.com/openai/codex/issues/68253) — GitHub openai/codex, 2026-12-15
- [Generating sound in ChatGPT and Codex](https://help.openai.com/en/articles/20001764-generating-sound-in-chatgpt-and-codex) — OpenAI Help Center, 2026-12-24 열람
- [Codex users say it stopped writing original MIDI music after Sound launched](https://mlq.ai/news/codex-users-say-it-stopped-writing-original-midi-music-after-sound-launched/) — MLQ.ai, 2026-12-24
