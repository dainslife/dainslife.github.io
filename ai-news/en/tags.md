---
layout: section
lang: en
key: tags
section: tags
permalink: /ai-news/en/tags/
title: "Tags"
---
{%- include ctx.html -%}
<ul class="taggrid">
{%- for tg in tagdata %}
  {%- assign n = 0 -%}{%- for d in stories -%}{%- assign tl = ptags[d.path] -%}{%- if tl contains tg[0] or d.tags contains tg[0] -%}{%- assign n = n | plus: 1 -%}{%- endif -%}{%- endfor %}
  <li><a href="{{ t.tag_base | append: tg[0] | append: '/' | relative_url }}">{{ tg[1].label }}</a><span>{{ n }}</span></li>
{%- endfor %}
</ul>
