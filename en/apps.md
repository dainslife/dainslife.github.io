---
layout: section
lang: en
key: apps
section: apps
permalink: /en/apps/
title: "Things I make"
---
{%- include ctx.html -%}
<ul class="applist">
{%- for a in make %}
  <li>
    <div class="app-head">{%- assign app_page = a.name | downcase | prepend: t.apps | append: "/" %}
    <h2 class="app-name"><a href="{{ app_page | relative_url }}">{{ a.name }}</a></h2><span class="ver">{{ a.version }}</span></div>
    <p class="app-blurb">{{ a.blurb }}</p>
    {% if a.note %}<p class="fine">{{ a.note }}</p>{% endif %}
    {% if a.install %}<p class="install"><span>{{ t.apps_install }}</span><code>{{ a.install }}</code></p>{% endif %}
    {%- assign gs = guides | where: "project", a.name -%}
    {%- if gs.size > 0 %}
    <ul class="guides">{% for g in gs %}<li><span class="kicker kicker--plain">{{ t.k_guide }}</span><a href="{{ g.url | relative_url }}">{{ g.title }}</a></li>{% endfor %}</ul>
    {%- endif %}
  </li>
{%- endfor %}
</ul>
