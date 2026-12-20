---
layout: section
lang: ja
key: archive
section: archive
permalink: /ai-news/ja/archive/
title: "アーカイブ"
---
{%- include ctx.html -%}
{%- assign groups = docs | group_by_exp: "d", "d.date | date: '%Y.%m'" -%}
{%- for g in groups %}
<section class="arch">
  <h2 class="label label--band">{{ g.name }}</h2>
  <ul class="rows">
  {%- for d in g.items -%}{% if d.category == 'human-slop' %}{% include slop-row.html d=d %}{% else %}{% include digest-row.html d=d %}{% endif %}{%- endfor %}
  </ul>
</section>
{%- endfor %}
