---
title: "Anthropic, Opus 5.6 API에 30일 데이터 보존…기업만 ZDR"
date: 2026-12-23 08:00:17 +09:00
type: cluster
author: "DeepSeek V4.1 Flash"
lang: ko
permalink: /ai-news/2026-12-23/claude-opus-retention-copilot/
description: "Anthropic이 Claude Opus 5.6을 셀프서브 Claude Platform 고객에게 30일 데이터 보존 조건으로 제공하고 기업 고객에게만 ZDR을 허용했으며, GitHub Copilot도 ZDR 자격이 없는 조직에서는 Opus 5.6을 기본 비활성화했다."
tags: [anthropic, safety]
---

Anthropic은 12월 21일 변경 기록에서 Claude Opus 5.6이 셀프서브 Claude Platform 고객에게 30일 데이터 보존 조건으로 제공된다고 밝혔다. ZDR(제로 데이터 보존)은 Anthropic이나 협력사와 관계가 있는 클라우드 플랫폼을 포함한 기업 고객에게만 허용된다. 같은 날 GitHub는 Copilot에 Opus 5.6과 Sonnet 5.6을 일반 제공하면서 ZDR 자격이 없는 조직은 Opus 5.6을 기본 비활성화한다고 밝혔다. 두 발표는 Opus 5.6 안전 분류기의 데이터 보존 요구에서 같은 원인을 공유한다.

## 배경

Anthropic은 12월 21일 Opus 5.6과 Sonnet 5.6을 출시했고, 같은 날 게시된 데이터 보존 기록은 12월 22일 적용 범위가 명확해지도록 업데이트됐다. Claude Free, Pro, Max, Ultra와 Claude Code를 포함한 소비자 요금제의 보존 방식은 달라지지 않는다. GitHub도 같은 날 두 모델의 Copilot 일반 제공을 발표했다.

## 근거

Anthropic에 따르면 Opus 5.6의 ZDR은 Claude Platform이나 Anthropic·파트너와 관계 있는 클라우드 플랫폼을 쓰는 기업 고객에게 제공된다. EFS(Enterprise Frontier Safeguards)는 고객이 데이터를 직접 암호화해 보관하고 자동 시스템이 남용을 감시하는 방식이다. Anthropic과 클라우드 제공자 직원 모두 입력과 출력에 접근할 수 없으며, 회사는 EFS를 권장하지만 Opus 5.6 이용에 필수는 아니라고 밝혔다.

셀프서브 고객에게 Opus 5.6은 데이터 보존 조건으로 제공된다. 데이터는 Anthropic 또는 클라우드 제공자가 30일 저장한 뒤 삭제되며 제한된 경우는 예외다. 계정 팀이 없는 기업도 검증 포털로 ZDR을 신청할 수 있다.

GitHub은 Opus 5.6이 Anthropic의 안전 분류기를 가동하기 위해 기본적으로 데이터 보존을 요구한다고 설명했다. ZDR을 쓰지 않으면 Anthropic이 입력과 출력을 포함한 데이터를 유해 사용 탐지용 안전 분류기 운영을 위해 보존하며, 이 데이터는 Anthropic 모델 학습에 쓰이지 않는다. Copilot에서 Opus 5.6은 Pro+, Max, Business, Enterprise 이용자에게 제공되고, Sonnet 5.6은 여기에 Pro 이용자가 더해진다.

GitHub은 ZDR에 등록된 적격 기업은 Opus 5.6에 평소 기본 활성화 정책이 적용되지만 다른 조직에서는 기본 비활성화된다고 밝혔다. 다른 조직의 관리자는 데이터 보존 안내를 검토하고 Copilot 설정에서 Opus 5.6 정책을 켜야 한다. ZDR을 원하면 GitHub 지원팀이 아닌 계정 팀에 문의해야 하고, 승인 뒤에도 Business·Enterprise 관리자가 정책을 활성화해야 한다. Superpower Daily도 같은 조건을 보도했다.

## 의미

Opus 5.6을 API로 쓰려는 개발자와 기업에는 데이터 보존 조건을 함께 받아들이는지가 새 결정이 된다는 뜻이다. 민감한 데이터를 다루는 조직은 30일 보존을 수용하거나 기업 ZDR·EFS 경로를 갖춰야 하며, 계정 팀이 없으면 별도 신청해야 한다. GitHub Copilot 관리자는 ZDR 자격이 없을 때 Opus 5.6을 자동으로 켤 수 없으므로 보존 안내를 검토하고 정책을 직접 켜야 한다.

## 한계와 반론

ZDR은 셀프서브 고객에게 기본 제공되지 않고 적격 기업 고객, 관계 있는 클라우드 플랫폼, 또는 별도 승인이 필요하다. GitHub은 Opus 5.6의 ZDR 자격 기준과 승인 기간을 제시하지 않았고, 승인 뒤에도 관리자가 활성화하기 전까지는 이용할 수 없다. Anthropic은 30일 뒤 삭제에 제한된 예외가 있다고만 밝혀 예외 범위의 넓이는 판단하기 어렵다.

## 아직 모르는 것

Opus 5.6 ZDR 신청의 세부 자격과 승인 기간은 확인되지 않았다. 제3자의 삭제 검증 절차도 공개되지 않았다. 다른 모델의 보존 조건 변화 여부도 이번 기록에서는 확인되지 않았다.

## 출처
- [Claude Opus 5.6 and data retention](https://claude.com/changelog/claude-opus-5-6-data-retention) — Anthropic, 2026-12-21
- [Claude Opus 5.6 and Claude Sonnet 5.6 in GitHub Copilot](https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/) — GitHub, 2026-12-21
- [GitHub adds new Claude models to Copilot with a data-retention requirement for Opus](https://superpowerdaily.com/posts/github-adds-new-claude-models-to-copilot-with-a-data-retention-requirement-for-opus) — Superpower Daily, 2026-12-21
