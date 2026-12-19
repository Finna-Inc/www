/* Brand guide examples only. No network, storage or real account actions. */
(() => {
  const section = document.getElementById('forms');
  if (!section) return;
  const find = selector => section.querySelector(selector);
  const form = find('#sg-join');
  const controls = find('#sg-join-fields');
  const fields = [...controls.querySelectorAll('[data-field]')];
  const submit = form.querySelector('[type=submit]');
  const submitLabel = submit.querySelector('.sg-busy-label');
  const fill = find('[data-fill]');
  const failOnce = find('#sg-fail-once');
  const failure = find('.fd-failure');
  const done = find('.fd-success');
  const status = find('#sg-demo-status');
  const messages = {
    first: 'Enter your first name.',
    last: 'Enter your last name.',
    email: 'Enter an email address, such as nora@example.com.',
    country: 'Choose your country of residence.'
  };
  function showFocus(target) {
    // The guide reserves room for its sticky bar via the root scroll padding.
    if (!target.getClientRects().length) return;
    target.focus({preventScroll:true});
    const rect = target.getBoundingClientRect();
    const top = parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop) || 0;
    if (rect.top < top + 40 || rect.bottom > window.innerHeight - 48) {
      target.scrollIntoView({block:'center',behavior:'instant'});
    }
  }
  function validate(field) {
    const valid = !!field.value.trim() && field.validity.valid;
    const hint = document.getElementById(field.id + '-error');
    hint.textContent = valid ? '' : messages[field.dataset.field];
    hint.hidden = valid;
    field.setAttribute('aria-invalid', String(!valid));
    field.toggleAttribute('data-valid',valid);
    return valid;
  }
  function busy(value) {
    controls.disabled = fill.disabled = failOnce.disabled = value;
    submit.disabled = value;
    if (value) {
      submit.setAttribute('aria-busy','true');
      submit.setAttribute('aria-label','Joining waitlist');
      status.textContent = 'Submitting sample details…';
    } else {
      submit.removeAttribute('aria-busy');
      submit.removeAttribute('aria-label');
      status.textContent = '';
    }
  }
  function clearFailure() {
    failure.hidden = true;
    submitLabel.textContent = 'Join waitlist';
  }
  function startOver() {
    clearTimeout(pending);
    busy(false);
    clearFailure();
    fields.forEach(field => {
      field.removeAttribute('aria-invalid');
      field.removeAttribute('data-valid');
      document.getElementById(field.id + '-error').hidden = true;
    });
    failOnce.checked = false;
    done.hidden = true;
    form.hidden = false;
    showFocus(fields[0]);
  }
  let pending;
  for (const field of fields) {
    field.addEventListener('blur', () => {
      if (field.value || field.hasAttribute('aria-invalid')) validate(field);
    });
    field.addEventListener('input', () => {
      if (!failure.hidden) clearFailure();
      if (field.hasAttribute('aria-invalid')) validate(field);
    });
  }
  form.addEventListener('reset', startOver);
  find('[data-again]').addEventListener('click', () => form.reset());
  find('[data-edit]').addEventListener('click', () => {
    done.hidden = true;
    form.hidden = false;
    showFocus(fields[0]);
  });
  fill.addEventListener('click', () => {
    done.hidden = true;
    form.hidden = false;
    clearFailure();
    const sample = {first:'Nora',last:'Reed',email:'nora@example.com',country:'Denmark'};
    for (const field of fields) {
      field.value = sample[field.dataset.field];
      validate(field);
    }
    status.textContent = 'Sample details filled.';
    showFocus(fields[0]);
  });
  form.addEventListener('submit', event => {
    event.preventDefault();
    if (submit.disabled || form.hidden) return;
    failure.hidden = true;
    const invalid = fields.filter(field => !validate(field));
    if (invalid.length) {
      clearFailure();
      status.textContent = invalid.length === 1 ? 'Check one field.' : 'Check ' + invalid.length + ' fields.';
      showFocus(invalid[0]);
      return;
    }
    const fail = failOnce.checked;
    busy(true);
    pending = setTimeout(() => {
      busy(false);
      if (fail) {
        failOnce.checked = false;
        failure.hidden = false;
        submitLabel.textContent = 'Try again';
        showFocus(failure);
      } else {
        form.hidden = true;
        done.hidden = false;
        clearFailure();
        showFocus(done);
      }
    }, 1100);
  });
  submit.disabled = false;
  const search = find('#sg-find');
  const clear = find('.sg-search button');
  const countries = [...find('#sg-join-country').options].filter(o => o.value && o.value !== 'Other').map(o=>o.value);
  const results = find('#sg-matches');
  const prompt = results.textContent;
  function showResults() {
    const q = search.value.trim().toLowerCase();
    clear.hidden = !search.value;
    const hits = countries.filter(country => country.toLowerCase().includes(q));
    results.textContent = q ? (hits.join(', ') || 'No countries found. Try a different name.') : prompt;
  }
  search.addEventListener('input',showResults);
  clear.addEventListener('click',()=>{search.value='';showResults();search.focus()});
  const notes = find('#sg-notes');
  notes.addEventListener('input',()=>{find('#sg-count').textContent=notes.value.length+' of '+notes.maxLength+' characters'});
  const amount = find('#sg-amount');
  function checkAmount() {
    amount.setAttribute('aria-invalid', String(!amount.validity.valid));
    find('#sg-amount-error').hidden = amount.validity.valid;
  }
  amount.addEventListener('blur',checkAmount);
  amount.addEventListener('input',()=>{if(amount.hasAttribute('aria-invalid'))checkAmount()});
  const all = find('#sg-all');
  const topics = [...section.querySelectorAll('[data-topic]')];
  function sync() {
    const count = topics.filter(item=>item.checked).length;
    all.checked = count === topics.length;
    all.indeterminate = count > 0 && !all.checked;
  }
  all.addEventListener('change',()=>{for(const topic of topics) topic.checked=all.checked;sync()});
  topics.forEach(topic=>topic.addEventListener('change',sync));
  sync();
  for (const range of section.querySelectorAll('.sg-range')) {
    const output = find('output[for="'+range.id+'"]');
    function updateRange() {
      const min = Number(range.min || 0);
      const span = Number(range.max || 100) - min;
      const progress = span > 0 ? (range.valueAsNumber - min) / span * 100 : 0;
      range.style.setProperty('--sg-progress',progress+'%');
      if (output) output.value = range.value+'%';
      range.setAttribute('aria-valuetext',range.value+' percent');
    }
    range.addEventListener('input',updateRange);
    updateRange();
  }
  const views = section.querySelectorAll('.fd-toggle-set button');
  views.forEach(view=>view.addEventListener('click',()=>{
    for(const button of views) button.setAttribute('aria-pressed',String(view===button));
  }));
  const variant = find('#sg-variant');
  function switchVariant() {
    for (const panel of section.querySelectorAll('[data-variant]')) panel.hidden = panel.dataset.variant !== variant.value;
  }
  variant.addEventListener('change',switchVariant);
  switchVariant();
  document.querySelector('[data-open-states]')?.addEventListener('click',()=>find('#forms-actions').click());
})();
