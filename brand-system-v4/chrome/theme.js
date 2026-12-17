/* Shared theme: read before first paint; animate only explicit changes. */
(function () {
  'use strict';
  var root = document.documentElement, key = 'finna-theme', current = 'dark', active = null;
  try { var saved = localStorage.getItem(key); if (saved === 'light' || saved === 'dark') current = saved; } catch (_) {}
  if (/[?&]capture\b/.test(location.search)) { var mode = /[?&]mode=(light|dark)/.exec(location.search); if (mode) current = mode[1]; }
  function apply(mode) { current = mode; root.setAttribute('data-theme', mode); root.setAttribute('data-mode', mode); root.style.colorScheme = mode; }
  apply(current);
  var requested = current, serial = 0, debug = /[?&]theme-debug\b/.test(location.search);
  function set(mode) {
    if (mode !== 'light' && mode !== 'dark') return Promise.resolve();
    if (mode === requested) return Promise.resolve();
    requested = mode; var ticket = ++serial;
    if (active) active.skipTransition();
    try { localStorage.setItem(key, mode); } catch (_) {}
    function update() {
      if (ticket !== serial) return;
      var pending = [], started = performance.now();
      root.setAttribute('data-theme-changing', '');
      apply(mode);
      window.dispatchEvent(new CustomEvent('finna:themechange', { detail: { mode: mode, waitUntil: function (p) { pending.push(Promise.resolve(p)); } } }));
      return Promise.all(pending).then(function () { if (debug) root.setAttribute('data-theme-update-ms', (performance.now() - started).toFixed(1)); });
    }
    function done() { if (ticket === serial) root.removeAttribute('data-theme-changing'); }
    // A root snapshot includes the scrollbar on systems that reserve a gutter.
    var hasGutter = window.innerWidth > root.clientWidth + 1;
    if (hasGutter || !document.startViewTransition || matchMedia('(prefers-reduced-motion: reduce)').matches) return Promise.resolve(update()).finally(done);
    active = document.startViewTransition(update);
    var transition = active;
    // A rapid second switch or resize can skip the animation before it is ready.
    transition.ready.catch(function () {});
    return transition.finished.catch(function () {}).finally(function () { if (active === transition) active = null; done(); });
  }
  window.FinnaTheme = { set: set, get: function () { return current; } };
  window.addEventListener('storage', function (event) { if (event.key === key) set(event.newValue === 'light' ? 'light' : 'dark'); });
})();
