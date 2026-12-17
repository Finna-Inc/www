/* Native disclosures handle pointer, Enter, Space and Tab. Scope these to each header. */
(() => {
  for (const header of document.querySelectorAll('.sg .sg-header')) {
    const menus = Array.from(header.querySelectorAll('details'));
    function closeExcept(current) {
      for (const menu of menus) if (menu !== current) menu.open = false;
    }
    for (const menu of menus) {
      menu.addEventListener('toggle', () => {
        if (!menu.open) return;
        closeExcept(menu);
        // The guide can open a menu with its example halfway down a short screen.
        const panel = menu.lastElementChild;
        if (panel.getBoundingClientRect().bottom > window.innerHeight &&
            header.getBoundingClientRect().top > parseFloat(getComputedStyle(header).top) + 1) {
          header.scrollIntoView({block:'start', behavior:'instant'});
        }
      });
    }
    document.addEventListener('focusin', event => {
      closeExcept(header.contains(event.target) ? event.target.closest('details') : null);
    });
    document.addEventListener('click', event => {
      if (!header.contains(event.target) || !event.target.closest('details') || event.target.closest('a')) closeExcept();
    });
    document.addEventListener('keydown', event => {
      if (event.key !== 'Escape' || document.querySelector('dialog[open]')) return;
      const active = menus.find(menu => menu.open);
      if (!active) return;
      closeExcept();
      active.querySelector('summary').focus();
    });
    matchMedia('(max-width:920px)').addEventListener('change', () => closeExcept());
  }

  // At Home examples keep selection local to the component instance.
  const compact = matchMedia('(max-width:760px)');
  for (const grid of document.querySelectorAll('.sg .sg-desks')) {
    const desks = Array.from(grid.querySelectorAll('button[data-sg-desk]'));
    function activate(selected) {
      for (const button of desks) {
        const active = selected === button;
        button.setAttribute('aria-expanded', String(active));
        document.getElementById(button.getAttribute('aria-controls')).hidden = !active;
      }
    }
    for (const button of desks) {
      button.addEventListener('click', () => {
        const open = button.getAttribute('aria-expanded') === 'true';
        if (open && !compact.matches) return;
        activate(open ? null : button);
        if (!open && compact.matches) {
          const top = button.getBoundingClientRect().top;
          if (top < parseFloat(getComputedStyle(button).scrollMarginTop) || top > innerHeight * .55) {
            button.scrollIntoView({block:'start', behavior:'instant'});
          }
        }
      });
    }
    compact.addEventListener('change', () => {
      if (!compact.matches && !grid.querySelector('[aria-expanded="true"]')) activate(desks[0]);
    });
  }
  for (const process of document.querySelectorAll('.sg .sg-how')) {
    const steps = process.querySelectorAll('details[name]');
    for (const step of steps) step.addEventListener('toggle', () => {
      if (step.open) for (const other of steps) if (other !== step) other.open = false;
    });
  }
  for (const question of document.querySelectorAll('.sg .sg-paper')) {
    const options = question.querySelectorAll('.sg-option');
    for (const option of options) option.addEventListener('click', () => {
      for (const item of options) item.setAttribute('aria-pressed', String(item === option));
      question.querySelector('.sg-result').textContent = option.dataset.feedback;
    });
  }

  for (const modal of document.querySelectorAll('.sg dialog.sg-film')) {
    const player = modal.querySelector('video');
    let trigger;
    for (const button of document.querySelectorAll('.sg .sg-watch[aria-controls]')) {
      if (button.getAttribute('aria-controls') !== modal.id) continue;
      button.addEventListener('click', () => {
        trigger = button;
        modal.showModal();
        modal.scrollTop = 0;
        if (!player.hasAttribute('poster')) {
          player.poster = player.dataset.poster;
          for (const item of player.querySelectorAll('[data-src]')) item.src = item.dataset.src;
          player.load();
        }
        player.play().catch(() => { /* Keep native controls available. */ });
      });
    }
    modal.querySelector('.sg-dismiss').addEventListener('click', () => modal.close());
    modal.addEventListener('click', event => { if (event.target === modal) modal.close(); });
    modal.addEventListener('close', () => {
      const message = modal.querySelector('.sg-feedback');
      if (message) message.textContent = '';
      player.pause();
      player.currentTime = 0;
      if (trigger?.offsetWidth) trigger.focus({preventScroll:true});
    });
  }

  // Keep the example local. Real sites omit data-sg-preview and use their own routes.
  for (const demo of document.querySelectorAll('[data-sg-preview]')) {
    const status = demo.querySelector(':scope > .sg-feedback');
    let timer;
    function preview(event) {
      const action = event.target.closest('a,button');
      if (!action || action.matches('.sg-watch, .sg-dismiss, .sg-option, [data-sg-desk]')) return;
      if (action.closest('.sg-tabs')) {
        event.preventDefault();
        const key = action.hash.slice(2);
        for (const link of demo.querySelectorAll('.sg-tabs a')) {
          if (link === action) link.setAttribute('aria-current', 'page');
          else link.removeAttribute('aria-current');
        }
        for (const page of demo.querySelectorAll('[data-sg-page]')) {
          page.hidden = page.dataset.sgPage !== key;
        }
        const original = demo.closest('.fd-panel')?.querySelector('.fd-description a');
        if (original) original.hash = action.hash;
        return;
      }
      if (action.classList.contains('sg-skip')) {
        event.preventDefault();
        demo.querySelector('#site-content').focus({preventScroll:true});
        window.scrollTo({top:0, behavior:'instant'});
        return;
      }
      event.preventDefault();
      if (action.classList.contains('sg-word')) {
        demo.scrollIntoView({block:'start'});
        demo.querySelector('.sg-word').focus({preventScroll:true});
        return;
      }
      const toggle = action.closest('details')?.querySelector('summary');
      if (toggle) toggle.focus({preventScroll:true});
      const label = action.getAttribute('aria-label') || action.textContent.trim();
      const message = action.closest('dialog')?.querySelector('.sg-feedback') || status;
      status.textContent = '';
      message.textContent = 'Preview only · ' + label;
      clearTimeout(timer);
      timer = setTimeout(() => { message.textContent = ''; }, 2500);
    }
    demo.addEventListener('click', preview);
    demo.addEventListener('auxclick', event => {
      if (event.button === 1 && event.target.closest('a')) preview(event);
    });
  }
})();
