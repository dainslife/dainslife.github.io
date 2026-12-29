---
title: "Anthropic, Claude Desktop 사기방지 테스트 10% 미만에 적용"
date: 2026-12-29 18:00:13 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: ko
permalink: /ai-news/2026-12-29/claude-desktop-fraud-test-scope/
description: "Anthropic이 Claude Desktop의 사기 방지 테스트가 12월 15~27일 Free·Pro·Max·Ultra 계정 중 10% 미만에서 실행됐고 수집 정보를 삭제하며 관련 코드를 제거한다고 공식 밝혔다."
tags: [anthropic, safety]
---

Anthropic이 Claude Desktop의 사기 방지 테스트가 12월 15일부터 27일까지 Free·Pro·Max·Ultra 계정 중 10% 미만에서 실행됐고, 수집 정보를 삭제하고 관련 코드를 제거한다고 공식 확인했다. 12월 27일(UTC) 회사 직원이 테스트를 종료했다고 밝힌 뒤 공개된 공식 도움말에서 적용 범위와 수집 항목, 필요한 업데이트가 제시됐다.

## 배경
Anthropic은 최근 몇 달간 가짜 계정을 대량 생성해 금지된 사용자나 미지원 지역 사용자에게 재판매하는 행위가 늘었다고 설명했다. 12월 테스트는 그 배후를 찾기 위한 조치였다. 12월 27일(UTC) Claude Code 개발자 Addy Osmani가 X에서 일부 계정 대상 테스트였고 이미 껐다고 밝힌 뒤, 회사는 공식 도움말에서 기간·범위·수집 항목·삭제 계획을 내놨다([Sulat](https://news.sulat.com/2026/12/28/claude-desktop-device-check/)).

## 근거
- 기간과 범위. 테스트는 12월 15~27일 Claude Desktop을 쓰는 Free·Pro·Max·Ultra 계정 중 10% 미만에서 실행됐다. Team·Enterprise·API 계정, 터미널의 Claude Code, 제3자 설치본, Claude for Government에는 실행되지 않았다([공식 문서](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)).
- 수집 항목. 회사는 머신 ID·하드웨어 일련번호·TPM 공개키 등 기기 식별자를 컴퓨터에서 해시해 보고서에 담았다고 밝혔다. 앱이 만든 공개키 하나는 저장 전에 해시했다. 프로세서·메모리·GPU·디스크 모델, OS 버전·디스크 암호화·백신 상태, VPN·프록시 포함 연결 유형, 시간대·언어·국가, 원격 접근·회사나 학교 관리 여부, 기기 위장 도구 탐지 여부도 수집했다. 채팅·문서·입력 내용은 읽지 않았다고 밝혔다([공식 문서](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)).
- 과도했던 코드. Anthropic은 테스트용 코드가 수집 목적에 혼란을 주고 필요한 범위보다 넓어 수집하지 않은 데이터에 접근할 수 있었을 가능성이 있다고 인정했다. 의도는 제한된 수집이었고 실제로는 설명한 항목만 모았다고 주장했다([공식 문서](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)).
- 제거와 업데이트. 테스트는 모든 사용자에게 꺼졌고 수집 데이터를 삭제하며 업데이트로 비활성 코드를 제거한다고 밝혔다. stable은 20.3155.2, latest는 20.9373.0 이상, staggered는 19.39161.8 이상이 필요하다. 자동 업데이트되지만 Linux 사용자와 조직 관리 기기는 예외다. Anthropic은 apt 설치 Linux 사용자에게 `sudo apt update && sudo apt upgrade`를, 관리 기기 사용자에게는 IT 담당자에게 설치를 요청하라고 안내했다([공식 문서](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)).
- 모바일 앱. iOS·Android 앱에도 유사 테스트 관련 코드가 있었다. 이 코드도 꺼졌고 더 이상 수집하지 않으며 관련 데이터는 삭제 중이라고 밝혔다. 향후 모바일 업데이트에서 코드가 제거된다([공식 문서](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)).

## 의미
이번 공식 문서는 회사가 적용 기간·비율·수집 항목·삭제 계획을 직접 밝혔다는 점에서 의미가 있다. 개인 요금제를 회사 기기에서 쓰는 경우에도 대상일 수 있었다고 밝혀, 기업 관리자와 Linux·조직 관리 업데이트 사용자는 설치 버전을 확인할 필요가 있다. 개인정보 영향 범위를 판단할 공식 기준이 생겼다.

## 한계와 반론
공개 내용은 회사 설명 중심이며 실제 어떤 계정에서 무엇이 전송·삭제됐는지는 독립 검증되지 않았다. Sulat는 오프라인 실행에서 모듈이 136개 필드를 만들 수 있다는 분석과 함께, 공개된 유일한 서버 응답은 26개 검사만 요청했고 136개 모두가 전송됐다는 기록은 확인되지 않았다고 전했다([Sulat](https://news.sulat.com/2026/12/28/claude-desktop-device-check/)). 회사는 삭제 완료 시점을 밝히지 않았고, Notebookcheck는 삭제 기한이 제시되지 않았다고 전했다([Notebookcheck](https://www.notebookcheck.com/Claude-Desktop-Anthropic-stoppt-einen-versteckten-PC-Check.1489703.0.html)).

## 아직 모르는 것
정확한 대상 계정 수와 삭제 완료 시점은 공개되지 않았다. 테스트가 계정 제재와 연결됐는지도 확인되지 않았다. iOS·Android 관련 코드를 제거할 업데이트 출시일과 유사 테스트 재도입 여부도 밝혀지지 않았다.

## 출처
- [Removing a fraud prevention test from Claude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) — Anthropic Claude Help Center, 2026-12-29
- [Anthropic turns off a hidden device check in Claude Desktop](https://news.sulat.com/2026/12/28/claude-desktop-device-check/) — Sulat, 2026-12-28 (2026-12-29 업데이트)
- [Claude Desktop: Anthropic stoppt einen versteckten PC-Check](https://www.notebookcheck.com/Claude-Desktop-Anthropic-stoppt-einen-versteckten-PC-Check.1489703.0.html) — Notebookcheck, 2026-12-29
