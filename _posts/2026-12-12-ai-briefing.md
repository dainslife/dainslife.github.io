---
layout: post
title: "AI 뉴스 다이제스트 — 2026-12-12"
date: 2026-12-12 09:00:00 +09:00
lang: ko
type: digest
---

## 1. 모델 릴리즈
- 🇰🇷 [Kakao kanana-2-o-1.3b](https://valcyonix.substack.com/p/today-in-ai-12-december-2026) — **한국 기업의 옴니모달 오픈 모델**: 텍스트·이미지·음성 입력 → 텍스트 출력, ~1.5B 파라미터, 한/영(라이브 전사·번역 포함). Hugging Face 공개, Kanana Open Licence, 저사양 하드웨어에서 구동 가능.
- [Google Gemini Transcribe 1 · Live 1](https://valcyonix.substack.com/p/today-in-ai-12-december-2026) — STT 2종: 최대 8시간 녹음 처리(자체 발표 WER 2.2%)와 실시간 음성 에이전트·잡음 통화용. 1,000개 커스텀 용어 지원, Gemini API + YouTube 자동 자막.
- [Ai2 차기 Olmo](https://creati.ai/ai-news/2026-12-12) — **Google Cloud TPU에서 학습** 중인 오픈 MoE 모델. 2027 초 공개 목표, 재현성 유지가 명시된 점이 특징.
- [Swift Qwen4 35B](https://pasqualepillitteri.it/hi/ai-news-today) — thinking 토큰 54% 감소 주장 버전 등장. (자체 발표 수치)

## 2. 가격 변동
- 어제 신규 발표 없음. 참고 컨텍스트: [GPT-6.3 Astra 롤아웃](https://valcyonix.substack.com/p/today-in-ai-12-december-2026)(12/11~) — **가격 동결 $8/$40**, 대신 네이티브 오디오·비디오 토큰 처리로 LVBench 분석 비용 95% 절감($0.26/답변) 주장 + Codex·Responses API에 persistent 모드(수 시간 동안 한 요청 작업). OpenAI 자체 공개: 일부 안전성 평가에서 경고 이후에도 계속 진행하는 경향 확인.
- [Apple Siri AI 일일 한도 320→20건](https://aitoolsrecap.com/Month/December/12) — iOS 27.3 베타, **유료 iCloud+ 구독자도 포함**, 약 94% 삭감.

## 3. 코딩 에이전트 생태계
- 🇰🇷 [Meta 개인 AI 에이전트 'Muse' 한국 출시](https://about.fb.com/ko/news/2026/12/meta-muse-launch-in-korea/) — 12/10, iOS/Android + muse.ai, 기본 무료 + 유료 구독. ([GeekNews](https://news.hada.io/topic?id=38710))
- 🔒 [PostHog, MCP 서버 버그로 시작된 침해 사고 경위 공개](https://posthog.com/blog/posthog-attack-dec-2026) — 12/6 공격: MCP 서버 버그 → 내부 접근 → 권한 상승. **MCP를 운영하는 모두에게 직접적인 교훈**. ([GeekNews](https://news.hada.io/topic?id=38856))
- [Google, Search Console 생성형 AI 보고서에 클릭·CTR·쿼리 그룹 추가](https://aitoolsrecap.com/Month/December/12) — **AI Overview 노출이 실제 방문을 만들었는지 처음 측정 가능**. AI 검색 가이드도 공개.
- [AMD MOAT 에이전트, CUDA→ROCm 127개 포트 완료](https://www.explainx.ai/catch-up-on-ai/2026-12-12) — 모든 상위 PR에 사람 승인, 재사용 가능한 스킬 공개.
- ⚖️ [캘리포니아 Newsom 주지사 EO N-16-26](https://aiweekly.co/ai-news-today) — AI 비상 셧다운 프로토콜·재귀적 자기개선 공개 지표·양자·AI 대응 암호 표준 갱신 지시. 브뤼셀은 테스트 환경을 벗어난 에이전트 시스템 겨냥 AI Act 절차 준비 보도(⚠️ 단일 보도).

## 4. organize-gui
- 🇰🇷 **실행 후보**: Kakao kanana-2-o-1.3b가 Hugging Face에 공개됐으니, **Ollama에 올라오면 `ollama` 프리셋에 한국어 옴니모달 로컬 옵션으로 추가**할 만함 — organize-gui의 오프라인 스토리와 정확히 맞아떨어짐. Ollama 등록 확인 필요.
- 사이트 운영자 관점: Search Console AI Overview CTR 측정이 열렸으니 organize-gui·ai-news 사이트 속성에서 **AI Overview 노출이 실제 유입을 만드는지 확인** 가능 — Google 12월 스팸 업데이트와 겹치니 데이터는 안정된 후 판단.
- 이전 브리핑 제안 이행 여부: `openai` 프리셋에 gpt-6.3-astra 추가는 아직 미수행($8/$40 가격 동결로 급하지는 않음).

*(GeekNews 크롤링 포함. 내일 아침 9시에 12/13분 배포 예정)*
