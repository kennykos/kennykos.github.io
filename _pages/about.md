---
layout: page
title: Gabriel Kosmacher
permalink: /
nav_exclude: false
weight: 0
nav_title: Home
---

<div class="homepage-profile">
  <img src="{{ '/assets/img/profile_ipod.jpg' | relative_url }}" width="240" alt="Gabriel Kosmacher">
  <nav class="homepage-links" aria-label="Profile links">
    <a href="mailto:gkosmacher01@gmail.com">Email</a>
    <a href="https://github.com/kennykos">GitHub</a>
    <a href="https://scholar.google.com/citations?user=Lmwd5akAAAAJ">Google Scholar</a>
    <a href="https://orcid.org/0000-0002-6368-0563">ORCID</a>
    <a href="https://www.linkedin.com/in/gabriel-kosmacher-9b2ba7148/">LinkedIn</a>
  </nav>
</div>

Hi! 👋 
I am a PhD student in the [CSEM program](https://oden.utexas.edu/academics/phd-program/) at the [Oden Institute for Computational Engineering &amp; Sciences](https://oden.utexas.edu/) where I am advised by George Biros in the [Parallel Algorithms for Data Science and Simulation Group](https://oden.utexas.edu/research/centers-and-groups/parallel-algorithms-for-data-analysis-and-simulation-group/). 

My graduate work investigates methods that *quickly* and *accurately* approximate information as it radiates from a source.
These methods are used to solve *N-body* problems with algebraically decaying kernels in *linear* or *log-linear* time.
Such N-body problems are prevalent in mathematical physics---e.g., electrostatics, molecular dynamics, potential theory.
My group applies these methods to the Nyström discretization of the Stokes boundary integral equation for [blood capsule simulation](https://arxiv.org/abs/2310.13908),
and I specialize in designing and implementing performance portable algorithms (i.e., efficiently executable on CPUs and GPUs from different vendors) for such applications.

{% if site.data.quotes.size > 0 %}
{% assign initial_quote = site.data.quotes | sample %}
<div class="quote-box">
  <button type="button" hidden aria-controls="homepage-quotes" aria-label="Refresh quote" title="Refresh quote"><span aria-hidden="true">↻</span></button>
  <div id="homepage-quotes" aria-live="polite" aria-atomic="true">
    {% for quote in site.data.quotes %}
    <blockquote{% unless quote == initial_quote %} hidden{% endunless %}>
      <p>{{ quote.content | escape | newline_to_br }}</p>
      <footer>{{ quote.author | escape }}{% if quote.source %}, <cite>{{ quote.source | escape }}</cite>{% endif %}</footer>
    </blockquote>
    {% endfor %}
  </div>
</div>
<script src="{{ '/assets/js/quotes.js' | relative_url }}" defer></script>
{% endif %}

{% include theme-bar.html %}
