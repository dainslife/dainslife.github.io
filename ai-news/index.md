---
layout: section
lang: ko
key: news
section: news
permalink: /ai-news/
title: "AI 뉴스"
dek: "AI 모델, 가격, 코딩 에이전트 뉴스. 출처 링크 포함."
---
{%- include ctx.html -%}
<ul class="rows">
{%- for d in digests -%}{% include digest-row.html d=d %}{%- endfor %}
</ul>
