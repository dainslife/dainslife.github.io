---
title: "Google, Gemini에 암호분석 안전장치…이용정책도 개정"
date: 2026-12-28 08:00:10 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: ko
permalink: /ai-news/2026-12-28/google-gemini-cryptanalysis-safeguards/
description: "Google이 최신 Gemini 모델에 널리 쓰이는 암호 체계를 깨거나 약화하는 용도를 막는 안전장치를 적용하기 시작했고, 생성형 AI 이용정책에서도 널리 쓰이는 암호의 보안을 떨어뜨리는 용도를 금지한다는 점을 더 분명히 하겠다고 밝혔다."
tags: [google, safety]
---

Google이 최신 Gemini 모델에 널리 쓰이는 암호 체계를 깨거나 약화하는 용도를 막는 안전장치를 적용하기 시작했고, 생성형 AI 이용정책에서도 널리 쓰이는 암호의 보안을 떨어뜨리는 용도를 금지한다는 점을 더 분명히 하겠다고 밝혔다. 발표는 12월 27일 Google DeepMind 블로그를 통해 나왔으며, 같은 날 TechCrunch가 이를 보도했다.

## 배경
Google DeepMind에 따르면 최근 암호분석 기술이 빠르게 진전되면서 AI를 이용한 공격이 널리 쓰이는 암호를 깨뜨릴 위험이 커지고 있다. 이달 초에는 미국 국가안보국(NSA)과 사이버보안인프라보안국(CISA), 국가사이버국장실(ONCD)이 12월 2일 포스트양자 암호로의 전환을 앞당기라고 권고했고, Google도 다른 AI 기업·인터넷 기업들과 함께 전환 지원을 약속했다. TechCrunch에 따르면 Anthropic과 OpenAI도 인터넷을 보호하는 일부 암호의 약점을 발견했다고 밝혔고, 이를 둘러싼 혼란과 추측은 비트코인 등 암호화폐의 대규모 매도세로 이어졌다. 두 회사는 그 약점이 대중에게 즉각적인 위협은 아니라고 말했다. ⚠️

## 근거
Google DeepMind는 방어자들과의 광범위한 논의와 미국 정부와의 협력을 거쳐 생성형 AI 금지 이용정책을 개정하겠다고 밝혔다. 개정안은 널리 쓰이는 암호의 보안을 줄이는 데 모델을 사용하는 행위가 금지된다는 점을 더 분명히 한다([Google DeepMind 발표](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/), [TechCrunch](https://techcrunch.com/2026/12/27/google-says-its-adding-guardrails-to-prevent-gemini-from-weakening-cryptography/)).

이와 함께 최신 Gemini 모델인 Carbon과 Neon부터 안전장치를 순차 적용하기 시작했다. 이 장치는 Gemini가 널리 쓰이는 암호 체계를 깨거나, 암호의 경도 가정을 약화하거나, 암호에 영향을 미치는 방식으로 계산 복잡도 클래스 간 격차를 줄이는 데 쓰이지 못하게 하는 것을 목표로 한다([Google DeepMind 발표](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)).

Google은 방어적 보안, 교육, 다른 과학 분야에 미치는 영향을 최소화하기 위해 주의했다며 가드레일이 "매우 특정한 소수의 요청"에만 영향을 줄 것으로 예상한다고 설명했다. 보안 실무자는 Gemini로 코드를 포스트양자 암호로 옮기거나 암호 라이브러리로 소프트웨어를 보호하는 작업을 계속할 수 있다([Google DeepMind 발표](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/), [TechCrunch](https://techcrunch.com/2026/12/27/google-says-its-adding-guardrails-to-prevent-gemini-from-weakening-cryptography/)).

회사는 또 암호학·암호분석 알고리즘의 교과서적 학습과 수학적 증명 생성·검증은 계속 지원하겠다고 밝혔다. Gemini는 일반적인 수학·과학 질의에도 계속 쓰일 수 있다. ⚠️

Google은 이중 용도 기술인 암호분석을 다루는 AI 가드레일이 불필요한 거절을 낳을 수 있다는 점을 인정하고, 오탐을 줄이도록 안전장치를 계속 다듬겠다고 했다([Google DeepMind 발표](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/), [TechCrunch](https://techcrunch.com/2026/12/27/google-says-its-adding-guardrails-to-prevent-gemini-from-weakening-cryptography/)).

## 의미
이번 발표는 AI가 암호 해독과 사이버 공격에 악용될 수 있다는 우려가 실제 모델의 거절 동작과 이용 약관으로 옮겨진 사례로 볼 수 있다. 보안 연구자와 개발자에게는 Gemini가 암호 취약점이나 암호의 이론적 토대를 다루는 일부 요청을 거부할 수 있다는 뜻이어서, 해당 용도로 모델을 활용하던 작업 흐름을 조정해야 할 수 있다. Google은 영향이 제한적일 것으로 예상하지만, 허용 여부가 요청의 목적에 따라 갈리는 만큼 연구자들이 사전에 결과를 가늠하기 어려워질 수 있다.

## 한계와 반론
가장 큰 반론은 정당한 연구와 방어 활동까지 위축될 수 있다는 점이다. Google 스스로도 불필요한 거절이 나올 수 있다고 인정한 만큼, 안전장치가 실제로는 더 넓은 요청을 막을 가능성이 남는다. TechCrunch는 Anthropic이 모델의 AI 연구 활용을 제한한 뒤 비판을 받았고, 소셜미디어 일부 이용자가 Google도 비슷한 길을 가는 것 아니냐고 지적했다고 전했다. ⚠️

## 아직 모르는 것
안전장치가 Gemini 앱과 API에서 각각 어떤 요청을 거절하는지, 거절이 실제로 얼마나 자주 발생하는지는 공개되지 않았다. 개정된 이용정책의 최종 문안과 시행 시점도 확인되지 않았다.

## 출처
- [Dedicated cryptanalysis safeguards for Gemini](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/) — Google DeepMind, 2026-12-27
- [Google says it's adding guardrails to prevent Gemini from weakening cryptography](https://techcrunch.com/2026/12/27/google-says-its-adding-guardrails-to-prevent-gemini-from-weakening-cryptography/) — TechCrunch, 2026-12-27
