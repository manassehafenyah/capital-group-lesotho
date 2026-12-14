(() => {
  const form = document.getElementById('enquiry');
  if (!form) return;
  const SUG = window.ENQUIRY_SUGGESTIONS || {};
  const $ = id => document.getElementById(id);
  const steps = [...form.querySelectorAll('[data-step]')];
  const nextBtn = $('next'), backBtn = $('back');
  const started = Date.now();
  let step = 0;
  const picked = new Set();
  const ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';

  // ---- Phone / country ----
  const country = $('f-country'), phone = $('f-phone'), phoneHelp = $('phone-help');
  const lib = () => window.libphonenumber;
  let countryTouched = false;
  function fillCountries() {
    const L = lib(); if (!L) return;
    let names; try { names = new Intl.DisplayNames(['en'], { type: 'region' }); } catch { names = { of: c => c }; }
    const list = L.getCountries().map(c => [c, names.of(c) || c]).sort((a, b) => a[1].localeCompare(b[1]));
    country.replaceChildren(...list.map(([c, n]) => new Option(`${n} (+${L.getCountryCallingCode(c)})`, c)));
    country.value = 'LS';
    fetch('/cdn-cgi/trace', { cache: 'no-store' }).then(r => r.ok ? r.text() : '').then(t => {
      const c = (t.match(/^loc=([A-Z]{2})$/m) || [])[1];
      if (c && !countryTouched && list.some(([x]) => x === c)) country.value = c;
    }).catch(() => {});
  }
  window.addEventListener('load', fillCountries);
  country.addEventListener('change', () => { countryTouched = true; });
  phone.addEventListener('input', () => {
    const L = lib(); if (!L || !phone.value.trim().startsWith('+')) return;
    const p = L.parsePhoneNumberFromString(phone.value); if (p && p.country) { country.value = p.country; countryTouched = true; }
  });
  function phoneE164() {
    const L = lib(), raw = phone.value.trim();
    if (!L) return /^[+\d\s().-]{7,}$/.test(raw) ? raw : null;
    const p = L.parsePhoneNumberFromString(raw, country.value);
    return p && p.isPossible() ? p.number : null;
  }

  // ---- Step 0: suggestions ----
  const areas = () => [...form.querySelectorAll('[name=areas]:checked')].map(x => x.value);
  form.querySelectorAll('[name=areas]').forEach(cb => cb.addEventListener('change', () => {
    const opts = [...new Set(areas().flatMap(a => SUG[a] || []))];
    for (const v of picked) if (!opts.includes(v)) picked.delete(v);
    const box = $('suggestions');
    box.replaceChildren(...opts.map(v => {
      const l = document.createElement('label'); l.className = 'choice';
      const i = document.createElement('input'); i.type = 'checkbox'; i.value = v; i.checked = picked.has(v);
      i.addEventListener('change', () => i.checked ? picked.add(v) : picked.delete(v));
      const s = document.createElement('span'); s.textContent = v; l.append(i, s); return l;
    }));
    $('suggest-wrap').hidden = !opts.length;
    if (areas().length) $('areas-err').hidden = true;
  }));

  // ---- Validation ----
  function setErr(input, msg) {
    const f = input.closest('.field'); let e = f.querySelector('.err');
    if (msg) {
      input.setAttribute('aria-invalid', 'true');
      if (!e) { e = document.createElement('span'); e.className = 'err'; e.id = input.id + '-err'; f.append(e); }
      e.textContent = msg; input.setAttribute('aria-describedby', e.id);
    } else { input.removeAttribute('aria-invalid'); if (e) e.remove(); input.removeAttribute('aria-describedby'); }
  }
  form.addEventListener('input', e => { if (e.target.getAttribute('aria-invalid')) setErr(e.target, ''); });

  function validate() {
    if (step === 0) {
      if (!areas().length) { $('areas-err').hidden = false; form.querySelector('[name=areas]').focus(); return false; }
      return true;
    }
    if (step === 1) {
      let first = null; const fail = (el, m) => { setErr(el, m); first = first || el; };
      const name = $('f-name'), email = $('f-email');
      setErr(name, ''); setErr(email, ''); setErr(phone, '');
      if (name.value.trim().length < 2) fail(name, 'Please enter your name.');
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email.value.trim())) fail(email, 'Please enter a valid email address.');
      if (!phoneE164()) fail(phone, 'Please check the country and enter a complete phone number.');
      if (first) { first.focus(); return false; }
    }
    return true;
  }

  // ---- Data / review ----
  const v = n => (form.elements[n].value || '').trim();
  function data() {
    return {
      areas: areas(), starting_points: [...picked], goal: v('goal'),
      name: v('name'), organisation: v('organisation'), email: v('email'),
      phone: phoneE164() || v('phone'), size: v('size'), timing: v('timing'),
      location: v('location'), budget: v('budget'), website: v('website'),
      elapsed_ms: Date.now() - started,
      turnstile: (form.querySelector('[name="cf-turnstile-response"]') || {}).value || ''
    };
  }
  function rows(d) {
    return [
      ['Services', d.areas.join('\n')],
      ['Starting points', d.starting_points.join('\n')],
      ['Goal', d.goal],
      ['Name', d.name], ['Organisation', d.organisation], ['Email', d.email], ['Phone', d.phone],
      ['People / devices', d.size], ['Start', d.timing], ['Location', d.location], ['Budget', d.budget]
    ].filter(r => r[1]);
  }
  function brief(d) {
    return ['CAPITAL GROUP — ENQUIRY', '', ...rows(d).map(([k, x]) => `${k}: ${x.replace(/\n/g, ', ')}`)].join('\n');
  }
  function renderReview() {
    $('review').replaceChildren(...rows(data()).map(([k, x]) => {
      const d = document.createElement('div'), dt = document.createElement('dt'), dd = document.createElement('dd');
      dt.textContent = k; dd.textContent = x; d.append(dt, dd); return d;
    }));
  }

  // ---- Navigation ----
  function show(n) {
    step = n;
    steps.forEach(s => s.hidden = Number(s.dataset.step) !== n);
    document.querySelectorAll('[data-progress]').forEach(li => {
      const i = Number(li.dataset.progress);
      li.classList.toggle('done', i < n);
      i === n ? li.setAttribute('aria-current', 'step') : li.removeAttribute('aria-current');
    });
    backBtn.hidden = n === 0;
    nextBtn.innerHTML = (n === 2 ? 'Send enquiry ' : 'Continue ') + ARROW;
    nextBtn.className = 'btn ' + (n === 2 ? 'btn-primary' : 'btn-navy');
    if (n === 2) renderReview();
    $('send-err').hidden = true;
    const top = form.getBoundingClientRect().top + scrollY - 110;
    if (scrollY > top) scrollTo({ top, behavior: 'smooth' });
    steps[n].querySelector('legend').focus({ preventScroll: true });
  }
  backBtn.addEventListener('click', () => show(step - 1));

  form.addEventListener('submit', async e => {
    e.preventDefault();
    if (step < 2) { if (validate()) show(step + 1); return; }
    const d = data();
    nextBtn.disabled = true; const label = nextBtn.innerHTML; nextBtn.textContent = 'Sending…';
    try {
      const r = await fetch('/api/enquiry', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(d) });
      const j = await r.json().catch(() => ({}));
      if (!r.ok || !j.ok) throw new Error(j.error || 'Send failed');
      done(d, j.reference, j.copy);
    } catch (err) {
      nextBtn.disabled = false; nextBtn.innerHTML = label;
      fallback(d, err.message);
    }
  });

  function links(d) {
    const b = brief(d), em = form.dataset.email, wa = form.dataset.whatsapp;
    return {
      wa: `https://wa.me/${wa}?text=${encodeURIComponent(b)}`,
      mail: `mailto:${em}?subject=${encodeURIComponent('Enquiry — ' + d.name)}&body=${encodeURIComponent(b)}`
    };
  }
  function fallback(d, msg) {
    const l = links(d), box = $('send-err');
    box.hidden = false;
    box.innerHTML = '';
    const p = document.createElement('p');
    p.textContent = (msg && msg !== 'Send failed' && msg.length < 140 ? msg + ' ' : "We couldn't send your enquiry just now. ") + 'Your answers are saved here. Send them another way:';
    const a = document.createElement('div'); a.className = 'alt-actions';
    a.innerHTML = `<a class="btn btn-line" href="${l.wa}" rel="noopener">Send via WhatsApp</a><a class="btn btn-line" href="${l.mail}">Send via email</a>`;
    box.append(p, a);
  }
  function done(d, ref, copy) {
    form.hidden = true;
    const r = $('result'); r.hidden = false;
    r.innerHTML = `<div class="result" tabindex="-1"><div class="badge"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="m5 12 5 5 9-10"/></svg></div>
      <h2>Thank you — we've received your enquiry.</h2>
      <p>Reference <span class="ref"></span>. <span class="copy">A copy has been sent to <strong class="em"></strong>. </span>We'll be in touch within one working day.</p>
      <p>Need us sooner? Message us on WhatsApp and quote your reference.</p>
      <div class="alt-actions"><a class="btn btn-primary" rel="noopener">Open WhatsApp</a><a class="btn btn-line" href="/services/">Browse services</a></div></div>`;
    r.querySelector('.ref').textContent = ref || '—';
    r.querySelector('.em').textContent = d.email;
    if (!copy) r.querySelector('.copy').remove();
    r.querySelector('.btn-primary').href = `https://wa.me/${form.dataset.whatsapp}?text=${encodeURIComponent('Hello, following up on enquiry ' + (ref || '') + ' (' + d.name + ').')}`;
    r.querySelector('.result').focus();
    r.scrollIntoView({ block: 'start', behavior: 'smooth' });
  }
})();
