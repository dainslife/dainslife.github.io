---
layout: section
lang: ja
key: slop
section: slop
permalink: /ai-news/ja/human-slop/
title: "ヒューマン・スロップ"
dek: "テーマと立場は人が決め、文章はAIが書きます。"
---
{%- include ctx.html -%}
<ul class="rows">
{%- for d in slops -%}{% include slop-row.html d=d %}{%- endfor %}
</ul>
