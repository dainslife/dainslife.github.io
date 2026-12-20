---
layout: section
lang: ko
key: slop
section: slop
permalink: /ai-news/human-slop/
title: "휴먼-슬롭"
dek: "주제와 입장은 사람이 정하고, 문장은 AI가 씁니다."
---
{%- include ctx.html -%}
<ul class="rows">
{%- for d in slops -%}{% include slop-row.html d=d %}{%- endfor %}
</ul>
