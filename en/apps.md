---
layout: section
lang: en
key: apps
section: apps
permalink: /en/apps/
title: "Things I make"
dek: "Only public repositories with a real release are listed."
---
{%- include ctx.html -%}
<ul class="applist">
{%- for a in make %}
  <li>
    <div class="app-head"><h2 class="app-name"><a href="{{ a.url }}">{{ a.name }}</a></h2><span class="ver">{{ a.version }}</span></div>
    <p class="app-blurb">{{ a.blurb }}</p>
    {% if a.note %}<p class="fine">{{ a.note }}</p>{% endif %}
    {% if a.install %}<p class="install"><span>{{ t.apps_install }}</span><code>{{ a.install }}</code></p>{% endif %}
  </li>
{%- endfor %}
</ul>
