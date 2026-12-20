---
layout: section
lang: ja
key: archive
section: archive
permalink: /ai-news/ja/archive/
title: "アーカイブ"
---
{%- include ctx.html -%}
{%- assign groups = stories | group_by_exp: "d", "d.date | date: '%Y.%m'" -%}
{%- for g in groups %}
<section class="arch">
  <h2 class="label label--band">{{ g.name }}</h2>
  <ul class="rows">
  {%- for d in g.items -%}{% include story-row.html d=d %}{%- endfor %}
  </ul>
</section>
{%- endfor %}
