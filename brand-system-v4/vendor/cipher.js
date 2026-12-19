/* ══ THE DECRYPT ═══════════════════════════════════════════════════════════════════
   The version tag decrypts when you point at it: the whole line scrambles, then locks
   left to right into the real text and stays readable for as long as you hover.

       <script src="vendor/cipher.js" defer></script>       (or ../vendor/… one level down)

   It attaches to any .rev-chip — the portal's "THIS DOOR", the Lab's "THIS BENCH", the brand
   page's REV stamp.

   How it works, and why this way:

   · Every character is wrapped once in a <span data-c="…"> holding its true value. On enter
     each span shows a random glyph in --cipher; a sweep then runs along the line and each
     span locks to its real character in reading order. The run is over in ~0.6s and nothing
     churns after it — a tag you are reading is never moving.
   · The resting state is the truth. The tag is plain text before you touch it and plain text
     after you leave; the scramble is a flourish on the way in, not a state the page sits in.
     It is information first, so it is legible to anyone who never hovers at all.
   · The animation is one requestAnimationFrame loop, so the sweep runs at the display's own
     rate. The first version drove the whole effect off a single 60ms setInterval, which made
     it lag behind the pointer and strobe.
   · The truth is never lost: `data-c` always holds the real character, the DOM structure and
     order are untouched, and leaving restores every character exactly.
   · Anyone whose machine asks for less motion gets a still tag: no scramble at all.
   · Keyboard focus inside the chip shows the real text at once — a control you are operating
     is never ciphertext. Same for touch: this is a pointer effect only.
   · Every glyph in the set has the same advance in the monospace face, so the line cannot
     twitch as characters change. Separators are left alone so the shape of the line holds.
   ═══════════════════════════════════════════════════════════════════════════════════ */
(function () {
  'use strict';
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  if (!matchMedia('(hover: hover)').matches) return;

  var GLYPHS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789#%&$@*+=<>/\\|{}[]§¶';
  var LEAD = 90;          /* ms the whole line is ciphertext before the first character locks */
  var SWEEP = 470;        /* ms for the sweep to travel the line */
  var CHURN = 45;         /* ms a scrambled character holds a glyph before rolling again */
  var SKIP = /[·—–]/;     /* separators keep the shape of the line */

  function wrap(host) {
    /* one span per character, once. data-c is the truth and is never overwritten. */
    var walk = document.createTreeWalker(host, NodeFilter.SHOW_TEXT, {
      acceptNode: function (n) {
        if (!n.nodeValue.trim()) return 2;          /* whitespace-only nodes stay as they are */
        if (n.parentElement.hasAttribute('data-c')) return 2;
        return 1;
      }
    }), nodes = [], n;
    while ((n = walk.nextNode())) nodes.push(n);
    nodes.forEach(function (node) {
      /* one wrapper per text run, so a flex or grid parent still sees ONE child where it had
         one text node — otherwise every character becomes a flex item on its own line, which
         is exactly what happened to the brand page's "RATIFIED DOC" link. */
      var frag = document.createElement('span');
      frag.className = 'cw';
      node.nodeValue.split('').forEach(function (ch) {
        /* whitespace stays a text node, so the browser collapses it exactly as before —
           wrapping it in spans quietly changed the line breaks in the brand page's chip */
        if (/\s/.test(ch)) { frag.appendChild(document.createTextNode(ch)); return; }
        var s = document.createElement('span');
        s.setAttribute('data-c', ch);
        s.textContent = ch;
        frag.appendChild(s);
      });
      node.parentNode.replaceChild(frag, node);
    });
    return Array.prototype.filter.call(host.querySelectorAll('[data-c]'), function (s) {
      return !SKIP.test(s.getAttribute('data-c'));
    });
  }

  function attach(host) {
    if (host.dataset.cipher) return;
    host.dataset.cipher = '1';
    var cells = null, raf = 0, roll = null;

    function lock(s) {
      if (s.classList.contains('cx')) { s.textContent = s.getAttribute('data-c'); s.classList.remove('cx'); }
    }
    function plain() {
      if (raf) { cancelAnimationFrame(raf); raf = 0; }
      if (cells) cells.forEach(lock);
    }

    function run() {
      var n = cells.length, t0 = performance.now();
      roll = new Array(n);
      for (var k = 0; k < n; k++) roll[k] = 0;
      if (raf) cancelAnimationFrame(raf);
      raf = requestAnimationFrame(function frame(now) {
        /* the sweep front travels 0 → 1 along the line in reading order */
        var front = (now - t0 - LEAD) / SWEEP, live = false;
        for (var i = 0; i < n; i++) {
          var s = cells[i];
          if (front >= (i + 1) / n) { lock(s); continue; }
          live = true;
          if (now >= roll[i]) {
            s.textContent = GLYPHS[(Math.random() * GLYPHS.length) | 0];
            s.classList.add('cx');
            roll[i] = now + CHURN + Math.random() * 30;   /* de-synced, so it reads as noise, not a strobe */
          }
        }
        raf = live ? requestAnimationFrame(frame) : 0;
      });
    }

    host.addEventListener('pointerenter', function (e) {
      if (e.pointerType === 'touch') return;
      if (!cells) cells = wrap(host);
      if (!cells.length || raf) return;                    /* already decrypting — let it finish */
      if (host.contains(document.activeElement)) return;   /* being operated: no flourish */
      run();
    });
    host.addEventListener('pointerleave', plain);
    host.addEventListener('focusin', plain);
  }

  function init() { document.querySelectorAll('.rev-chip').forEach(attach); }
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(init); else init();
})();
