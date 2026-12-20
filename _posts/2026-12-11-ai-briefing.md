---
layout: post
title: "AI 뉴스 다이제스트 — 2026-12-11"
date: 2026-12-11 09:00:00 +09:00
lang: ko
type: digest
---

## 1. 모델 릴리즈
- 🔥 [OpenAI GPT-6.3 Astra 출시](https://openai.com/index/introducing-gpt-6-3-astra/) — 플래그십. **오디오·동영상을 직접 이해**, 장시간 작업 모드 추가. Terminal-Bench 4.1에서 67.3%. ([GeekNews](https://news.hada.io/topic?id=38823))
  - 3순위 평가: Artificial Analysis Intelligence Index **64점(2위)** — Claude Fable 5.2보다 1점 낮지만 **과제당 비용은 약 1/4**. ([artificialanalysis](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)) — 12/9 루머가 실제로 확정된 케이스.
- [Mistral AI 24B 멀티모달 임베딩 모델](https://af.net/realtime/ai-model-releases-december-2026/) — 오픈 웨이트(Apache 2.0), 이미지 검색 R@1 80.2.
- [BeevR 12월 집계](https://beevr.ai/blog/ai-model-releases-december-2026) — 12/1~11 총 18개 릴리즈, Anthropic·OpenAI·Gemini 4 텍스트 라인은 신규 없음. MiniMax M4는 가중치 공개 예고.
- ⚠️ Grok 4.8 — 12/9 출시설이 있었으나 여전히 미확인.

## 2. 가격 변동
- 🔥 [OpenAI 역대 최대 모델 퇴역](https://theaicontroller.substack.com/p/ai-daily-9-six-models-die-friday) — **12/11부로 gpt-5·gpt-5-mini/nano/pro·o3·o3-pro + ChatGPT Advanced/Standard 음성 종료**. 대체: `gpt-6.1-sol`·`gpt-6.1-terra`·`gpt-6-luna`, 음성은 GPT-Live. API로 gpt-5/o3 계열을 쓰던 곳은 즉시 마이그레이션 필요. ([T-Minus AI 마이그레이션 표](https://www.tminusai.com/blog/what-changed-in-ai-november-2026))
- 신규 가격 발표는 없었음.

## 3. 코딩 에이전트 생태계
- [unslop-anything](https://github.com/erkamyaman/unslop-anything) — 앱·웹에서 "AI 티 나는 UI"를 찾아 고치는 에이전트 스킬(Claude Code·Codex·Cursor·OpenCode 지원). ([GeekNews](https://news.hada.io/topic?id=38837))
- [Baton](https://github.com/SongKye) — Claude Code·Codex·Antigravity·OpenCode 세션을 한 브라우저에 모으는 로컬 우선 대시보드. ([GeekNews](https://news.hada.io/topic?id=38832))
- [Earendil Radius 정식 출시](https://earendil.com/posts/radius/) — 오픈소스 에이전트 Pi용 멀티 공급자 유료 모델 게이트웨이. ([GeekNews](https://news.hada.io/topic?id=38830))
- [암호학 연구자들, Anthropic·OpenAI에 최신 모델 접근권 요구](https://cryptography-letter.ai) — 보안 연구를 위한 모델 접근 성명. ([GeekNews](https://news.hada.io/topic?id=38826))

## 4. organize-gui
- **즉시 실행 가능**: `openai` 프리셋의 추천 모델 목록에 `gpt-6.3-astra` 추가(검증되면) + gpt-5/o3 계열이 12/11부로 퇴역했으니 문서·프리셋에 구모델 언급이 있으면 정리. PROVIDER_CATALOG는 `organize_gui/nl_parser.py`.
- 참고: [Claude Code 플러그인 Atlas](https://news.hada.io/topic?id=38794) 같은 "코드 시각화" 접근은 organize-gui 구조 파악에도 유용한 패턴.

*(GeekNews 크롤링 포함. 내일 아침 9시에 12/12분 배포 예정)*
