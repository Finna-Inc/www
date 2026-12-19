/* The frame has its own responsive layout. Never scale down a desktop page. */
(() => {
  const section = document.getElementById('templates');
  const pages = window.FINNA_SOURCE.system.website.templates.pages;
  const picker = section.querySelector('#pt-page');
  const frame = section.querySelector('#pt-preview');
  const open = section.querySelector('#pt-open');
  const source = section.querySelector('#pt-source');
  const count = section.querySelector('.pt-count');
  const order = section.querySelector('#pt-order');
  const size = section.querySelector('#pt-size');
  const views = [...section.querySelectorAll('button[data-width]')];
  let width = 0;

  function show(key, navigate) {
    const page = pages[key];
    picker.value = key;
    count.textContent = (picker.selectedIndex + 1) + ' / ' + picker.length;
    order.textContent = page.order.join(' · ');
    open.href = 'templates/' + key + '.html';
    source.href = 'prototype.html#/' + key;
    frame.title = page.name + ' — At Home page template';
    if (navigate) frame.src = open.href;
  }

  picker.addEventListener('change', () => show(picker.value, true));
  for (const step of section.querySelectorAll('button[data-step]')) {
    step.addEventListener('click', () => {
      const index = (picker.selectedIndex + Number(step.dataset.step) + picker.length) % picker.length;
      show(picker.options[index].value, true);
    });
  }
  // Internal links load another real HTML file, even when opened from disk.
  window.addEventListener('message', event => {
    if (event.source !== frame.contentWindow || event.data?.type !== 'finna-template') return;
    const key = event.data.page;
    if (typeof key === 'string' && Object.hasOwn(pages, key)) show(key, false);
  });

  function resize() {
    const available = frame.parentElement.clientWidth;
    if (!available) return;
    if (width >= available) width = 0;
    for (const button of views) {
      const value = Number(button.dataset.width);
      button.setAttribute('aria-pressed', String(value === width));
      button.hidden = value > 0 && value >= available;
    }
    frame.style.width = width ? width + 'px' : '100%';
    frame.parentElement.toggleAttribute('data-narrow', !!width);
    size.textContent = frame.clientWidth + ' px';
  }
  for (const button of views) {
    button.addEventListener('click', () => {
      width = Number(button.dataset.width);
      resize();
    });
  }
  new ResizeObserver(resize).observe(frame.parentElement);
  show('index', false);
  resize();
})();
