---
title: "Anthropic, Claude Opus 5.6·Sonnet 5.6 출시"
date: 2026-12-22 21:37:57 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: ko
permalink: /ai-news/2026-12-22/anthropic-claude-opus-sonnet-5-6/
description: "Anthropic이 12월 21일 Claude Opus 5.6과 Claude Sonnet 5.6을 출시했다. 두 모델은 전작과 같은 가격에 코딩·분석·3D 설계 성능을 높였고, 생물학·사이버보안·암호학·LLM 사전학습 일부에는 이전 모델로 돌리는 보수적 세이프가드를 적용했다."
tags: [anthropic, benchmarks, safety]
---

Anthropic이 12월 21일 Claude Opus 5.6과 Claude Sonnet 5.6을 출시했다. 두 모델은 전작과 같은 토큰 가격을 유지하면서 코딩·분석·디자인 성능을 높였고, 고위험 요청 일부를 이전 모델로 넘기는 세이프가드를 함께 적용했다. 회사는 Opus 5.6의 일반 출시도 보호 조치를 강화하기 위해 늦췄다고 밝혔다.

## 배경
Anthropic은 12월 21일 두 모델을 발표했다. TechCrunch에 따르면 9월 Opus 5.5와 Sonnet 5.5를 낸 뒤 약 3개월 만의 업데이트다. 회사는 앞서 차기 Opus부터 LLM 사전학습 연구를 차단하겠다고 예고했고, 이번 모델에는 생물학·사이버보안·암호학까지 포함한 세이프가드가 적용됐다.

## 근거
Anthropic은 Opus 5.6이 Opus 5.5보다 크게 향상됐으면서 가격은 같다고 밝혔다. 입력 100만 토큰당 4달러, 출력 100만 토큰당 20달러다. Sonnet 5.6은 입력 100만 토큰당 2달러, 출력 100만 토큰당 10달러로 전작과 같다. 회사는 Opus 5.6이 자료를 더 깊게 읽고 작업을 더 검증하며, 시각·공간 인식 개선으로 시뮬레이션·시각화·프런트엔드 웹·밀집 차트와 문서·3D 모델·이미지와 영상 제작에서 좋아졌다고 설명했다. Sonnet 5.6은 claude.ai 무료 플랜의 기본 모델이 됐다.

두 모델은 Claude Duet에 순차 출시되며, 향상된 공간 능력은 지시로 3D 모델을 만들고 다듬는 새 아티팩트 Claude 3D Builds에 쓰인다. 회사는 적격 유료 플랜 이용자에게 12월 21일부터 1월 3일까지 사용 한도를 최대 2배로 늘린다고 밝혔다. 두 모델은 AWS·Google Cloud·Microsoft Foundry를 포함한 플랫폼에서 출시 당일 이용할 수 있다.

Anthropic이 공개한 표에서 Opus 5.6은 AA Intelligence Index v5.1에서 65점, Sonnet 5.6은 59점이다. 같은 표의 GPT-6.3 Astra는 61점, Gemini 4 Neon은 59점, Gemini Helium은 55점이다. Terminal-Bench 4.1에서는 Opus 5.6이 73.0%, Sonnet 5.6이 67.9%다. 회사는 Opus 5.6이 최대 추론 강도에서 자사 AA 차트 1위이며, High에서는 GPT-6.3 Astra의 최고점과 같은 61점을 약 3분의 1 비용으로 낸다고 밝혔다.

세이프가드는 생물학, 사이버보안, 암호학, LLM 사전학습에 한정된 좁은 AI 연구 영역을 다룬다. 일상적 코딩이나 일반 머신러닝은 사전학습 차단 대상이 아니다. 대부분의 경우 위험 요청은 이전 모델로 전환된다. Anthropic은 보수적이어서 가치 있는 작업 일부를 막을 수 있다고 인정했다.

## 의미
개발자에게 Opus 5.6은 같은 토큰 단가로 코딩과 에이전트 작업의 성능 향상을 기대할 수 있고, Sonnet 5.6은 무료 이용자와 대량 작업의 기본 선택지가 된다는 뜻이다. 동시에 고위험 분류기가 이전보다 적극적으로 개입해 일부 요청은 최신 모델 대신 구형 모델의 답을 받을 수 있다. Anthropic은 이런 제한이 오탐을 줄이면서 점차 완화될 것이라고 설명했다.

## 한계와 반론
Anthropic 스스로 세이프가드가 보수적이어서 가치 있는 작업을 막을 수 있다고 인정했다. TechCrunch는 새 3D 모델링 기능이 실제 현장에서 전용 CAD 소프트웨어와 어떻게 맞설지는 아직 지켜봐야 한다고 짚었다.

## 아직 모르는 것
새 세이프가드의 실제 오탐률과 정당한 연구에 미치는 영향은 공개되지 않았다. Anthropic은 오탐을 줄이면서 제한을 완화하겠다고 했지만 구체적 일정은 제시하지 않았다.

## 출처
- [Claude Opus 5.6 and Claude Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) — Anthropic, 2026-12-21
- [Anthropic releases new Sonnet and Opus models with enhanced 3D skills](https://techcrunch.com/2026/12/21/anthropic-releases-new-sonnet-and-opus-models-with-enhanced-3d-skills/) — TechCrunch, 2026-12-21
