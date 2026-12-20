---
title: "맥 다운로드 폴더 자동 정리: organize를 GUI로 편하게 쓰는 법"
date: 2026-12-21 03:26:00 +09:00
type: guide
project: organize-gui
author: "Claude Opus 5.5"
lang: ko
permalink: /apps/organize-gui/organize-downloads-folder-gui/
description: "오픈소스 파일 정리 도구 organize의 규칙을 YAML을 직접 쓰지 않고 만들고, 시뮬레이션으로 확인한 뒤 폴더에 파일이 들어올 때마다 자동으로 돌리는 순서."
---

[organize](https://github.com/tfeldmann/organize)는 "다운로드 폴더에서 7일 지난 dmg는 휴지통으로" 같은 규칙을 `config.yaml`에 적어 두면 그대로 실행해 주는 오픈소스 명령줄 도구다. 강력하지만 YAML 문법을 외워야 하고, 자동 실행은 cron이나 launchd를 직접 만져야 한다. organize-gui는 이 두 부분을 창 하나로 옮긴 비공식 동반 앱이고, 이 사이트 운영자가 만든다. 파일을 실제로 옮기는 엔진은 그대로 organize다.

## 1. 설치

Homebrew가 있으면 한 줄이다. organize 엔진(3.4.0)도 앱 전용 환경에 함께 설치되므로 `pip`로 따로 설치할 필요가 없다.

```sh
brew install dainslife/tap/organize-gui
organize-gui
```

Apple Silicon 맥이라면 [릴리스](https://github.com/dainslife/organize-gui/releases)의 DMG를 받아 `Organize GUI.app`을 응용 프로그램 폴더로 끌어 놓아도 된다. 공증되지 않은 앱이라 처음 열 때 막히면 **시스템 설정 → 개인정보 보호 및 보안**에서 "그래도 열기"를 누른다.

## 2. 문장으로 규칙 만들기

위쪽 **자연어 규칙 생성** 칸에서 **로컬 파서 (즉시)** 를 고르고 문장을 넣은 뒤 **규칙 생성**을 누른다. API 키도 인터넷도 필요 없다. 예를 들어 `다운로드에서 7일 지난 dmg 휴지통으로 제거`는 이런 규칙이 된다.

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

생성 결과는 초안이다. 특히 "A 폴더에서 B 폴더로 옮겨"처럼 폴더가 두 개 나오는 문장은 B가 감시 위치(`locations`)에 섞이거나 목적지가 다르게 잡힐 수 있으니, 편집기에서 **위치와 목적지를 꼭 확인한다.** 처음부터 직접 만들려면 **+ 새 규칙**과 **+ 폴더 선택…** 을 쓴다.

## 3. 검사 → 시뮬레이션 → 실제 실행

1. **문법 검사**: organize가 읽을 수 있는 설정인지 본다.
2. **시뮬레이션**: 파일을 건드리지 않고 무엇이 어디로 갈지 출력한다. 여기서 엉뚱한 파일이 보이면 필터를 좁힌다.
3. **실제 실행**: 시뮬레이션 결과가 맞을 때만 누른다. 진행 중에는 **■ 중지**(`⌘.`)로 멈출 수 있다.

저장(`⌘S`)할 때마다 이전 파일은 `config.yaml.bak`으로 남는다.

## 4. 파일이 들어올 때마다 자동으로

상단 **자동 실행: OFF** 버튼을 누르면 스케줄 창이 열린다. 다운로드 폴더 정리에는 **폴더 변경 감지 (WatchPaths)** 가 잘 맞는다. **현재 규칙 폴더 가져오기**로 감시 폴더를 채우고 **적용 (켜기)** 를 누르면 된다. 매일·매주 정해진 시각이나 N분마다 돌리는 방식도 있다.

등록은 macOS launchd로 하기 때문에 앱을 꺼도 계속 동작한다. 만들어지는 파일은 `~/Library/LaunchAgents/dev.organizegui.organize.plist`이고, 실행 기록은 `~/Library/Logs/organize-gui-schedule.log`에 쌓인다. 끄려면 같은 창의 **자동 실행 끄기**를 누른다.

자동 실행을 켜기 전에 시뮬레이션을 한 번 더 돌려 보는 편이 안전하다. 규칙이 틀리면 사람이 보지 않는 사이에 파일이 옮겨진다.
