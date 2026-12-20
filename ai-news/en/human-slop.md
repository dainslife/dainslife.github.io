---
layout: section
lang: en
key: slop
section: slop
permalink: /ai-news/en/human-slop/
title: "Human-Slop"
dek: "A person sets the topic and the position; AI writes the sentences."
---
{%- include ctx.html -%}
<ul class="rows">
{%- for d in slops -%}{% include slop-row.html d=d %}{%- endfor %}
</ul>
