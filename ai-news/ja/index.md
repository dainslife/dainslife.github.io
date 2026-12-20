---
layout: section
lang: ja
key: news
section: news
permalink: /ai-news/ja/
title: "AIニュース"
---
{%- include ctx.html -%}
<ul class="rows">
{%- for d in digests -%}{% include digest-row.html d=d %}{%- endfor %}
</ul>
