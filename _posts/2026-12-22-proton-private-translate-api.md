---
title: "Proton, 75개 언어 개인정보 보호 번역기·API 출시"
date: 2026-12-22 21:37:57 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: ko
permalink: /ai-news/2026-12-22/proton-private-translate-api/
description: "Proton이 12월 21일 Lumo AI 기반의 개인정보 보호 번역 서비스 Proton Translate와 개발자용 API를 출시했다. 텍스트·이미지·문서를 75개 언어로 번역하면서 입력을 브라우저에서 암호화하고 번역 데이터를 AI 학습에 저장하지 않는다고 회사는 밝혔다."
---

Proton이 12월 21일 Lumo AI 기반의 개인정보 보호 번역 서비스 Proton Translate와 개발자용 API를 출시했다. 텍스트·이미지·문서를 75개 언어로 번역하면서 입력을 브라우저에서 암호화하고 번역 데이터를 AI 모델 학습에 저장하지 않는다고 회사는 밝혔다. 서비스는 웹에서 무료로 시작할 수 있고 유료 이용자는 더 긴 문서를 한 번에 번역할 수 있다.

## 배경
Proton은 스위스에 기반을 둔 개인정보 중심 온라인 서비스 회사다. TechCrunch에 따르면 회사는 계약서나 의료·재무 기록처럼 민감한 문서를 기존 번역 서비스에 올리고 싶지 않아 자체 번역 도구를 만들었다. 약 12개국에 자회사를 두고 여러 언어로 일하는 내부 수요도 출발점이었다.

## 근거
Proton은 Proton Translate가 텍스트와 이미지, PDF·Word 문서·PowerPoint 프레젠테이션을 번역하며 원본과 번역문을 같은 화면에서 나란히 보여 준다고 설명했다. 긴 문서에서는 반복되는 용어를 찾아 일관되게 번역하고, 받아쓰기로 말한 내용을 전사·번역할 수도 있다. 이용자는 직역과 자연스러운 번역 중 선택하고, 문체의 격식과 성별 표현을 조정할 수 있다.

회사에 따르면 브라우저가 입력을 기기에서 암호화해 보내면 Lumo가 번역하고, 암호화된 결과를 브라우저가 다시 복호화한다. 문서 번역에서는 브라우저가 번역문을 원래 레이아웃에 맞춰 재구성하며 문서 내용을 메모리에만 두고 디스크에 쓰지 않는다. 회사는 요청에 대한 서버 측 로그를 보관하지 않고 스위스와 유럽의 Lumo 인프라에서 처리하며, 데이터를 모아 AI 학습에 쓰지 않는다고 밝혔다.

개발자용 Proton Translate API는 앱과 서비스에 비공개 번역을 붙일 수 있게 한다. 기존에 Google Translate나 DeepL API를 쓰던 개발자가 전환하기 쉽도록 두 API와 호환된다. 가격은 100만 문자당 5크레딧이며 Lumo API와 같은 크레딧 잔액을 쓴다. 회사에 따르면 5달러어치 Lumo API 크레딧으로 100만 문자를 번역할 수 있다.

웹에서는 계정 없이 한 번에 최대 2,000자를 무료로 번역할 수 있다. 등록 사용자는 5,000자, 유료 Proton 요금제 이용자는 10,000자까지 한 번에 처리할 수 있으며 남용 방지를 위한 속도 제한이 적용된다. 회사는 13개 언어쌍을 대상으로 Google Translate와 비교한 블라인드 테스트에서 참가자들이 Proton Translate 결과를 Google Translate보다 두 배 이상 자주 선호했다고 밝혔다. 회사는 187건의 비교에서 참가자가 서비스를 모르는 채 1점에서 5점으로 품질을 평가했다고 설명했다.

## 의미
의료·금융·계약 문서처럼 남에게 보이기 꺼리는 자료를 번역하려는 이용자와 자사 앱에 번역 기능을 넣으려는 개발자에게 새 선택지가 생겼다는 뜻이다. API가 기존 Google Translate·DeepL과 호환된다는 점은 전환 비용을 낮추려는 개발자에게 특히 중요하다. 다만 무료 범위는 짧은 텍스트에 한정되고 긴 문서와 업무용 이용은 계정·유료 요금제·API 크레딧으로 이어진다.

## 한계와 반론
번역 품질 비교는 Proton이 직접 실시한 테스트여서 독립 기관의 검증 결과는 아니다. TechCrunch에 따르면 AI 서버는 번역을 위해 암호를 일시적으로 풀었다가 결과를 다시 암호화하므로, 기기 밖으로 평문이 전혀 나가지 않는 구조와는 다르다. 출시 시점에는 웹에서만 쓸 수 있다.

## 아직 모르는 것
한국어와 일본어를 포함한 개별 언어의 번역 품질과 세부 지원 목록은 발표에서 확인되지 않았다. 전용 모바일 앱 출시 여부와 시점도 정해지지 않았으며, 회사는 관심이 충분하면 검토하겠다고만 했다.

## 출처
- [Introducing Proton Translate, a private way to translate across 75 languages](https://proton.me/blog/proton-translate) — Proton, 2026-12-21
- [Proton takes on Google Translate with a privacy-focused translation service](https://techcrunch.com/2026/12/21/proton-takes-on-google-translate-with-a-privacy-focused-translation-service/) — TechCrunch, 2026-12-21
