---
layout: section
lang: ko
key: tags
section: tags
permalink: /ai-news/tags/
title: "태그"
---
{%- include ctx.html -%}
<ul class="taggrid">
{%- for tg in tagdata %}
  <li><a href="{{ t.tag_base | append: tg[0] | append: '/' | relative_url }}">{{ tg[1].label }}</a><span>{{ tg[1].count }}</span></li>
{%- endfor %}
</ul>
