---
layout: section
lang: ko
key: news
section: news
permalink: /ai-news/
title: "AI 뉴스"
---
{%- include ctx.html -%}
<ul class="rows">
{%- for d in stories -%}{% include story-row.html d=d %}{%- endfor %}
</ul>
