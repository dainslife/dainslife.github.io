---
title: "OpenRouter, 분기 감사 통과 제공자만 고르는 Verified ZDR 출시"
date: 2026-12-23 08:00:17 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: ko
permalink: /ai-news/2026-12-23/openrouter-verified-zdr-privacy-tier/
description: "OpenRouter가 분기 독립 감사나 Stripe 벤더 보안 평가를 통과한 제공자에게만 요청을 보내는 Verified ZDR 계층을 출시했다. 첫날 127개 모델이 대상이며 모든 플랜에서 무료다."
tags: [safety]
---

OpenRouter가 12월 21일 제공자 검증을 강화한 'Verified ZDR' 계층을 출시했다. 분기 독립 보안 감사나 Stripe의 벤더 보안 평가를 통과한 제공자에게만 요청을 보내는 선택지로, 첫날 127개 모델이 대상이다. ZDR은 제공자가 요청 처리 뒤 프롬프트와 응답을 보관하지 않는 약속이며, Verified ZDR은 표준 ZDR에 외부 검증 요건을 더한 것이다.

## 배경

OpenRouter는 이미 제공자가 프롬프트와 응답을 보관하지 않겠다고 자체 확인하는 표준 ZDR을 운영하며 자동 카나리·핑거프린팅 검사를 병행해 왔다. 회사는 약속만으로는 실제 시스템이 그렇게 동작하는지 알 수 없다고 보고, 독립 감사나 보안 평가를 더한 Verified ZDR을 만들었다. ZDR 정의는 프롬프트·완성·이미지·파일·도구 입출력이 영구 저장되거나 로그·관측 도구에 기록되지 않고 학습·평가·인간 검토에 쓰이지 않는 것이다. 법적 남용 보존 같은 허용 예외는 보관 기간과 함께 엔드포인트에 표시된다.

## 근거

Verified ZDR 제공자는 분기 독립 보안 감사를 받거나 대형 클라우드·퍼스트파티 연구소용 Stripe 벤더 보안 평가를 통과해야 한다. Modal이 감사 경로의 첫 자격 제공자이고, Google Vertex, Amazon Bedrock, OpenAI는 Stripe 경로로 자격을 갖췄다.

감사는 승인된 보안 회사가 제공자의 전체 추론 요청 경로를 소스코드 중심으로 검토하고 로그·캐시·저장소·텔레메트리·클라우드 설정을 확인하는 방식이다. 제공자가 감사인에게 직접 비용을 내고 OpenRouter는 감사·등재 수수료를 받지 않으며, 보고서 전문은 제공자와 OpenRouter에 함께 전달된다.

Verified ZDR은 모든 플랜에서 무료다. 이용자는 개인정보 설정에서 'Verified ZDR only'를 켜 해당 제공자에게만 요청을 보낼 수 있고, 기업 관리자는 조직 전체에 이를 강제할 수 있다. 기존 ZDR 이용자는 바꿀 것이 없고, 제공자 선택지를 줄이는 Verified 전용 라우팅은 선택적으로 켠다.

OpenRouter는 ZDR 여부와 관계없이 모든 엔드포인트에 카나리 프로브와 핑거프린팅 검사를 보낸다. 카나리는 0권한 자격증명이나 고유 링크 같은 일회용 미끼로 응답 뒤 보관·유출 흔적을 잡으며, 범위는 88개 제공자의 1,436개 엔드포인트다. 핑거프린팅은 광고된 모델·체크포인트의 정확성, 숨은 전달과 라우팅 혼합, 캐시 동작과 격리를 확인한다.

## 의미

개발자와 기업에는 민감한 요청을 보낼 때 자기 확인에 그친 표준 ZDR 제공자와 외부 감사·평가를 거친 제공자를 구분해 고를 수 있게 됐다는 뜻이다. Verified 전용 라우팅은 서드파티 검증을 통과한 엔드포인트만 남겨 선택지는 줄지만, 데이터 보존 약속을 실제 시스템 수준에서 확인하려는 목적에 맞춰 고를 수 있다. 회사는 이 계층을 모든 플랜에 무료로 열었다.

## 한계와 반론

Superpower Daily는 카나리 트랩이 보관된 프롬프트가 나중에 사용되는 것은 잡아낼 수 있지만, 아무도 건드리지 않은 사본이 삭제됐다는 사실까지 증명하지는 못한다고 짚었다. 회사도 카나리 프로브만으로는 프롬프트가 실제로 삭제됐음을 증명할 수 없어 감사를 도입했다고 설명한다.

Verified ZDR이라도 검증 경로는 같지 않다. Modal처럼 분기 독립 감사를 받는 제공자와 달리 대형 클라우드·퍼스트파티 연구소는 Stripe 벤더 보안 평가로 자격을 얻는다. 감사는 특정 시점의 시스템 스냅샷이어서 제공자는 3개월마다 재심사를 받아야 배지를 유지한다. Verified 전용 라우팅은 표준 ZDR 제공자를 제외하므로 선택지를 줄인다.

## 아직 모르는 것

Verified 전용 라우팅에서 실제로 남는 엔드포인트 수와 모델 목록은 공개 글에서 수치로 제시되지 않았다. 개별 제공자의 감사 보고서 공개 요약과 발견 사항은 확인되지 않았다. 감사와 Stripe 평가가 데이터 삭제를 어느 수준까지 확인하는지에 대한 독립 분석도 확인되지 않았다.

## 출처
- [Introducing Verified ZDR](https://openrouter.ai/blog/announcements/verified-zdr/) — OpenRouter, 2026-12-21
- [Securing the inference supply chain: how OpenRouter tests and audits providers](https://openrouter.ai/blog/announcements/securing-the-inference-supply-chain/) — OpenRouter, 2026-12-21
- [OpenRouter adds free privacy verification and continuous checks of AI providers](https://superpowerdaily.com/posts/openrouter-adds-free-privacy-verification-and-continuous-checks-of-ai-providers) — Superpower Daily, 2026-12-21
