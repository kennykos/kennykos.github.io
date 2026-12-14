(function () {
  'use strict';

  // Pages with specialized head scripts or comment embeds need a fresh document.
  function requiresFullLoad(doc) {
    return !!doc.querySelector('meta[http-equiv="refresh" i], head script[src*="mathjax" i], head script[src*="distillpub"], #disqus_thread, script[src*="giscus.app"]') ||
      Array.from(doc.body.querySelectorAll('script')).some(function (script) {
        return !script.src || !new URL(script.src, doc.baseURI).pathname.endsWith('/assets/js/quotes.js');
      });
  }

  function keepBackgroundForNavigation() {
    try { sessionStorage.setItem('keep-site-background', '1'); } catch (error) { /* Storage may be unavailable. */ }
  }

  if (requiresFullLoad(document)) {
    document.addEventListener('click', function (event) {
      var link = event.target.closest('a[href]');
      if (!link || event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey || link.hasAttribute('download') || (link.target && link.target !== '_self')) return;
      var url = new URL(link.href, location.href);
      if (url.origin === location.origin && /^https?:$/.test(url.protocol) && !/\.[a-z0-9]+$/i.test(url.pathname) && (url.pathname !== location.pathname || url.search !== location.search)) keepBackgroundForNavigation();
    });
    return;
  }

  var pending;
  var navigating = false;
  history.scrollRestoration = 'manual';

  function saveScroll() {
    if (!navigating) {
      history.replaceState(Object.assign({}, history.state, { scrollX: scrollX, scrollY: scrollY }), '');
    }
  }

  function navigate(url, popState) {
    if (pending) pending.abort();
    var controller = new AbortController();
    pending = controller;
    navigating = true;
    fetch(url.href, { signal: controller.signal, headers: { Accept: 'text/html' } })
      .then(function (response) {
        if (!response.ok || response.redirected || !(response.headers.get('content-type') || '').includes('text/html')) throw new Error('Full navigation required');
        return response.text();
      })
      .then(function (html) {
        var next = new DOMParser().parseFromString(html, 'text/html');
        if (requiresFullLoad(next)) throw new Error('Full navigation required');
        if (!popState) history.pushState({}, '', url.href);
        document.title = next.title;
        ['meta[name="description"]', 'link[rel="canonical"]'].forEach(function (selector) {
          var oldElement = document.head.querySelector(selector);
          var newElement = next.head.querySelector(selector);
          if (oldElement && newElement) oldElement.replaceWith(document.importNode(newElement, true));
        });
        document.body.className = next.body.className;
        document.body.replaceChildren.apply(document.body, Array.from(next.body.childNodes, function (node) {
          return document.importNode(node, true);
        }));
        document.body.querySelectorAll('script[src$="/assets/js/quotes.js"]').forEach(function (script) {
          var fresh = document.createElement('script');
          fresh.src = script.src;
          script.replaceWith(fresh);
        });
        if (popState) {
          window.scrollTo(popState.scrollX || 0, popState.scrollY || 0);
        } else if (url.hash) {
          var target = document.getElementById(decodeURIComponent(url.hash.slice(1)));
          if (target) target.scrollIntoView();
          else window.scrollTo(0, 0);
        } else {
          window.scrollTo(0, 0);
        }
        navigating = false;
        saveScroll();
      })
      .catch(function (error) {
        if (error.name !== 'AbortError') {
          keepBackgroundForNavigation();
          if (popState) window.location.reload();
          else window.location.href = url.href;
        }
      });
  }

  document.addEventListener('click', function (event) {
    var link = event.target.closest('a[href]');
    if (!link || event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey || link.hasAttribute('download') || (link.target && link.target !== '_self')) return;
    var url = new URL(link.href, location.href);
    if (url.origin !== location.origin || !/^https?:$/.test(url.protocol) || /\.[a-z0-9]+$/i.test(url.pathname) || (url.pathname === location.pathname && url.search === location.search)) return;
    event.preventDefault();
    saveScroll();
    navigate(url, null);
  });

  window.addEventListener('scroll', saveScroll, { passive: true });
  window.addEventListener('popstate', function (event) {
    navigate(new URL(location.href), event.state || {});
  });
  saveScroll();
}());
