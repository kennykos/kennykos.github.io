---
layout: page
title: Sublinear Homesick Blues
pagination:
  enabled: true
---

<ul>
{% for post in paginator.posts %}
  <li><a href="{{ post.url | relative_url }}">{{ post.title }}</a> · {{ post.date | date: "%B %-d, %Y" }}</li>
{% endfor %}
</ul>
<p>
  {% if paginator.previous_page %}<a href="{{ paginator.previous_page_path | relative_url }}">Newer posts</a>{% endif %}
  {% if paginator.next_page %}<a href="{{ paginator.next_page_path | relative_url }}">Older posts</a>{% endif %}
</p>
