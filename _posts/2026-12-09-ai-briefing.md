---
layout: post
title: "AI 뉴스 다이제스트 — 2026-12-09"
date: 2026-12-09 09:00:00 +09:00
lang: ko
type: digest
---

## 1. 모델 릴리즈
- [Meta Muse Ember 1.1 정식 공개](https://www.marktechpost.com/2026/12/09/meta-muse-ember-1-1-release/) — **소형 모델 기준 30% 저렴**, 에이전트 서브태스크 전용으로 설계. 12/8 보도의 공식 분석본. ([sirumors](https://sirumors.com/n/s-511ffad9b356) — 전일 요약)
- ⚠️ [Grok 4.8 오늘 출시설, GPT 6.3 Astra 조기 출시설](https://x.com/testingcatalog/status/2130590215735525772) — 출처가 예측 계정이라 루머. 확정되면 다음 브리핑에 반영.
- [Claude Fable 5.2가 5시간 만에 왜소행성 후보 발견](https://aiweekly.co/ai-news-today/edition/2026-12-09) — 과학 탐색 에이전트 사례.
- 새 오픈 웨이트 LLM은 없었음. (12월 누적: 17개 모델 중 11개가 오픈 웨이트 — [af.net 집계](https://af.net/realtime/ai-model-releases-december-2026/))

## 2. 가격 변동
- 어제 신규 발표 없음. Muse Ember 1.1의 30% 저가가 이번 주 화두 (위 1번 참조).

## 3. 코딩 에이전트 생태계
- 🔥 [OpenRouter "State of AI 2026"](https://openrouter.ai/state-of-ai/2026) — 1년간 **3,130조 토큰** 처리(전년 대비 ~25배), 지출 ~9배. 모델별 점유율 데이터가 포함돼 라우팅·프리셋 선택에 유용. ([GeekNews](https://news.hada.io/topic?id=38624))
- [로컬 LLM으로 개발할 시대가 왔나?](https://blog.klabbet.com/2026/12/07/local-llm-development-is-here/) — 로컬 Qwen4 35B A3B vs GPT Terra 6.1 실사용 비교: 속도는 비슷, Qwen4는 수정 요청이 더 많음. ([GeekNews](https://news.hada.io/topic?id=38628))
- [World Mechanics](https://mlq.ai/news/world-mechanics-launches-with-30m-a16z-led-pre-seed-to-decode-physical-world-ai-models/) — a16z 리드 $30M 프리시드, 물리 세계 AI 모델 연구 PBC.
- 에이전트 CLI(Claude Code·Codex·OpenCode) 자체 업데이트는 어제 확인된 것 없음. ⚠️ Grok이 홀리데이 릴리스로 테슬라 차량에 탑재·문자 전송 지원 — 소셜 출처.

## 4. organize-gui
- **실행 제안**: OpenRouter State of AI 2026 보고서의 모델 점유율 데이터를 보고 `openrouter` 프리셋의 추천 모델 리스트를 갱신할 가치가 있음 — 사용자가 많이 쓰는 모델 순으로 정렬하면 프리셋 실용성이 올라감.
- 여전히 대기 중: Amazon Ergo 네이티브 프리셋(Bedrock 인증 구현 필요).

*(GeekNews 크롤링 포함. 내일 아침 9시에 12/10분 배포 예정)*
