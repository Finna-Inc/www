/* ══ FINNA ESTATE NAV ═══════════════════════════════════════════════════════════════
   Builds the top bar on every page from ONE table, so the estate cannot drift into
   five slightly-different navigations.

   In the page — three lines, identical everywhere except the two attributes:

       <link rel="stylesheet" href="../chrome/nav.css">
       <nav class="fn-bar" data-nav="landing" data-root=".."></nav>
       <script src="../chrome/nav.js"></script>

   data-nav    the key in PAGES below — also decides which entry lights up
   data-root   relative path to design/; omit on pages already at the root

   ADDING A PAGE IS ONE ENTRY HERE. Order in the table is order in the bar.

   Any page carrying numbered sections (<section class="chp" id="s1">…) also gets a
   chapter rail, built from its own DOM — nothing to maintain, and it cannot fall out
   of step with the document.
   ═══════════════════════════════════════════════════════════════════════════════════ */
(function () {
  'use strict';

  /* href is relative to design/. Every item is an ordinary item: one colour, one weight,
     one spacing. Only the page you are on is marked (Rose, 7 Sep). */
  var PAGES = [
    /* One current Brand System at a permanent URL; versioned bookmarks redirect here. */
    { key: 'brand2',  label: 'Brand system', href: 'brand/index.html' },


    /* the Instruction Wizard — the step-by-step builder for a Claude project-instruction
       base. isBeta paints the green chip; drop it when the page leaves beta. */


    /* the landing page carries its own site nav, so the navigation bar is NOT rendered on it —
       this entry is the door in, and never lights up. Same call the Upteko estate made.
       It sits beside Mock-ups (Rose, 6 Sep) — it moved up one when the Logo 2.0 item was
       withdrawn on 8 Sep. That page is still on disk and the Lab's bench 11 is where the
       candidate mark is worked on; only the door out of the bar is gone. */

    /* "Live app" now opens the platform being built (Rose, 25 Sep 2026: leave the item alone,
       shift its link to the platform work). It was app.finnafamilyoffice.com. */
    { key: 'app',     label: 'Live app',     href: 'https://finna-inc.github.io/finna-family-office-app/', external: true }
  ];

  var bar = document.querySelector('.fn-bar');
  if (!bar) return;
  var EXTERNAL = /*icon:external*/'<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" data-icon="external"><path d="M7 7h10v10"/><path d="M7 17 17 7"/></svg>'/*/icon*/;
  var here = bar.getAttribute('data-nav') || '';
  var brandGuide = here === 'brand2';
  var root = bar.getAttribute('data-root');
  root = root ? root.replace(/\/$/, '') + '/' : '';

  function el(t, cls, txt) {
    var e = document.createElement(t);
    if (cls) e.className = cls;
    if (txt) e.textContent = txt;
    return e;
  }

  /* ── brand, always the door home ── */
  var brand = el('a', 'fn-brand');
  /* HOME IS THE BRAND SYSTEM (Rose, 10 Sep 2026). The portal page is retired — the
     navigation bar is the way around the estate, so the mark opens the document. */
  brand.href = root + 'brand/index.html';
  brand.setAttribute('aria-label', 'Finna R&D — home');   /* the mark carries no text */
  /* the ring mark — four rings about one shared centre, r 16.5 at ±7 in a 128 box, wall 1.5,
     the shape all four share filled. Drawn in brand/logo-source.html; the F and the dot were
     retired on 6 Sep 2026. */
  brand.innerHTML =
    '<svg viewBox="38.75 38.75 50.5 50.5" fill="none" aria-hidden="true">' +
      '<circle cx="57" cy="57" r="16.5" stroke="currentColor" stroke-width="1.5"/>' +
      '<circle cx="71" cy="57" r="16.5" stroke="currentColor" stroke-width="1.5"/>' +
      '<circle cx="71" cy="71" r="16.5" stroke="currentColor" stroke-width="1.5"/>' +
      '<circle cx="57" cy="71" r="16.5" stroke="currentColor" stroke-width="1.5"/>' +
      '<path d="M64 56.06 A16.5 16.5 0 0 1 71.94 64 A16.5 16.5 0 0 1 64 71.94 ' +
        'A16.5 16.5 0 0 1 56.06 64 A16.5 16.5 0 0 1 64 56.06 Z" fill="currentColor"/>' +
    '</svg>';
  if (here === 'brand2' || here === 'home') { brand.setAttribute('aria-current', 'page'); brand.removeAttribute('href'); }
  bar.appendChild(brand);

  /* ── the pages ── */
  var links = el('div', 'fn-links');
  var miscKeys = ['brand', 'lab', 'wizard', 'mock'];
  var miscButton = el('button', 'fn-misc-toggle', 'Misc');
  miscButton.type = 'button';
  miscButton.setAttribute('aria-expanded', 'false');
  miscButton.setAttribute('aria-controls', 'fn-misc-panel');
  if (miscKeys.indexOf(here) !== -1) miscButton.classList.add('is-current');
  var miscPanel = el('div', 'fn-misc-panel');
  miscPanel.id = 'fn-misc-panel';
  miscPanel.hidden = true;
  function closeMisc() {
    miscPanel.hidden = true;
    miscButton.setAttribute('aria-expanded', 'false');
  }
  miscButton.addEventListener('click', function () {
    var opening = miscPanel.hidden;
    miscPanel.hidden = !opening;
    miscButton.setAttribute('aria-expanded', String(opening));
    if (opening) {
      var bounds = miscButton.getBoundingClientRect(), barBounds = bar.getBoundingClientRect();
      miscPanel.style.left = Math.max(0, Math.min(bounds.left - barBounds.left, barBounds.width - miscPanel.offsetWidth)) + 'px';
    }
  });
  miscButton.addEventListener('keydown', function (event) {
    if (event.key === 'Tab' && !event.shiftKey && !miscPanel.hidden) {
      event.preventDefault(); miscPanel.querySelector('a').focus();
    }
  });
  miscPanel.addEventListener('keydown', function (event) {
    var items = miscPanel.querySelectorAll('a');
    if (event.key !== 'Tab') return;
    if (event.shiftKey && event.target === items[0]) {
      event.preventDefault(); miscButton.focus();
    } else if (!event.shiftKey && event.target === items[items.length - 1]) {
      event.preventDefault(); closeMisc(); miscButton.nextElementSibling.focus();
    }
  });
  document.addEventListener('click', function (event) {
    if (!miscPanel.contains(event.target) && !miscButton.contains(event.target)) closeMisc();
  });
  document.addEventListener('keydown', function (event) {
    if (event.key === 'Escape' && !miscPanel.hidden) { closeMisc(); miscButton.focus(); }
  });
  bar.addEventListener('focusout', function (event) {
    if (!bar.contains(event.relatedTarget)) closeMisc();
  });
  links.addEventListener('scroll', closeMisc);
  window.addEventListener('resize', closeMisc);
  PAGES.forEach(function (p) {
    if (brandGuide && p.key !== 'brand2' && p.key !== 'app') return;
    var a = el('a', '', p.label);
    a.href = p.external ? p.href : root + p.href;
    a.dataset.page = p.key;
    if (p.key === 'brand2') { a.classList.add('fn-versioned'); a.appendChild(el('span', 'fn-revision', '')); }
    if (p.external) {
      a.target = '_blank'; a.rel = 'noopener';
      a.insertAdjacentHTML('beforeend', EXTERNAL);           /* drawn, never typed */
      a.setAttribute('aria-label', p.label + ' (opens in a new tab)');
    }
    if (p.isBeta) a.insertAdjacentHTML('beforeend', '<span class="fn-beta">Beta</span>');
    if (p.key === here) a.setAttribute('aria-current', 'page');
    if (miscKeys.indexOf(p.key) !== -1) {
      if (!miscButton.parentNode) links.appendChild(miscButton);
      miscPanel.appendChild(a);
    } else links.appendChild(a);
  });
  bar.appendChild(links);
  if (!brandGuide) bar.appendChild(miscPanel);
  // Version and revision are generated from the brand system's source metadata.
  var brandLink = links.querySelector('a');
  function setRevision(meta) {
    if (typeof meta.version !== 'string' || !Number.isInteger(meta.revision)) return;
    var chip = brandLink.querySelector('.fn-revision');
    chip.replaceChildren(el('span', 'fn-version-number', 'v' + meta.version), ' · REV ' + meta.revision);
  }
  if (bar.dataset.brandVersion) {
    setRevision({version: bar.dataset.brandVersion, revision: Number(bar.dataset.brandRevision)});
  } else {
    fetch(root + 'brand-v3/version.json').then(function (response) {
      if (!response.ok) throw new Error('Brand metadata unavailable');
      return response.json();
    }).then(setRevision).catch(function () { /* The navigation link remains usable without metadata. */ });
  }



  var slot = el('div', 'fn-slot');
  bar.appendChild(slot);

  /* the bar is fixed, so give back the height it covers */
  var spacer = el('div', 'fn-spacer');
  bar.parentNode.insertBefore(spacer, bar.nextSibling);

  /* ── theme, for pages that opt in with <body data-theme-switch> ──
     Three states as a viewer actually has them: no choice at all (follow the machine),
     light, dark. A page must not change under someone without them asking, so an explicit
     choice is remembered; until then the machine decides and we keep listening to it. */
  if (document.body.hasAttribute('data-theme-switch')) {
    var KEY = 'finna-theme', root = document.documentElement;
    /* the two glyphs are the brand's line cut (source.py ICONS → brand/icons.json), placed
       here by build/icons.py — edit the roster, not these strings */
    var SUN = /*icon:sun*/'<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" data-icon="sun"><circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/></svg>'/*/icon*/;
    var MOON = /*icon:moon*/'<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" data-icon="moon"><path d="M20.985 12.486a9 9 0 1 1-9.473-9.472c.405-.022.617.46.402.803a6 6 0 0 0 8.268 8.268c.344-.215.825-.004.803.401"/></svg>'/*/icon*/;

    var wrap = el('div', 'fn-theme');
    wrap.setAttribute('role', 'group');
    wrap.setAttribute('aria-label', 'Theme');
    var mq = matchMedia('(prefers-color-scheme: dark)');
    var cells = [['light', SUN], ['dark', MOON]].map(function (pair) {
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.dataset.theme = pair[0];
      btn.innerHTML = pair[1];
      wrap.appendChild(btn);
      return btn;
    });
    slot.appendChild(wrap);

    function paint(v) {
      /* the page always carries data-theme, so the stylesheet has ONE switch to read.
         A saved choice wins; otherwise the machine's setting is written here but never
         stored, so we keep following the machine until someone actually chooses. */
      /* DARK ON ARRIVAL (Rose, 10 Sep 2026). The estate opens dark whatever the machine
         is set to — it is a dark document and the first frame should say so. A viewer's
         own choice still wins and is still remembered; only the no-choice case changed,
         from following the machine to simply being dark. */
      var showing = (v === 'light' || v === 'dark') ? v : 'dark';
      if (!window.FinnaTheme) { root.setAttribute('data-theme', showing); root.setAttribute('data-mode', showing); }
      cells.forEach(function (b) {
        var on = b.dataset.theme === showing;
        b.setAttribute('aria-pressed', on ? 'true' : 'false');
        b.setAttribute('aria-label', on
          ? (b.dataset.theme === 'light' ? 'Paper, currently showing' : 'Dark, currently showing')
          : (b.dataset.theme === 'light' ? 'Switch to paper' : 'Switch to dark'));
      });
    }
    var saved = null; try { saved = localStorage.getItem(KEY); } catch (e) {}
    paint(window.FinnaTheme ? window.FinnaTheme.get() : saved);
    window.addEventListener('finna:themechange', function (event) { paint(event.detail.mode); });
    cells.forEach(function (b) {
      b.addEventListener('click', function () {
        if (window.FinnaTheme) window.FinnaTheme.set(b.dataset.theme);
        else { paint(b.dataset.theme); try { localStorage.setItem(KEY, b.dataset.theme); } catch (e) {} }
      });
    });
    /* the machine's own setting no longer moves the page: with no choice made we are dark,
       so listening for a change would only take the page somewhere nobody asked to go. */
  }

  /* ── the section rail — one sticky row under the bar, on any page that asks ──
     A page opts in with an empty <nav class="fn-sections"></nav> straight after the bar.
     Rows come from the page's own <section id> elements: the label is the section's
     data-rail if it has one (a short name, chosen by the author), else its h2. Nothing to
     maintain by hand, so the rail cannot fall out of step with the document. */
  var railHost = null, railH = 0;
  // The header can render immediately; section links need the complete document.
  function initSections() {
  railHost = document.querySelector('nav.fn-sections');
  if (railHost) {
    var secs = Array.prototype.filter.call(document.querySelectorAll('section[id]'), function (s) {
      return s.getAttribute('data-rail') || s.querySelector('h2');
    });
    if (secs.length) {
      railHost.setAttribute('aria-label', 'Sections');
      var rb = el('div', 'bar');
      var picker = el('details', 'fn-section-picker');
      var toggle = el('summary', 'fn-section-toggle');
      toggle.appendChild(el('span', 'fn-section-label', 'Sections'));
      var currentLabel = el('span', 'fn-section-current', 'Logo');
      var currentValue = el('span', 'fn-section-value');
      currentValue.appendChild(currentLabel);
      var chevron = el('span', 'fn-section-chevron');
      chevron.innerHTML = "<svg class=\"ic\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.75\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\" data-icon=\"chevron\"><path d=\"m6 9 6 6 6-6\"/></svg>";
      currentValue.appendChild(chevron);
      toggle.appendChild(currentValue);
      var panel = el('div', 'fn-section-panel');
      function setSection(section) {
        currentLabel.textContent = section.getAttribute('data-rail') || section.querySelector('h2').textContent.trim();
        Array.prototype.forEach.call(panel.querySelectorAll('a'), function(link) {
          if (link.hash === '#' + section.id) link.setAttribute('aria-current', 'location');
          else link.removeAttribute('aria-current');
        });
      }
      secs.forEach(function(section) {
        var label = section.getAttribute('data-rail') || section.querySelector('h2').textContent.trim();
        var sectionLabel = section.querySelector('.sec-n');
        var number = sectionLabel && sectionLabel.textContent.match(/\bsection\s+(\d+)\b/i);
        var link = el('a', '');
        if (number) link.appendChild(el('span', 'fn-section-number', number[1] + ' '));
        link.appendChild(el('span', '', label));
        link.href = '#' + section.id;
        link.addEventListener('click', function() {
          picker.open = false;
          setSection(section);
          var heading = section.querySelector('h2');
          if (heading) { heading.tabIndex = -1; heading.focus({preventScroll:true}); }
        });
        panel.appendChild(link);
      });
      picker.appendChild(toggle); picker.appendChild(panel); rb.appendChild(picker); railHost.appendChild(rb);
      var initial = document.getElementById(location.hash.slice(1));
      setSection((initial && initial.closest('section[data-rail]')) || secs[0]);
      document.addEventListener('click', function(event) { if (!picker.contains(event.target)) picker.open = false; });
      picker.addEventListener('keydown', function(event) {
        if (event.key === 'Escape') { picker.open = false; toggle.focus(); }
      });
      picker.addEventListener('focusout', function(event) { if (!picker.contains(event.relatedTarget)) picker.open = false; });
      if ('IntersectionObserver' in window) {
        var seen = new Set();
        var io = new IntersectionObserver(function (entries) {
          entries.forEach(function (entry) { entry.isIntersecting ? seen.add(entry.target) : seen.delete(entry.target); });
          var first = secs.find(function (section) { return seen.has(section); });
          if (first && !picker.open) setSection(first);
        }, { rootMargin: '-25% 0px -65% 0px' });
        secs.forEach(function (section) { io.observe(section); });
      }
    } else {
      railHost.remove();
    }
  }

  measure();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initSections, {once:true});
  else initSections();

  /* ── the chrome height, measured, for everything that has to clear it ──
     Anchors, scroll padding and the rail's own sticky offset all read the same number,
     so a taller bar or a rail that wraps to two lines never leaves a heading hidden.
     Published as --fn-chrome on <html>; smooth-scroll.js reads it too. */
  function measure() {
    var b = bar.getBoundingClientRect();
    var barBottom = Math.round(b.bottom);
    railH = railHost && railHost.parentNode ? Math.round(railHost.getBoundingClientRect().height) : 0;
    var root = document.documentElement;
    root.style.setProperty('--fn-bar-bottom', barBottom + 'px');
    root.style.setProperty('--fn-chrome', (barBottom + railH + 16) + 'px');
    root.style.scrollPaddingTop = (barBottom + railH + 16) + 'px';
  }
  measure();
  window.addEventListener('resize', measure);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(measure);
})();
