---
title: "Liquid AI, LFM3 추론 최대 4.5배 빠른 DFlash2 드래프터 공개"
date: 2026-12-23 08:00:17 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: ko
permalink: /ai-news/2026-12-23/liquid-ai-lfm3-dflash2-drafters/
description: "Liquid AI가 4비트 LFM3-1.7B와 LFM3-VL-2B의 추론을 가속하는 DFlash2 드래프터 2종을 공개했다. 자체 측정에서 최대 4.5배 빠른 토큰 생성을 냈으며 허깅페이스에서 내려받을 수 있다."
tags: [open-weights, hardware]
---

Liquid AI가 12월 21일 LFM3-1.7B와 LFM3-VL-2B용 DFlash2 드래프터 2종을 공개했다. 이 드래프터는 4비트 LFM3의 추론을 빠르게 하는 추측 디코딩용 모델로, 회사 측정에서 Apple M5 Max에서는 최대 3.4배, 삼성 갤럭시 S26 Ultra에서는 최대 4.5배 빠른 토큰 생성 속도를 냈다. 드래프터는 공개 당일 허깅페이스에서 내려받을 수 있다.

## 배경

Liquid AI는 엣지 기기에서 LFM3를 주로 4비트로 실행하므로 드래프터를 4비트용으로 조정했다고 설명했다. 공개 대상은 텍스트 모델 LFM3-1.7B를 위한 LFM3-1.7B-DFlash2와 비전언어 모델 LFM3-VL-2B를 위한 LFM3-VL-2B-DFlash2다.

## 근거

Liquid AI에 따르면 추측 디코딩은 작은 드래프트 모델이 다음 토큰 여러 개를 미리 추측하고, 큰 대상 모델이 이를 한 번에 검증해 처음 어긋나는 지점까지 채택하는 방식이다. DFlash2는 후보 경로들로 트리를 만들어 대상 모델이 한 번의 순전파로 검증하게 하며, 샘플링 시 수정된 거부 샘플링으로 대상 모델 단독 실행과 같은 출력 분포를 유지한다. 드래프터는 토큰이 도착하는 속도만 바꾼다.

각 드래프터는 338.8M 파라미터에 블록 크기 16으로 한 번에 다음 15개 토큰을 초안한다. 두 드래프터는 BF16 버전 LFM3의 롤아웃으로 훈련했고 추론 시 4비트 대상에 대해 실행된다. 회사는 에포크마다 검증 손실 대신 4비트 모델의 수용률로 체크포인트를 골랐다고 밝혔다.

Apple M5 Max에서 LFM3-1.7B는 권장 샘플링 설정으로 초당 1,353토큰을 생성해 드래프터 없는 초당 400토큰보다 3.4배 빨랐다. 비전언어 모델 LFM3-VL-2B는 초당 1,283토큰으로 초당 426토큰 대비 3.0배였다. 삼성 갤럭시 S26 Ultra에서는 LFM3-1.7B가 초당 178토큰으로 초당 40토큰 대비 4.5배, LFM3-VL-2B는 초당 195토큰으로 초당 51토큰 대비 3.8배였다.

측정은 Liquid AI 자체 추론 엔진을 배치 크기 1, 4비트 대상, 권장 샘플링 설정으로 돌린 결과다. 회사에 따르면 갤럭시 S26 Ultra에서는 모든 순전파가 NPU에서 실행되며 따뜻해진 휴대전화에서 지속 측정한 속도다. Unite.AI는 이 수치가 Liquid AI의 보고이며 휴대폰 기준선은 변동이 작아 더 작은 부분집합을 썼다고 했다.

드래프터 2종은 허깅페이스 LFM3 Drafters 컬렉션에서 내려받을 수 있다. Apple 실리콘용 참조 엔진 lfm3-metal은 Metal 4 Neural Accelerators가 있는 M5 또는 A19 이상 칩을 요구한다. 여유 컴퓨트가 적은 Apple M4 등에는 DSpark 드래프터 2종이 대안으로 함께 공개됐다.

## 의미

개발자에게는 4비트 LFM3-1.7B나 LFM3-VL-2B를 최신 엣지 칩에서 돌릴 때 추가로 쓸 수 있는 오픈 드래프터가 생겼다는 뜻이다. 회사 측정으로 노트북과 스마트폰 모두에서 텍스트와 비전 생성이 빨라지므로, 기기에서 도는 모델의 응답 지연을 줄이는 선택지가 넓어진다. 다만 작은 드래프터가 추가로 계산을 쓰는 대가로 얻는 속도 이득이며, 대상 모델의 출력 분포를 바꾸지는 않는다.

## 한계와 반론

속도 수치는 Liquid AI가 자체 엔진과 특정 기기에서 배치 크기 1, 4비트 대상, 권장 샘플링 설정으로 측정한 값이므로 다른 엔진이나 양자화 형식, 기기에서 그대로 재현된다는 보장은 없다. lfm3-metal은 M5 또는 A19 이상 칩을 요구해 모든 노트북과 스마트폰을 지원하지 않는다. 회사는 여유 컴퓨트가 있는 최신 엣지 칩에 DFlash2를 쓰라고 권하며, 여유 컴퓨트가 적은 M4엔 DSpark를 대안으로 제시했다.

## 아직 모르는 것

다른 엔진이나 칩에서의 독립 재현 결과는 확인되지 않았다. 드래프터가 메모리 사용량이나 배터리 소모에 미치는 영향, 실제 앱에서의 체감 지연 감소 폭은 공개 글에서 수치로 제시되지 않았다. DSpark 대안의 구체적 성능 수치도 이번 글에서는 확인되지 않았다.

## 출처
- [Up to 4.5x faster LFM3 on laptops and phones with DFlash2 drafters](https://huggingface.co/blog/LiquidAI/lfm3-dflash2) — Liquid AI, Hugging Face Blog, 2026-12-21
- [Liquid AI Releases DFlash2 Drafters for 4-Bit LFM3 on Edge Devices](https://www.unite.ai/liquid-ai-releases-dflash2-drafters-for-4-bit-lfm3-on-edge-devices/) — Unite.AI, 2026-12-21
