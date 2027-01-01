/* Finna website · behaviour for every page. No framework, no dependencies.
   Each block does nothing on a page that does not carry its markup. */

/* ── the phone example (Home, How it works, iPhone) ─────────────────────── */
(() => {
  const root = document.querySelector('.ffphone');
  if (!root) return;
  const body = root.querySelector('.ff-body'), live = root.querySelector('.ff-announce');
  const screens = Array.from(root.querySelectorAll('[data-ff-page]'));
  const tabs = Array.from(root.querySelectorAll('.ff-tab'));
  const groups = { goals: 'goals', all: 'all', records: 'records', cabin: 'all', college: 'all', retire: 'all', pace: 'all', freya: 'freya', whatif: 'freya', bank: 'freya' };
  const events = { goals: 'goals', all: 'goals', records: 'records', cabin: 'cabin', college: 'goals', retire: 'goals', pace: 'goals', freya: 'freya', whatif: 'freya', bank: 'freya' };
  let current = 'goals';
  const trail = [];
  function render(target, keyboard, source) {
    const closing = source?.classList.contains('ff-close');
    if (closing) {
      const last = trail.pop();
      target = last?.page || target;
      source = last?.button || null;
    }
    const page = screens.find(x => x.dataset.ffPage === target);
    if (!page) return;
    if (!closing) {
      if (!source || !page.querySelector('.ff-close')) trail.length = 0;
      else if (current !== target) trail.push({ page: current, button: source });
    }
    current = target;
    for (const screen of screens) screen.hidden = screen !== page;
    for (const tab of tabs) tab.setAttribute('aria-pressed', String(tab.dataset.ff === groups[target]));
    body.scrollTop = 0;
    if (keyboard) {
      if (source && page.contains(source)) { source.focus({ preventScroll: true }); if (source.offsetTop > body.clientHeight) body.scrollTop = source.offsetTop - body.clientHeight / 2; }
      else if (!source?.classList.contains('ff-tab')) (page.querySelector('.ff-close') || body).focus({ preventScroll: true });
    }
    live.textContent = page.getAttribute('aria-label') + '. ' + (page.querySelector('.ff-heading,.ff-bubble')?.textContent || '');
    document.dispatchEvent(new CustomEvent('finna-view', { detail: events[target] }));
  }
  root.addEventListener('click', e => { const b = e.target.closest('button[data-ff]'); if (!b || !root.contains(b)) return; render(b.dataset.ff, e.detail === 0, b); });
  root.addEventListener('keydown', e => { if (e.key === 'Escape') { const close = screens.find(x => !x.hidden)?.querySelector('.ff-close'); if (close) { e.preventDefault(); render(close.dataset.ff, true, close); } } });
  document.addEventListener('finna-screen', e => { if (['goals', 'cabin', 'freya', 'records', 'college'].includes(e.detail)) render(e.detail, false); });
})();

/* ── the family stories ─────────────────────────────────────────────────── */
(() => {
  const story = name => document.querySelector('.familytale.' + name);
  const bindChoice = (root, key, change) => {
    const choices = Array.from(root.querySelectorAll('button[' + key + ']'));
    for (const button of choices) button.addEventListener('click', () => {
      for (const option of choices) option.setAttribute('aria-pressed', String(button === option));
      change(button.getAttribute(key));
    });
  };
  const shop = story('ft-shop'), bike = story('ft-luke'), dinner = story('ft-sunday');
  if (shop) bindChoice(shop, 'data-ft-note', value => {
    const sign = value === 'sign';
    shop.querySelector('.ft-signer').hidden = !sign;
    shop.querySelector('.ft-outcome').textContent = sign ? 'Claire orders the paper. Robert still signs. A handover note alone doesn’t change signing authority.' : 'Claire already runs the shop. Whose signature goes on the order?';
  });
  if (bike) {
    const range = bike.querySelector('input[type=range]'), dots = bike.querySelector('.ft-circles');
    if (range && dots) {
      const circle = '<svg viewBox="0 0 36 36" aria-hidden="true"><path d="M22 4C14 0 3 8 3 19C3 29 14 35 24 31C35 27 35 12 27 6C22 3 18 2 15 4"/><path pathLength="1" d="M8 13L16 7L7 19L23 7L7 24L27 10L10 28L29 14L15 29L29 19L20 29L27 24"/></svg>';
      dots.innerHTML = circle.repeat(18);
      const update = () => {
        const n = Number(range.value), saved = n * 5, remaining = 18 - n;
        const weeks = n + (n === 1 ? ' Saturday' : ' Saturdays');
        Array.from(dots.children).forEach((node, i) => node.classList.toggle('ft-filled', i < n));
        bike.querySelector('.ft-readout label').textContent = weeks;
        bike.querySelector('.ft-readout strong').textContent = '$' + saved + ' saved';
        bike.querySelector('.ft-outcome').textContent = remaining ? '$' + (90 - saved) + ' to go. ' + remaining + (remaining === 1 ? ' more Saturday.' : ' more Saturdays.') : 'Luke has enough for the bike.';
        range.setAttribute('aria-valuetext', weeks + ', $' + saved + ' saved out of $90');
      };
      range.addEventListener('input', update);
      update();
    }
  }
  if (dinner) bindChoice(dinner, 'data-ft-split', value => {
    const work = value === 'work', labor = 5 * 200, elena = (5000 + (work ? labor : 0)) / 2, rafael = 5000 - elena;
    const contributions = [elena, rafael, 0, labor, elena, rafael + labor];
    dinner.querySelectorAll('.ft-bill td').forEach((cell, i) => cell.textContent = '$' + contributions[i].toLocaleString('en-US'));
    dinner.querySelector('.ft-outcome').textContent = work ? 'They pay different amounts in cash, but they each contribute $3,000. Elena can show her daughter Sofía why.' : 'An equal cash split leaves Rafael contributing $1,000 more once his work is included.';
  });
})();

/* ── the page: menu, photographs, questions, calculator, filters ────────── */
(() => {
  'use strict';
  const $ = (s, root = document) => root.querySelector(s);
  const $$ = (s, root = document) => Array.from(root.querySelectorAll(s));
  const compact = matchMedia('(max-width:760px)'), reduced = matchMedia('(prefers-reduced-motion:reduce)');
  const narrow = matchMedia('(max-width:950px)');
  const setChoice = (children, active) => children.forEach(b => b.setAttribute('aria-pressed', String(active === b)));
  const scrollToElement = el => el.scrollIntoView({ block: 'start', behavior: reduced.matches ? 'instant' : 'smooth' });

  /* menu */
  const toggle = $('#toggle'), menu = $('#mainmenu');
  const subs = $$('.navgroup');
  function sub(group, open) {
    group.classList.toggle('open', open);
    group.querySelector('.subtoggle').setAttribute('aria-expanded', String(open));
  }
  function nav(state) {
    menu.classList.toggle('open', state);
    toggle.setAttribute('aria-expanded', String(state));
    toggle.setAttribute('aria-label', state ? 'Close menu' : 'Open menu');
    if (!state) subs.forEach(g => sub(g, false));
  }
  if (toggle && menu) {
    toggle.addEventListener('click', e => {
      const open = toggle.getAttribute('aria-expanded') !== 'true';
      nav(open);
      if (open && e.detail === 0) $('a', menu).focus({ preventScroll: true });
    });
    subs.forEach(group => {
      const button = $('.subtoggle', group);
      button.addEventListener('click', () => sub(group, button.getAttribute('aria-expanded') !== 'true'));
      group.addEventListener('mouseenter', () => { if (!narrow.matches) sub(group, true); });
      group.addEventListener('mouseleave', () => { if (!narrow.matches) sub(group, false); });
      group.addEventListener('focusout', e => { if (!group.contains(e.relatedTarget)) sub(group, false); });
    });
    document.addEventListener('keydown', e => {
      if (e.key !== 'Escape') return;
      const openSub = subs.find(g => g.classList.contains('open'));
      if (openSub && !narrow.matches) { sub(openSub, false); $('.subtoggle', openSub).focus(); return; }
      if (menu.classList.contains('open')) { nav(false); toggle.focus(); }
    });
    document.addEventListener('click', e => {
      if (!e.target.closest('.topbar')) nav(false);
      else if (e.target.closest('a')) nav(false);
    });
    narrow.addEventListener('change', () => nav(false));
    addEventListener('pageshow', () => nav(false));
  }

  /* the one-minute introduction: the tall cut on a phone held upright, and counted on its first play */
  const intro = $('video[data-tall]');
  if (intro) {
    if (matchMedia('(max-width:640px) and (orientation:portrait)').matches) {
      intro.classList.add('tall');
      intro.poster = intro.dataset.tall + '.jpg';
      $('source', intro).src = intro.dataset.tall + '.mp4';
      intro.load();
    }
    intro.addEventListener('play', () => {
      const params = { page: 'watch', film: intro.dataset.film };
      if (window.finnaTrack) window.finnaTrack('film_play', params);
      else (window.finnaQ = window.finnaQ || []).push(['film_play', params]);
    }, { once: true });
  }

  /* back to top and skip */
  $('#up')?.addEventListener('click', () => { scrollTo({ top: 0, left: 0, behavior: reduced.matches ? 'instant' : 'smooth' }); $('.topbar .brand').focus({ preventScroll: true }); });

  /* the home photographs */
  const photos = $$('.coverphoto');
  if (photos.length) {
    let family = 0, pressX, pressY;
    const change = d => {
      family = (family + d + photos.length) % photos.length;
      photos.forEach((p, i) => p.setAttribute('aria-hidden', String(i !== family)));
    };
    $$('[data-pic]').forEach(btn => btn.addEventListener('click', () => change(Number(btn.dataset.pic))));
    const album = $('.album');
    album?.addEventListener('touchstart', e => { const p = e.touches[0]; pressX = p.clientX; pressY = p.clientY; }, { passive: true });
    album?.addEventListener('touchend', e => { const p = e.changedTouches[0], dx = p.clientX - pressX; if (Math.abs(dx) > 48 && Math.abs(dx) > Math.abs(p.clientY - pressY) * 1.6) change(dx > 0 ? -1 : 1); }, { passive: true });
  }

  /* the walk beside the phone */
  const steps = $$('.step'), slot = $('.deviceSlot');
  document.addEventListener('finna-view', e => setChoice(steps, steps.find(b => b.dataset.screen === e.detail)));
  steps.forEach(button => button.addEventListener('click', () => {
    document.dispatchEvent(new CustomEvent('finna-screen', { detail: button.dataset.screen }));
    if (compact.matches && slot) scrollToElement(slot);
  }));
  if (slot) {
    const asked = new URLSearchParams(location.search).get('screen');
    const screen = ['goals', 'records', 'cabin', 'college', 'freya'].includes(asked) ? asked : slot.dataset.slot;
    document.dispatchEvent(new CustomEvent('finna-screen', { detail: screen }));
    if (asked && compact.matches) addEventListener('load', () => scrollToElement(slot));
  }

  /* Ask Freya */
  const answers = {
    cash: ['The same $95,000 is doing two jobs.', 'The cabin goal is linked to emergency savings. The balance appears in both places, but it counts only once in the family’s net worth.', 'Family goals · Cabin roof and dock', 'Records · Emergency savings · $95,000'],
    today: ['$41,500 would remain.', 'A $95,000 payment would leave the Johnsens $33,500 below the minimum they chose for emergencies. No money moves in this example.', 'Records · $41,500 in checking and $95,000 in savings', 'Family minimum · $75,000'],
    goals: ['A cabin, college and retirement.', 'The cabin is on track if the planned deposits continue. The other two goals are behind at their current savings pace. This example leaves out market changes.', 'Family goals · Cabin roof and dock · June 2027', 'Family goals · College for Oscar · August 2029 · Retire at 62 · June 2037']
  };
  $$('.askBox').forEach(box => {
    const options = $$('[data-answer]', box);
    options.forEach(btn => btn.addEventListener('click', () => {
      setChoice(options, btn);
      const [title, copy, s1, s2] = answers[btn.dataset.answer];
      $('.response h3', box).textContent = title; $('.response p', box).textContent = copy;
      const sources = $$('.cite p', box); sources[0].textContent = s1; sources[1].textContent = s2;
    }));
  });
  const prompts = $$('[data-prompt]');
  prompts.forEach(btn => btn.addEventListener('click', () => {
    setChoice(prompts, btn);
    $$('[data-result]').forEach(panel => panel.hidden = panel.dataset.result !== btn.dataset.prompt);
  }));

  /* try a payment */
  const dollars = n => '$' + n.toLocaleString('en-US');
  $$('.calc').forEach(box => {
    const slider = $('input', box), buttons = $$('[data-value]', box);
    if (!slider) return;
    const paint = () => {
      const payment = Number(slider.value), cash = 136500 - payment, diff = cash - 75000;
      slider.setAttribute('aria-valuetext', dollars(payment));
      $('.payment', box).textContent = dollars(payment); $('.remaining', box).textContent = dollars(cash);
      $('.diff', box).textContent = diff === 0 ? 'Exactly at their minimum' : dollars(Math.abs(diff)) + (diff > 0 ? ' above' : ' below') + ' their minimum';
      setChoice(buttons, buttons.find(b => Number(b.dataset.value) === payment));
    };
    buttons.forEach(b => b.addEventListener('click', () => { slider.value = b.dataset.value; paint(); }));
    slider.addEventListener('input', paint); paint();
  });

  /* family questions and the Learn quiz */
  const questions = ['What did you save up for first?', 'What do we own together?', 'Whose work would be easy to overlook?', 'What do you wish you’d learned about money sooner?', 'Which family choice would you want me to understand?'];
  $$('.conversation').forEach(section => {
    let index = 0; const next = $('.otherQ', section);
    next?.addEventListener('click', () => { $('h2', section).textContent = questions[++index % questions.length]; });
  });
  const quiz = $$('[data-quiz]');
  const explanations = {
    saved: 'That is the savings balance. The family also has $41,500 in checking.',
    total: 'Yes. $41,500 plus $95,000 is $136,500. The goal tells you what the family wants to do with those savings.',
    duplicate: 'That counts the same $95,000 twice. The cabin goal describes a purpose for the savings. It is not a separate account.'
  };
  quiz.forEach(b => b.addEventListener('click', () => { setChoice(quiz, b); $('.feedback').textContent = explanations[b.dataset.quiz]; }));

  /* films by desk */
  const filters = $$('[data-filter]');
  function pickFilter(button) {
    setChoice(filters, button);
    const group = button.dataset.filter;
    $$('[data-topic]', $('.filmgrid[data-films]') || document).forEach(card => { card.hidden = !(group === 'all' || card.dataset.topic === group); });
  }
  filters.forEach(b => b.addEventListener('click', () => pickFilter(b)));
  const wanted = new URLSearchParams(location.search).get('desk');
  if (wanted) { const b = filters.find(f => f.dataset.filter === wanted); if (b) pickFilter(b); }

  /* compare the plans */
  const differences = $('#differences');
  if (differences) {
    const compare = () => {
      const filtered = differences.checked;
      $$('[data-feature][data-match="same"]').forEach(row => row.hidden = filtered);
      $$('#plan-matrix tbody').forEach(group => group.hidden = filtered && !$('[data-match="different"]', group));
    };
    differences.addEventListener('change', compare); compare();
  }

  /* copy a press release's address; a plain link where copying is not possible */
  $$('[data-copy]').forEach(a => a.addEventListener('click', e => {
    if (!navigator.clipboard) return;
    const url = new URL(a.getAttribute('href'), location.href).href, done = a.parentNode.querySelector('.copied');
    e.preventDefault();
    navigator.clipboard.writeText(url).then(() => {
      if (done) { done.textContent = 'Link copied'; clearTimeout(a._t); a._t = setTimeout(() => done.textContent = '', 2400); }
    }, () => { location.hash = a.getAttribute('href'); });
  }));
})();

/* ── the films ───────────────────────────────────────────────────────────────
   Every film shows Finna's own picture and one key. Nothing from YouTube loads until the key is
   pressed: then the privacy-enhanced player (youtube-nocookie.com) takes the picture's place and
   starts. A chapter starts the film at its moment. film_play, film_chapter, film_youtube and
   film_to_app go to analytics.js with the film's id and the page: nothing typed, no names. */
(() => {
  'use strict';
  const page = location.pathname.split('/').pop().replace('.html', '') || 'index';
  function track(name, params) {
    params = Object.assign({ page }, params || {});
    if (window.finnaTrack) window.finnaTrack(name, params);
    else (window.finnaQ = window.finnaQ || []).push([name, params]);
  }
  /* "New" for seven days after a film is published */
  const now = Date.now();
  document.querySelectorAll('[data-new]').forEach(el => {
    const t = Date.parse(el.getAttribute('data-new'));
    if (t && now >= t && now - t < 7 * 864e5) el.hidden = false;
  });
  function frame(p, start) {
    const id = p.getAttribute('data-yt');
    const f = document.createElement('iframe');
    f.src = 'https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1&rel=0&playsinline=1&enablejsapi=1&origin=' + encodeURIComponent(location.origin) + (start ? '&start=' + start : '');
    f.title = p.getAttribute('data-title') || 'Film';
    f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
    f.allowFullscreen = true;
    f.referrerPolicy = 'strict-origin-when-cross-origin';
    p.textContent = '';
    p.appendChild(f);
    p.classList.add('is-playing');
    f.focus();
  }
  function seek(p, t) {
    const f = p.querySelector('iframe');
    if (!f) { frame(p, t); return; }
    const post = (func, args) => f.contentWindow.postMessage(JSON.stringify({ event: 'command', func, args: args || [] }), '*');
    post('seekTo', [t, true]); post('playVideo');
  }
  document.addEventListener('click', ev => {
    const play = ev.target.closest('.player-key');
    if (play) {
      const p = play.closest('.player');
      frame(p, 0);
      track('film_play', { film: p.getAttribute('data-film') });
      return;
    }
    const player = document.querySelector('.player[data-main]');
    const chapter = ev.target.closest('[data-t]');
    if (chapter && player) {
      const t = +chapter.getAttribute('data-t');
      document.querySelectorAll('[data-t]').forEach(k => k.setAttribute('aria-pressed', String(k === chapter)));
      seek(player, t);
      const r = player.getBoundingClientRect();
      if (r.top < 0 || r.bottom > innerHeight) player.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'instant' : 'smooth', block: 'center' });
      track('film_chapter', { film: player.getAttribute('data-film'), at: t });
      return;
    }
    if (ev.target.closest('[data-yt-out]') && player) { track('film_youtube', { film: player.getAttribute('data-film') }); return; }
    if (player && ev.target.closest('a[href$="app.html"]')) track('film_to_app', { film: player.getAttribute('data-film') });
  });
})();

/* ── the way into the app ─────────────────────────────────────────────────────
   31 Dec 2026, Christian: "make sure that google analytics are updated to the new website and the
   new sign in". Every sign-up and sign-in key on the site now leads to Get the app (app.html), so
   three clicks go to analytics.js, each with the page and where on it the link sits (place:
   header, menu, footer or page):
     get_app_click  a link to app.html, from any page but app.html itself;
     sign_in_click  a link into the web app (app.finnafamilyoffice.com), such as app.html's
                    "Sign in with your invitation";
     store_click    a link to the App Store or Google Play, with store: app_store or google_play.
                    There is none yet: when Apple approves and the badge on app.html becomes a
                    link, it is counted with no change here.
   The page view of app.html itself is counted as on every page. Fixed values only: never the
   link's text or address. */
(() => {
  'use strict';
  const page = location.pathname.split('/').pop().replace('.html', '') || 'index';
  function track(name, params) {
    params = Object.assign({ page }, params);
    if (window.finnaTrack) window.finnaTrack(name, params);
    else (window.finnaQ = window.finnaQ || []).push([name, params]);
  }
  function place(a) {
    if (a.closest('#mainmenu')) return 'menu';
    if (a.closest('.topbar')) return 'header';
    if (a.closest('footer')) return 'footer';
    return 'page';
  }
  const STORES = { 'apps.apple.com': 'app_store', 'itunes.apple.com': 'app_store', 'play.google.com': 'google_play' };
  document.addEventListener('click', ev => {
    const a = ev.target instanceof Element && ev.target.closest('a[href]');
    if (!a) return;
    let url;
    try { url = new URL(a.getAttribute('href'), location.href); } catch (e) { return; }
    if (url.hostname === 'app.finnafamilyoffice.com') track('sign_in_click', { place: place(a) });
    else if (STORES[url.hostname]) track('store_click', { store: STORES[url.hostname], place: place(a) });
    else if (url.origin === location.origin && /\/app\.html$/.test(url.pathname) && page !== 'app') track('get_app_click', { place: place(a) });
  });
})();
