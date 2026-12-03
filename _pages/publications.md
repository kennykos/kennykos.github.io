---
layout: page
permalink: /publications/
title: Publications
# separate year lists for articles and preprints
article_years: [2026, 2024, 2023]
preprint_years: [2026]
nav_exclude: false
weight: 1
description: An up-to-date list is available on <a href="https://scholar.google.com/citations?user=Lmwd5akAAAAJ&hl=en" target="_blank">Google Scholar</a>.
---

{{ page.description }}

<h2>Conference & Journal Articles</h2>
{%- for y in page.article_years %}
  <h3>{{ y }}</h3>
  {% bibliography -f papers -q @*[year={{y}} && type!=preprint]* %}
{% endfor %}

<h2>Preprints</h2>
{%- for y in page.preprint_years %}
  <h3>{{ y }}</h3>
  {% bibliography -f papers -q @*[year={{y}} && type=preprint]* %}
{% endfor %}
