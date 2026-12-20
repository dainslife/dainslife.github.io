---
layout: section
lang: ko
key: archive
section: archive
permalink: /ai-news/archive/
title: "아카이브"
---
{%- include ctx.html -%}
{%- assign groups = digests | group_by_exp: "d", "d.date | date: '%Y.%m'" -%}
{%- for g in groups %}
<section class="arch">
  <h2 class="label label--band">{{ g.name }}</h2>
  <ul class="rows">
  {%- for d in g.items -%}{% include digest-row.html d=d %}{%- endfor %}
  </ul>
</section>
{%- endfor %}
