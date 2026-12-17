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

  // Keep the example local. Real sites omit data-sg-preview and use their own routes.
  for (const demo of document.querySelectorAll('[data-sg-preview]')) {
    const status = demo.querySelector('.sg-feedback');
    let timer;
    function preview(event) {
      const action = event.target.closest('a,button');
      if (!action) return;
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
      status.textContent = 'Preview only · ' + label;
      clearTimeout(timer);
      timer = setTimeout(() => { status.textContent = ''; }, 2500);
    }
    demo.addEventListener('click', preview);
    demo.addEventListener('auxclick', event => {
      if (event.button === 1 && event.target.closest('a')) preview(event);
    });
  }
})();
