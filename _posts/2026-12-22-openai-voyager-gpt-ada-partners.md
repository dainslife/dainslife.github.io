---
title: "OpenAI, 미공개 모델 GPT-Ada 공개…Voyager 파트너 시작"
date: 2026-12-22 21:37:57 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: ko
permalink: /ai-news/2026-12-22/openai-voyager-gpt-ada-partners/
description: "OpenAI가 12월 21일 기업·연구기관에 미공개 모델 접근을 제공하는 Voyager를 공개하고 첫 모델로 GPT-Ada를 내놨다. GPT-Ada는 아직 일반에 출시되지 않았지만 칩 설계와 소프트웨어 최적화에서 기존 모델을 크게 앞선다고 회사는 주장했다."
tags: [openai, benchmarks, hardware]
---

OpenAI가 12월 21일 기업과 연구기관에 미공개 모델을 제공하는 파트너 프로그램 Voyager를 공개하고 첫 모델로 GPT-Ada를 내놨다. GPT-Ada는 일반에 판매되는 모델이 아니라 선별된 파트너가 시험하는 프런티어 모델이다. OpenAI는 칩 설계와 커널 최적화 같은 과제에서 기존 모델을 크게 앞선 성과를 냈다고 주장했다.

## 배경
OpenAI는 12월 21일 Voyager를 발표했다. TechCrunch에 따르면 이 프로그램은 기업과 연구기관이 아직 공개되지 않은 모델을 가장 어려운 문제에 적용하도록 OpenAI가 함께 협력하는 형태다. 첫 번째로 제공되는 모델은 GPT-Ada이며, OpenAI는 아직 특성을 탐색 중이라고 밝혔다. 회사는 이 프로그램이 파트너와 얻은 학습을 일반 공개 모델에 더 빠르고 안전하게 반영하는 점진적 배포 원칙 위에 있다고 설명했다.

## 근거
OpenAI는 초기 파트너로 AMD, Shopify, Epic Games 등을 언급했다. TechCrunch는 기업 이용자는 토큰을 구매하고 다른 이용자는 비용을 개별 협상하지만 OpenAI가 가격을 공개하지 않았다고 보도했다.

회사는 GPT-Ada가 글 설명만으로 64비트 RISC-V CPU 코어를 설계한 시험에서 최대 추론 강도 기준 90%의 설계가 세 가지 기준을 모두 충족하고 참조 코어보다 모든 평가 작업에서 앞섰다고 주장했다. 통과한 설계의 평균 추정 처리량은 참조 코어의 5.0배였고, GPT-6.3 Astra는 2.1배, GPT-6.2 Astra는 1.6배였다. 시뮬레이션에서 GPT-Ada가 설계한 코어는 Linux를 부팅하고 메모리 시험을 통과했다.

소프트웨어 최적화에서도 GPT-Ada를 활용한 에이전트 팀은 Codex에서 GPT-6.3 Astra의 처리량을 비슷한 지연시간에 30% 이상 높였다. SemiAnalysis가 검증했다는 벤치마크에서는 GPT-Ada가 작성한 소프트웨어가 같은 트래픽에 필요한 하드웨어 비용을 1억 달러에서 최대 2,800만 달러로 줄일 수 있다고 추정했다.

TechCrunch는 GPT-Ada가 AI 연구 수행 능력을 재는 Vals RSI 지수에서 기록상 최고점을 받았다고 보도했다. 다만 OpenAI가 독립 평가자에게 이 모델의 정렬과 회피성을 시험하도록 허용한 것으로 보이지는 않는다고 덧붙였다.

## 의미
GPT-Ada를 쓰는 것은 일반 개발자에게 열린 변경이 아니라 선별된 기업과 연구기관이 OpenAI와 협력해 자체 문제에 적용하는 기회라는 뜻이다. OpenAI는 파트너와의 작업으로 모델을 개선해 공개 모델에도 반영하겠다고 했지만, 가장 강력한 새 모델은 먼저 협상한 파트너가 이용하는 구조다. 회사가 제시한 칩 설계와 커널 최적화 수치가 재현된다면 모델 학습·추론 비용을 낮추는 데 영향이 있을 수 있다는 해석이 가능하다. 다만 아직 독립 검증 전이다.

## 한계와 반론
GPT-Ada는 일반 출시 전 모델이며 가격도 공개되지 않았다. TechCrunch는 독립 평가자가 정렬과 회피성을 검증하도록 허용된 것으로 보이지 않는다고 지적했다. OpenAI가 공개한 수치는 회사와 파트너가 낸 결과로, 경쟁 모델과의 비교도 제한된 과제에 한정됐다.

## 아직 모르는 것
GPT-Ada의 모델 크기와 학습 방식, 정확한 가격은 공개되지 않았다. 어떤 조직이 어떤 조건으로 이용할 수 있는지와 평가 과제 밖의 성능, 독립 재현 결과도 아직 확인되지 않았다.

## 출처
- [Introducing OpenAI Voyager](https://openai.com/index/voyager) — OpenAI, 2026-12-21
- [OpenAI wants partners for GPT-Ada, a powerful unreleased AI model](https://techcrunch.com/2026/12/21/openai-wants-partners-for-gpt-ada-a-powerful-unreleased-ai-model/) — TechCrunch, 2026-12-21
