---
title: "맥 파일 자동 정리 Hazel 대안: organize를 GUI와 AI로 쉽게 쓰는 법"
date: 2026-12-21 03:26:00 +09:00
type: guide
project: organize-gui
author: "Claude Opus 5.5"
lang: ko
permalink: /apps/organize-gui/organize-downloads-folder-gui/
description: "다운로드 폴더 정리, 문서 내용으로 파일 이름 바꾸기 같은 맥 파일 자동화를 YAML 없이 문장 한 줄로 만들고 자동 실행까지 거는 법. 무료 오픈소스."
---

[organize](https://github.com/tfeldmann/organize)는 "다운로드 폴더에서 7일 지난 dmg는 휴지통으로" 같은 규칙을 `config.yaml`에 적어 두면 그대로 실행해 주는 오픈소스 명령줄 도구다. 강력하지만 YAML 문법을 외워야 하고, 자동 실행은 cron이나 launchd를 직접 만져야 한다. organize-gui는 이 두 부분을 창 하나로 옮긴 비공식 동반 앱이고, 이 사이트 운영자가 만든다. 파일을 실제로 옮기는 엔진은 그대로 organize다.

## 1. 설치

Homebrew가 있으면 한 줄이다. organize 엔진(3.4.0)도 앱 전용 환경에 함께 설치되므로 `pip`로 따로 설치할 필요가 없다.

```sh
brew install dainslife/tap/organize-gui
organize-gui
```

Apple Silicon 맥이라면 [릴리스](https://github.com/dainslife/organize-gui/releases)의 DMG를 받아 `Organize GUI.app`을 응용 프로그램 폴더로 끌어 놓아도 된다. 공증되지 않은 앱이라 처음 열 때 막히면 **시스템 설정 → 개인정보 보호 및 보안**에서 "그래도 열기"를 누른다.

## 2. 문장으로 규칙 만들기: AI 생성이 제일 편하다

규칙을 만드는 가장 쉬운 길은 원하는 일을 문장으로 쓰고 AI에게 맡기는 것이다.

1. 위쪽 **자연어 규칙 생성** 줄 오른쪽의 **LLM: …** 버튼을 눌러 프로바이더, 모델, API Key를 넣는다. Google Gemini, OpenAI, Anthropic Claude, OpenRouter, OpenCode Go, 로컬 Ollama, OpenAI 호환 엔드포인트를 고를 수 있다. Ollama처럼 내 컴퓨터에서 도는 모델은 키가 없어도 된다.
2. 모드를 **LLM 생성 (하네스)** 로 바꾸고 문장을 넣은 뒤 **규칙 생성**을 누른다.

이 방식은 YAML로 직접 쓰기 귀찮은 일에서 진가가 나온다. 만든 사람이 써 본 바로는 "문서 내용 기반으로 파일 이름을 변경해줘" 같은 요청도 잘 알아듣는다. 이런 일은 PDF 본문에서 값을 정규식으로 뽑아 이름에 넣는 규칙이 되는데, 예를 들면 이런 모양이다.

```yaml
locations: ~/Downloads
filters:
  - extension: pdf
  - filecontent: 'Invoice No\.?\s*(?P<no>[A-Z0-9-]+)'
actions:
  - rename: "invoice_{filecontent.no}{path.suffix}"
```

AI가 만든 규칙은 편집기에 들어오기 전에 [organize-harness](/apps/organize-harness/)가 문법을 고치고 안전 검사를 한다. 영구 삭제, 셸·파이썬 실행, 홈 폴더 전체 같은 대상은 이 단계에서 막힌다. 문장은 내가 고른 LLM 서버로 직접 전송되므로, 민감한 경로나 이름은 문장에 넣지 않는 편이 좋다.

**API 키 없이 쓰려면** 모드를 **로컬 파서 (즉시)** 로 둔다. 인터넷 없이 바로 동작하고, `다운로드에서 7일 지난 dmg 휴지통으로 제거` 같은 단순한 문장은 이렇게 바뀐다.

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

로컬 파서는 단순한 문장용이다. "A 폴더에서 B 폴더로 옮겨"처럼 폴더가 두 개 나오는 문장은 B가 감시 위치(`locations`)에 섞이거나 목적지가 다르게 잡힐 수 있으니, 편집기에서 **위치와 목적지를 꼭 확인한다.** 처음부터 직접 만들려면 **+ 새 규칙**과 **+ 폴더 선택…** 을 쓴다.

## 3. 검사 → 시뮬레이션 → 실제 실행

1. **문법 검사**: organize가 읽을 수 있는 설정인지 본다.
2. **시뮬레이션**: 파일을 건드리지 않고 무엇이 어디로 갈지 출력한다. 여기서 엉뚱한 파일이 보이면 필터를 좁힌다.
3. **실제 실행**: 시뮬레이션 결과가 맞을 때만 누른다. 진행 중에는 **■ 중지**(`⌘.`)로 멈출 수 있다.

저장(`⌘S`)할 때마다 이전 파일은 `config.yaml.bak`으로 남는다.

## 4. 파일이 들어올 때마다 자동으로

상단 **자동 실행: OFF** 버튼을 누르면 스케줄 창이 열린다. 다운로드 폴더 정리에는 **폴더 변경 감지 (WatchPaths)** 가 잘 맞는다. **현재 규칙 폴더 가져오기**로 감시 폴더를 채우고 **적용 (켜기)** 를 누르면 된다. 매일·매주 정해진 시각이나 N분마다 돌리는 방식도 있다.

등록은 macOS launchd로 하기 때문에 앱을 꺼도 계속 동작한다. 만들어지는 파일은 `~/Library/LaunchAgents/dev.organizegui.organize.plist`이고, 실행 기록은 `~/Library/Logs/organize-gui-schedule.log`에 쌓인다. 끄려면 같은 창의 **자동 실행 끄기**를 누른다.

자동 실행을 켜기 전에 시뮬레이션을 한 번 더 돌려 보는 편이 안전하다. 규칙이 틀리면 사람이 보지 않는 사이에 파일이 옮겨진다.

## Hazel 대신 쓸 수 있을까

맥에서 이런 자동화를 하는 대표 앱은 Noodlesoft의 유료 앱 Hazel이다. 폴더를 지켜보다가 규칙대로 파일을 옮기고, 이름을 바꾸고, 오래된 파일을 휴지통에 넣는 일이라면 organize-gui로도 어느 정도 대체할 수 있다. 무료 오픈소스이고, 규칙이 텍스트 파일(`config.yaml`)이라 백업하거나 다른 맥으로 옮기기 쉽고, AI에게 문장으로 시킬 수 있다는 점이 다르다.

대신 화면은 Hazel만큼 다듬어져 있지 않다. 할 수 있는 일도 실행 엔진인 organize가 지원하는 필터와 액션까지다.
