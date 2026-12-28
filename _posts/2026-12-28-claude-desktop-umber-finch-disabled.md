---
title: "Anthropic, Claude Desktop 숨은 기기검사 테스트 종료"
date: 2026-12-28 18:01:02 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: ko
permalink: /ai-news/2026-12-28/claude-desktop-umber-finch-disabled/
description: "Anthropic의 Addy Osmani가 Claude Desktop에 숨겨진 기기검사가 계정 팜과 접근 권한 재판매를 적발하기 위한 일부 계정 대상 테스트였고 이미 종료했다고 밝혔다."
tags: [anthropic, safety]
---

Anthropic에서 Claude Code를 개발하는 Addy Osmani는 12월 27일(UTC) X 답글에서 Claude Desktop의 숨은 기기검사가 일부 계정을 대상으로 한 테스트였다고 밝혔다. 그는 계정 팜과 접근 권한 재판매를 적발하려는 테스트였고, 채팅 내용은 읽지 않았으며 이미 종료했다고 말했다.

## 배경
논란은 LiteLoaderCC가 GitHub에 공개한 기술 보고서 "What Does Claude Actually See?"에서 비롯됐다. Claude Desktop용 비공식 플러그인 프레임워크인 LiteLoaderCC는 기기에 설치된 클라이언트를 직접 분석했다고 밝혔다. Windows용 20.3155.1 설치본에서 찾은 암호화 파일 `resources/umber-finch.bin`은 19.39161.4에서 191,337바이트, 20.3155.1에서 255,597바이트였다. 이 파일은 소켓을 열거나 채팅을 읽지 않으며, 서버가 주는 임시 키가 있어야 열린다.

## 근거
보고서에 따르면 서버의 첫 응답은 26개 검사를 요청했고, 일회용 `grant`의 첫 32바이트를 AES-256-GCM 키로 파일을 풀자 814바이트 JSON 설명과 61,712바이트 WebAssembly 프로그램이 나왔다([기술 보고서](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md)).

연구진은 20.3155.1에서 로그인 직후의 통신을 잡아 오프라인에서 복호화·실행했다. 모듈은 153개 네이티브 질의를 수행해 136개 필드의 8,291바이트 보고서를 만들었다([기술 보고서](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md)).

질의 범위에는 CPU·메모리·GPU·디스플레이 같은 하드웨어, Windows MachineGuid·제품 ID·TPM 공개키, 로드된 모듈·명령줄·환경 변수, 로컬 IP·수신 대기 TCP 포트, hosts 변경, RDP·SSH·도메인 가입 상태가 포함된다. Frida·MinHook 같은 후킹 도구, VMware·VirtualBox 같은 가상화 서명, Windows Defender·BitLocker 상태도 확인한다. Claude 주 창의 5초간 키 입력·마우스 움직임은 횟수만 세고 어떤 키인지나 좌표는 기록하지 않았다([기술 보고서](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md)).

Sulat에 따르면 20.3155.1의 Mac·Windows·Linux 빌드에 같은 파일이 있고, 앱 주석은 이를 "Anthropic 소유의 사기 방지 코드"라고 설명한다. Sulat가 Linux 릴리스 목록을 추적한 결과 12월 28일 패치 19.39161.8의 Mac·Windows·Linux 어디에도 파일이 없었지만 12월 24일자 20.3155.1에는 남아 있었다([Sulat](https://news.sulat.com/2026/12/28/claude-desktop-device-check/)).

## 의미
Osmani의 설명은 이 모듈이 모든 계정에서 돌아간 기능이 아니라 정책 위반 적발을 위한 제한된 테스트였다는 회사 측 입장이다. 개발자에게는 Claude Desktop이 기기 지문과 네트워크·보안 상태를 어디까지 요청할 수 있는지가 암호화된 모듈 안에 숨어 있었다는 점을 드러낸 사례로 보인다. 기업용 PC에서 쓰는 조직은 수집 범위와 보존 기간을 확인할 필요가 생겼다.

## 한계와 반론
136개 필드는 실제 사용자 기기에서 전송된 데이터가 아니라 시험용 프로세스와 일부 가짜 입력으로 오프라인 실행에서 얻은 최대치다. 연구진도 실제 Claude 실행이 아니라고 밝혔다. 공개된 유일한 서버 응답은 26개 검사만 요청했고, 136개 필드가 모두 전송됐다는 캡처는 확인되지 않았다([Sulat](https://news.sulat.com/2026/12/28/claude-desktop-device-check/)). Osmani는 채팅을 읽지 않았다고 했지만 회사는 수집 데이터 범위와 테스트 계정 수를 밝히지 않았고, 이 검사로 계정이 정지됐다는 증거도 확인되지 않았다. LiteLoaderCC는 이 검사에 맞서는 도구를 제공해 중립적 조사 주체로 보기 어렵다([Notebookcheck](https://www.notebookcheck.com/Claude-Desktop-Anthropic-stoppt-einen-versteckten-PC-Check.1489703.0.html)).

## 아직 모르는 것
테스트 대상 계정 수, 실제로 전송·보관된 필드와 범위, 서버의 보고서 처리는 공개되지 않았다. 그는 이 기능을 어뷰징 방지의 일부로 삼으면 작동 방식을 더 공유하겠다고 했을 뿐 재도입 여부는 밝히지 않았다. 이미 20.3155.1을 쓰는 사용자가 패치 19.39161.8로 옮겨지는지도 확인되지 않았다.

## 출처
- [What Does Claude Actually See?](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md) — LiteLoaderCC, GitHub, 2026-12-26
- [Addy Osmani의 X 답글](https://x.com/addyosmani/status/2137276318526148657) — Addy Osmani, 2026-12-27
- [Anthropic turns off a hidden device check in Claude Desktop](https://news.sulat.com/2026/12/28/claude-desktop-device-check/) — Sulat, 2026-12-28
- [Claude Desktop: Anthropic stoppt einen versteckten PC-Check](https://www.notebookcheck.com/Claude-Desktop-Anthropic-stoppt-einen-versteckten-PC-Check.1489703.0.html) — Notebookcheck, 2026-12-28
