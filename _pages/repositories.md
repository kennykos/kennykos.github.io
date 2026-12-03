---
layout: page
title: Repositories
permalink: /repositories/
nav_exclude: false
weight: 3
---

## GitHub users

{% for user in site.data.repositories.github_users %}
- [{{ user }}](https://github.com/{{ user }})
{% endfor %}

## GitHub repositories

{% for repo in site.data.repositories.github_repos %}
### [{{ repo.name }}](https://github.com/{{ repo.name }})

{{ repo.contributions }}

{% endfor %}
