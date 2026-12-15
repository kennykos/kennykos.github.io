(function () {
  'use strict';
  var state = window.siteBackground;
  if (!state) return;

  function sync() {
    document.querySelectorAll('[data-translucent-toggle]').forEach(function (button) {
      var translucent = document.documentElement.classList.contains('content-translucent');
      button.setAttribute('aria-pressed', String(translucent));
      button.textContent = translucent ? 'Opaque background' : 'Translucent background';
    });
    document.querySelectorAll('[data-theme-choice]').forEach(function (button) {
      button.setAttribute('aria-pressed', String(button.getAttribute('data-theme-choice') === state.selected));
    });
  }

  document.addEventListener('click', function (event) {
    var toggle = event.target.closest('[data-translucent-toggle]');
    if (toggle) {
      var enabled = document.documentElement.classList.toggle('content-translucent');
      try { localStorage.setItem('site-content-translucent', enabled ? '1' : '0'); } catch (error) { /* The choice still applies to this page. */ }
      sync();
      return;
    }
    var button = event.target.closest('[data-theme-choice]');
    if (!button) return;
    var choice = button.getAttribute('data-theme-choice');
    if (state.images.indexOf(choice) === -1) return;
    state.selected = choice;
    try {
      localStorage.setItem('site-background-choice', choice);
    } catch (error) { /* The choice still applies to this page. */ }
    document.documentElement.style.backgroundImage = 'url(' + JSON.stringify(choice) + ')';
    sync();
  });

  sync();
  new MutationObserver(sync).observe(document.body, { childList: true });
}());
