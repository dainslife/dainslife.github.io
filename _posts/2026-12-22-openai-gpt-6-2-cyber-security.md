---
title: "OpenAI, 보안 특화 GPT-6.2 Cyber 출시…거부 제한 완화"
date: 2026-12-22 21:37:57 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: ko
permalink: /ai-news/2026-12-22/openai-gpt-6-2-cyber-security/
description: "OpenAI가 12월 21일 사이버보안 특화 모델 GPT-6.2 Cyber를 공개하고 검증된 방어팀을 대상으로 일부 범용 모델의 거부 제한을 완화했다. 익스플로잇 발견과 패치를 겨냥한 성능을 내세웠지만 접근은 선별된 프로그램에 한정되고 가격은 공개되지 않았다."
tags: [openai, safety]
---

OpenAI가 12월 21일 사이버보안 특화 모델 GPT-6.2 Cyber를 공개하고 검증된 방어팀을 대상으로 일부 모델의 거부 제한을 완화했다. 새 모델은 취약점 익스플로잇 발견과 패치, 자신이 만든 패치의 견고성을 시험하는 데 특화됐다. OpenAI는 강력한 사이버 능력을 더 많은 방어자에게 제공하면서 오용 통제도 강화했다고 밝혔다.

## 배경
OpenAI는 12월 21일 GPT-6.2 Cyber와 Daybreak 프로그램의 접근 확대를 발표했다. TechCrunch에 따르면 OpenAI는 지난 9월 취약한 방어자를 위해 Daybreak 접근을 10억 달러 규모로 지원하겠다고 약속했지만, 그중 얼마가 쓰였는지는 밝히지 않았다. 이번 조치는 사이버보안 담당자들이 더 강한 공격 도구를 가진 공격자와 맞서는 상황에서 나왔다.

## 근거
OpenAI는 GPT-6.2 Cyber가 취약점을 찾고 관련 버그를 패치하며 자사 패치의 견고성을 시험하는 레드팀 작업에 가장 강력한 모델이라고 설명했다. 회사는 또 GPT-6.3 Astra, GPT-6 Astra, GPT-6.1 Sol 등 가장 유능한 범용 모델 세 개에 대해 제로데이 취약점 발견·검증·패치 같은 사이버보안 작업의 거부를 줄여 접근을 넓힌다고 밝혔다.

Daybreak Red의 선별 고객은 Amazon Bedrock을 포함한 경로로 GPT-6.2 Cyber를 쓸 수 있다. 모든 Daybreak Red 고객은 거부가 줄어든 GPT-6.3 Astra에도 접근하지만 특정 공격적 보안 작업에 대한 제한은 유지된다. Daybreak Blue에는 더 많은 개인과 기업을 초대해 GPT-6 Astra와 GPT-6.1 Sol을 거부 제한이 완화된 상태로 시험하게 한다.

OpenAI가 공개한 평가에서 GPT-6.2 Cyber는 취약점을 이용해 코드 실행에 성공하는지를 보는 ExploitBench Plus에서 82.7%의 사례에서 임의 코드 실행에 성공했다. 같은 평가에서 Gemini Titanium은 63.5%, Claude Mythos 5.2는 36.5%였으며 GPT-6.2 Cyber는 Gemini 모델보다 출력 토큰을 5배 이상 적게 썼다. GPT-6.2 Cyber와 GPT-6.3 Astra는 ExploitGym에서 75% 이상, Binary ExploitBench에서 90% 이상의 시도에서 작동하는 익스플로잇을 개발했고 DeepBinary에서 추정 포상금 100만 달러 이상의 Windows 커널 취약점을 각각 찾아냈다.

OpenAI는 내부 시험에서 GPT-6.2 Cyber가 라우터와 최신 소프트웨어를 쓰는 인기 스마트폰의 원격 익스플로잇 가능 취약점을 찾고 라우터 펌웨어를 직접 패치하기도 했다고 밝혔다. TechCrunch는 GPT-6.2 Cyber가 GPT-6.3 Astra보다 ExploitBench Plus를 완료하는 데 출력 토큰을 두 배 더 썼고, OpenAI가 비용에 대한 질문에 답하지 않았다고 전했다.

## 의미
검증된 보안팀에게는 방어 작업에 필요한 취약점 분석과 패치를 자동화할 수 있는 선택지가 늘었다는 뜻이다. 특히 바이너리와 펌웨어를 다루거나 공격 경로를 재현하는 작업에서 거부 제한 완화가 유용할 수 있다. 반면 접근은 승인된 조직에만 열려 있고, OpenAI는 승인된 이용자에게도 고위험 활동을 막는 통제를 추가했다고 밝혔다. 보안 전문가들이 유사한 역량의 개방형 모델을 쓸 수 있는 상황에서 방어자에게만 제한을 두는 형평성 문제도 함께 제기된다.

## 한계와 반론
GPT-6.2 Cyber는 누구나 쓸 수 있는 공개 모델이 아니며 Daybreak Red와 Blue의 검증·초대를 거쳐야 한다. 가격은 공개되지 않았고, 평가에서 출력 토큰을 더 많이 쓴다는 점은 비용 부담을 키울 수 있다. GPT-6.3 Astra에는 여전히 특정 공격적 보안 작업 제한이 남아 있다.

## 아직 모르는 것
GPT-6.2 Cyber의 가격과 일반 API 제공 여부, Daybreak Blue를 더 많은 조직으로 확대할 시점은 공개되지 않았다. 회사가 공개한 벤치마크의 독립 재현 결과도 아직 확인되지 않았다.

## 출처
- [Introducing GPT‑6.2 Cyber and cyber-critical models in Daybreak](https://openai.com/index/introducing-gpt-6-2-cyber) — OpenAI, 2026-12-21
- [OpenAI is loosening restrictions on its models for cybersecurity pros](https://techcrunch.com/2026/12/21/openai-is-loosening-restrictions-on-its-models-for-cybersecurity-pros/) — TechCrunch, 2026-12-21
