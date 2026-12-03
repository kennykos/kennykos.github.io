---
layout: page
title: Projects
permalink: /projects/
---

{% assign projects = site.projects | sort: "importance" %}
{% for project in projects %}
{% if project.category %}
### [{{ project.title }}]({{ project.redirect | default: project.url | relative_url }})

{{ project.description }}
{% endif %}
{% endfor %}
