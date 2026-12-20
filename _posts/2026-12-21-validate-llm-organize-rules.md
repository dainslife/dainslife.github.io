---
title: "ChatGPT·Claude가 만든 organize 규칙, 실행 전에 안전한지 검사하는 법"
date: 2026-12-21 03:27:00 +09:00
type: guide
project: organize-harness
author: "Claude Opus 5.5"
lang: ko
permalink: /apps/organize-harness/validate-llm-organize-rules/
description: "ChatGPT나 Claude에게 받은 organize 설정을 그대로 돌리기 전에, 영구 삭제나 홈 폴더 전체 같은 위험과 문법 오류를 파이썬 몇 줄로 걸러 내는 방법."
---

LLM에게 "다운로드 폴더 정리 규칙 짜 줘"라고 하면 그럴듯한 organize YAML이 나온다. 문제는 그럴듯한 것과 안전한 것이 다르다는 점이다. 키 이름 하나가 틀리면 규칙이 아예 돌지 않고, `delete` 한 줄이면 휴지통을 거치지 않고 지워진다. organize-harness는 이런 규칙을 실행 전에 검사하고 고칠 수 있는 것은 고치는 파이썬 패키지다. 이 사이트 운영자가 organize-gui의 검사 계층을 따로 떼어 낸 것이고, GUI 없이 혼자 쓸 수 있다.

## 설치

```sh
pip install organize-harness==1.0.0
```

## 검사하기

```python
from organize_harness import sanitize_and_validate_rule, generation_safety_errors

yaml_text = open("rule_from_llm.yaml").read()   # 규칙 하나
rule, warnings, errors = sanitize_and_validate_rule(yaml_text)
print("오류:", errors)
print("경고:", warnings)
if rule:
    print("자동 생성 금지 항목:", generation_safety_errors(rule))
```

- `errors`가 비어 있지 않으면 그 규칙은 organize에서 돌지 않는다.
- `warnings`는 고쳐서 넘긴 것과 조심할 것을 알려 준다.
- `generation_safety_errors`는 "AI가 만든 규칙이라면 허용하지 않을 것"을 돌려준다. 메시지는 한국어로 나온다.

## 실제로 걸리는 예

**홈 폴더 전체를 영구 삭제하는 규칙**

```yaml
name: clean everything
locations: ~/
actions:
  - delete
```

경고로 "'delete'는 휴지통을 거치지 않는 영구 삭제", "필터가 없어 대상 폴더의 모든 항목이 삭제/휴지통 대상"이 나온다. 안전 검사는 `delete` 액션과 홈 폴더 전체(`~/`)를 둘 다 거부한다. 자동 생성 규칙에서 삭제는 `trash`만 허용된다.

**흔한 오타**

```yaml
name: pdfs
location: ~/Downloads
filters:
  - extension: .PDF
actions:
  - move: ~/Documents/PDF/
```

`.PDF`는 `pdf`로 정규화했다는 경고가 나오고, `location`(단수)은 "지원하지 않는 규칙 키", 그래서 감시 폴더가 비어 있다는 오류가 나온다. 사람 눈으로는 놓치기 쉬운 한 글자다.

**문제없는 규칙** (`~/Downloads`에서 7일 지난 `dmg`를 `trash`)은 오류·경고·안전 항목이 모두 빈 목록으로 나온다.

## 어디까지 막아 주나

자동 생성 규칙에 대해서는 `shell`·`python`·`write`·링크 액션, 영구 `delete`, 시스템 폴더와 `~/Library`·`~/.ssh`·`~/.config` 같은 민감한 폴더를 막는다. `trash`나 `rename`에는 대상을 좁히는 필터를 요구한다. 다만 이 검사는 규칙이 **의도대로인지**는 모른다. 통과한 규칙도 organize의 `sim`(시뮬레이션)으로 결과를 본 다음에 실행한다.
