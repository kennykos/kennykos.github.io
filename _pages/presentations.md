---
layout: page
permalink: /presentations/
title: Presentations
years: [2026, 2025]
nav_exclude: false
weight: 2
---

<h2>Conference Talks</h2>
{%- for y in page.years %}
  <h3>{{y}}</h3>
  {% bibliography -f presentations -q @*[year={{y}}]* %}
{% endfor %}
