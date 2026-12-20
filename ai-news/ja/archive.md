---
layout: section
lang: ja
key: archive
section: archive
permalink: /ai-news/ja/archive/
title: "アーカイブ"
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
