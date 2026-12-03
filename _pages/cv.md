---
layout: page
title: CV
permalink: /cv/
nav_exclude: false
weight: 4
full_width: true
---

<p><a href="{{ '/assets/cv/main.pdf' | relative_url }}" download="Gabriel-Kosmacher-CV.pdf">Download CV (PDF)</a></p>

Gabriel Kosmacher · PhD Student, The University of Texas at Austin<br>
[gkosmacher@utexas.edu](mailto:gkosmacher@utexas.edu) · [github.com/kennykos](https://github.com/kennykos)

## Education

<table class="cv-table" aria-label="Education">
{% for item in site.data.education %}
<tr><th scope="row">{{ item.start-year }} – {{ item.end-year }}</th>
<td><strong>{{ item.degree | escape }}</strong><br>{{ item.location | escape }}
{% if item.advisor %}<br>Advisor: {{ item.advisor | escape }}{% endif %}</td></tr>
{% endfor %}
</table>

## Research Experience

<table class="cv-table" aria-label="Research experience">
{% for item in site.data.research %}
<tr><th scope="row">{{ item.start-year }} – {{ item.end-year }}</th>
<td>{{ item.title }} – <strong>{{ item.description | escape }}</strong><br>
{{ item.advisor | markdownify | remove: '<p>' | remove: '</p>' }}<br>{{ item.institution | escape }}</td></tr>
{% endfor %}
</table>

## Awards

<table class="cv-table" aria-label="Awards">
{% for item in site.data.awards %}
<tr><th scope="row">{{ item.year }}</th>
<td>{{ item.issuer }} {{ item.name }}{% if item.result %}, <em>{{ item.result }}</em>{% endif %}</td></tr>
{% endfor %}
</table>

## Professional Activity

### Undergraduate Mentees

<table class="cv-table" aria-label="Undergraduate mentees">
{% for item in site.data.students.Undergraduates %}
<tr><th scope="row">{{ item.start-year }} – {{ item.end-year }}</th>
<td><strong>{{ item.name }}</strong> ({{ item.school }})<br>{{ item.description | escape | replace: '$k$', '<i>k</i>' }}</td></tr>
{% endfor %}
</table>

### Seminar Organization

<table class="cv-table" aria-label="Seminar organization">
{% for item in site.data.seminars %}
<tr><th scope="row">{{ item.start-year }} – {{ item.end-year }}</th>
<td><strong>{{ item.name }}</strong> ({{ item.place }})<br>
Co-organized with {{ item.coorganizers }}<br>{{ item.description }}</td></tr>
{% endfor %}
</table>

## Software

<table class="cv-table" aria-label="Software contributions">
{% for repo in site.data.repositories.github_repos %}
<tr><th scope="row"><a href="https://github.com/{{ repo.name }}">{{ repo.name | replace: '/', '/<wbr>' }}</a></th>
<td>{{ repo.contributions | markdownify }}</td></tr>
{% endfor %}
</table>

## Publications

An up-to-date list is available on [Google Scholar](https://scholar.google.com/citations?user=Lmwd5akAAAAJ&hl=en).

### Refereed Conference & Journal Articles

{% bibliography -f papers -q @*[type!=preprint] %}

### Preprints

{% bibliography -f papers -q @*[type=preprint] %}

## Talks

{% bibliography -f presentations -q @*[keywords=talk] %}
