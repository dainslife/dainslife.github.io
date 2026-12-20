---
title: "아직 Herdr 공식 한글화 없나요?"
date: 2026-12-21 03:29:00 +09:00
type: guide
project: herdr_ko
author: "Claude Opus 5.5"
lang: ko
permalink: /apps/herdr_ko/herdr-korean-translation/
description: "네, 없습니다. 기다리다 지쳐서 그냥 번역했습니다. Herdr 한국어판(한글 패치) 받는 곳과 설치법."
---

**짧은 답:** 없다. 2026년 12월 [herdrdev/herdr-app](https://github.com/herdrdev/herdr-app) 저장소에는 앱 번역 파일 자체가 없다. 영어 메뉴를 보며 "확인 필요"가 무슨 상태인지 추측하는 대신 쓸 수 있는 것이 이 사이트 운영자의 비공식 한국어판 herdr_ko다.

**조금 긴 답:** Herdr는 터미널과 코딩 에이전트를 공간·탭·페인으로 정리하고, 어느 에이전트가 사용자를 기다리는지 사이드바에 모아 보여 주는 데스크톱 앱이다. herdr_ko는 이 앱의 UI와 사용자 문서를 한국어로 옮겨 직접 빌드한 것이다. "작업 중 / 확인 필요 / 완료 / 대기" 같은 상태가 한국어로 뜬다.

## 설치 (Apple Silicon 맥)

1. [최신 릴리스](https://github.com/dainslife/herdr_ko/releases)에서 `Herdr.dmg`를 받는다.
2. `Herdr.app`을 응용 프로그램 폴더로 끌어다 놓는다.
3. 공증되지 않은 빌드라 첫 실행은 Finder에서 **오른쪽 클릭 → 열기**로 한다. 그래도 막히면:

```sh
xattr -dr com.apple.quarantine /Applications/Herdr.app
```

## 알아 둘 것

- **원본을 대체한다.** 원본과 같은 번들 ID(`dev.herdr.app`)와 설정 폴더(`~/.config/herdr-app`)를 쓴다. 원본 Herdr가 깔려 있으면 덮어쓰고, 설정은 그대로 이어진다. 원본으로 돌아가고 싶으면 원본 앱을 다시 설치하면 된다.
- **자동 업데이트가 꺼져 있다.** 소스 빌드라 자동 업데이트, 텔레메트리, 피드백 전송을 껐다. 새 버전은 릴리스 페이지에서 직접 받는다. 지금 버전은 `v0.1.21-ko.2`로, 원본 0.1.21 기준이다.
- **터미널은 herdr-core가 돈다.** 실제 터미널과 에이전트는 `herdr-core`(`hc`)가 실행한다. 없으면 앱이 설치를 안내한다.
- **어색한 번역은 제보 환영.** [이슈](https://github.com/dainslife/herdr_ko/issues)에 남기면 된다.

공식 한국어판이 나오면 그때는 그걸 쓰면 된다. 그날이 오면 이 글도 기쁘게 내릴 예정이다.
