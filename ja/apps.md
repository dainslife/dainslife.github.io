---
layout: section
lang: ja
key: apps
section: apps
permalink: /ja/apps/
title: "作っているもの"
dek: "公開リポジトリで、実際のリリースがあるものだけを載せています。"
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
