// Audio Custom · waitlist page: renders products from config.js and sends the form to Supabase.
(function () {
  const cfg = window.AC_WAITLIST;
  const form = document.getElementById('waitlist-form');
  if (!cfg || !form) return;

  const COUNTRIES = ['Afghanistan', 'Albania', 'Algeria', 'Andorra', 'Angola', 'Antigua and Barbuda', 'Argentina', 'Armenia', 'Australia', 'Austria', 'Azerbaijan', 'Bahamas', 'Bahrain', 'Bangladesh', 'Barbados', 'Belarus', 'Belgium', 'Belize', 'Benin', 'Bhutan', 'Bolivia', 'Bosnia and Herzegovina', 'Botswana', 'Brazil', 'Brunei', 'Bulgaria', 'Burkina Faso', 'Burundi', 'Cambodia', 'Cameroon', 'Canada', 'Cape Verde', 'Central African Republic', 'Chad', 'Chile', 'China', 'Colombia', 'Comoros', 'Congo', 'Costa Rica', 'Croatia', 'Cuba', 'Cyprus', 'Czechia', 'Democratic Republic of the Congo', 'Denmark', 'Djibouti', 'Dominica', 'Dominican Republic', 'Ecuador', 'Egypt', 'El Salvador', 'Equatorial Guinea', 'Eritrea', 'Estonia', 'Eswatini', 'Ethiopia', 'Fiji', 'Finland', 'France', 'Gabon', 'Gambia', 'Georgia', 'Germany', 'Ghana', 'Greece', 'Grenada', 'Guatemala', 'Guinea', 'Guinea-Bissau', 'Guyana', 'Haiti', 'Honduras', 'Hong Kong', 'Hungary', 'Iceland', 'India', 'Indonesia', 'Iran', 'Iraq', 'Ireland', 'Israel', 'Italy', 'Ivory Coast', 'Jamaica', 'Japan', 'Jordan', 'Kazakhstan', 'Kenya', 'Kiribati', 'Kosovo', 'Kuwait', 'Kyrgyzstan', 'Laos', 'Latvia', 'Lebanon', 'Lesotho', 'Liberia', 'Libya', 'Liechtenstein', 'Lithuania', 'Luxembourg', 'Madagascar', 'Malawi', 'Malaysia', 'Maldives', 'Mali', 'Malta', 'Marshall Islands', 'Mauritania', 'Mauritius', 'Mexico', 'Micronesia', 'Moldova', 'Monaco', 'Mongolia', 'Montenegro', 'Morocco', 'Mozambique', 'Myanmar', 'Namibia', 'Nauru', 'Nepal', 'Netherlands', 'New Zealand', 'Nicaragua', 'Niger', 'Nigeria', 'North Korea', 'North Macedonia', 'Norway', 'Oman', 'Pakistan', 'Palau', 'Palestine', 'Panama', 'Papua New Guinea', 'Paraguay', 'Peru', 'Philippines', 'Poland', 'Portugal', 'Puerto Rico', 'Qatar', 'Romania', 'Russia', 'Rwanda', 'Saint Kitts and Nevis', 'Saint Lucia', 'Saint Vincent and the Grenadines', 'Samoa', 'San Marino', 'Sao Tome and Principe', 'Saudi Arabia', 'Senegal', 'Serbia', 'Seychelles', 'Sierra Leone', 'Singapore', 'Slovakia', 'Slovenia', 'Solomon Islands', 'Somalia', 'South Africa', 'South Korea', 'South Sudan', 'Spain', 'Sri Lanka', 'Sudan', 'Suriname', 'Sweden', 'Switzerland', 'Syria', 'Taiwan', 'Tajikistan', 'Tanzania', 'Thailand', 'Timor-Leste', 'Togo', 'Tonga', 'Trinidad and Tobago', 'Tunisia', 'Turkey', 'Turkmenistan', 'Tuvalu', 'Uganda', 'Ukraine', 'United Arab Emirates', 'United Kingdom', 'United States', 'Uruguay', 'Uzbekistan', 'Vanuatu', 'Vatican City', 'Venezuela', 'Vietnam', 'Yemen', 'Zambia', 'Zimbabwe'];

  const el = (tag, attrs, text) => {
    const n = document.createElement(tag);
    Object.entries(attrs || {}).forEach(([k, v]) => {
      if (v === null || v === undefined || v === false) return;
      if (k === 'className') n.className = v; else n.setAttribute(k, v === true ? '' : v);
    });
    if (text !== undefined) n.textContent = text;
    return n;
  };
  const badge = (status) => el('span', { className: 'card-status' + (status === 'in-progress' ? ' status-soon' : status === 'planned' ? ' status-planned' : '') }, cfg.statusLabels[status] || status);

  // ---- product cards
  const cards = document.getElementById('wl-cards');
  cfg.products.forEach((p) => {
    const card = el('article', { className: 'wl-card', id: 'product-' + p.id });
    card.append(badge(p.status));
    const h3 = el('h3');
    if (p.url) h3.append(el('a', { href: p.url }, p.name)); else h3.textContent = p.name;
    card.append(h3, el('p', {}, p.note));
    const actions = el('div', { className: 'wl-card-actions' });
    const pick = el('a', { href: '?product=' + encodeURIComponent(p.id) + '#join', className: 'text-link', 'data-product': p.id }, 'Join the waitlist →');
    actions.append(pick);
    if (p.url) actions.append(el('a', { href: p.url, className: 'wl-more' }, 'Product page'));
    card.append(actions);
    cards.append(card);
  });

  // ---- product checkboxes
  const box = document.getElementById('wl-products');
  cfg.products.forEach((p) => {
    const label = el('label', { className: 'wl-check' });
    const input = el('input', { type: 'checkbox', name: 'products', value: p.id });
    const txt = el('span');
    txt.append(el('strong', {}, p.name), ' ', badge(p.status));
    label.append(input, txt);
    box.append(label);
  });

  // ---- countries
  const sel = form.elements.country;
  COUNTRIES.forEach((c) => sel.append(el('option', { value: c }, c)));

  // ---- ?product=<id>
  const params = new URLSearchParams(location.search);
  const wanted = (params.get('product') || '').trim().toLowerCase();
  const known = cfg.products.some((p) => p.id === wanted);
  const selectProduct = (id) => {
    const cb = form.querySelector('input[name="products"][value="' + CSS.escape(id) + '"]');
    if (cb) cb.checked = true;
  };
  if (known) selectProduct(wanted);
  cards.addEventListener('click', (e) => {
    const a = e.target.closest('a[data-product]');
    if (!a) return;
    e.preventDefault();
    selectProduct(a.dataset.product);
    history.replaceState(null, '', '?product=' + encodeURIComponent(a.dataset.product) + '#join');
    document.getElementById('join').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
    form.elements.name.focus({ preventScroll: true });
  });

  const sourceValue = () => {
    const parts = [];
    const p = (new URLSearchParams(location.search).get('product') || '').trim().toLowerCase();
    if (cfg.products.some((x) => x.id === p)) parts.push('product=' + p);
    if (document.referrer) {
      try {
        const r = new URL(document.referrer);
        if (r.host !== location.host || !parts.length) parts.push('ref=' + r.host + r.pathname);
      } catch (_) { /* ignore */ }
    }
    return (parts.join('; ') || 'direct').slice(0, 300);
  };

  // ---- validation
  const status = document.getElementById('wl-status');
  const btn = form.querySelector('button[type="submit"]');
  const btnLabel = btn.textContent;
  const loadedAt = Date.now();
  let sending = false;

  const fieldError = (name, msg) => {
    const slot = form.querySelector('[data-error-for="' + name + '"]');
    const field = form.querySelector('[data-field="' + name + '"]');
    if (slot) slot.textContent = msg || '';
    if (field) field.classList.toggle('has-error', !!msg);
    form.querySelectorAll('[name="' + name + '"]').forEach((i) => {
      if (msg) i.setAttribute('aria-invalid', 'true'); else i.removeAttribute('aria-invalid');
    });
  };
  const showStatus = (kind, msg) => {
    status.className = 'wl-status ' + kind;
    status.textContent = msg;
    status.hidden = !msg;
  };

  const collect = () => {
    const f = form.elements;
    return {
      name: f.name.value.trim(),
      email: f.email.value.trim(),
      products: Array.from(form.querySelectorAll('input[name="products"]:checked')).map((i) => i.value),
      other_request: f.other_request.value.trim(),
      country: f.country.value,
      quantity: parseInt(f.quantity.value, 10),
      notes: f.notes.value.trim(),
      consent: f.consent.checked,
    };
  };

  const validate = (d) => {
    const errs = {};
    if (!d.name) errs.name = 'Please enter your name.';
    else if (d.name.length > 120) errs.name = 'Please keep the name under 120 characters.';
    if (!d.email) errs.email = 'Please enter your email address.';
    else if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(d.email) || d.email.length > 254) errs.email = 'This email address doesn’t look right.';
    if (!d.products.length && !d.other_request) errs.products = 'Pick at least one product, or tell us what you need below.';
    if (d.other_request.length > 1000) errs.other_request = 'Please keep this under 1000 characters.';
    if (!d.country) errs.country = 'Please choose your country.';
    if (!Number.isInteger(d.quantity) || d.quantity < 1 || d.quantity > 100) errs.quantity = 'Quantity must be a whole number from 1 to 100.';
    if (d.notes.length > 2000) errs.notes = 'Please keep the notes under 2000 characters.';
    if (!d.consent) errs.consent = 'Please tick the box so we can email you.';
    return errs;
  };

  const FIELDS = ['name', 'email', 'products', 'other_request', 'country', 'quantity', 'notes', 'consent'];
  // Clear a field's error while the person edits it (not on blur: the layout
  // shift on blur would move the submit button away from a pending click).
  const clearOnEdit = (e) => {
    const n = e.target.name;
    if (!n) return;
    if (n === 'products' || n === 'other_request') fieldError('products', '');
    fieldError(n, '');
  };
  form.addEventListener('input', clearOnEdit);
  form.querySelectorAll('select, input[type="checkbox"]').forEach((i) => i.addEventListener('change', clearOnEdit));

  const succeed = () => {
    form.hidden = true;
    const done = document.getElementById('wl-done');
    done.hidden = false;
    done.focus();
  };

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    if (sending) return;
    showStatus('', '');

    // Honeypot or an inhumanly fast submit: pretend it worked, send nothing.
    if (form.elements.website.value || Date.now() - loadedAt < 2500) { succeed(); return; }

    const d = collect();
    const errs = validate(d);
    FIELDS.forEach((k) => fieldError(k, errs[k]));
    const first = FIELDS.find((k) => errs[k]);
    if (first) {
      showStatus('error', 'Please check the highlighted fields.');
      const target = form.querySelector('[name="' + (first === 'products' ? 'products' : first) + '"]');
      if (target) target.focus();
      return;
    }

    if (!cfg.supabaseUrl || !cfg.supabaseAnonKey) {
      showStatus('error', 'The waitlist is not connected yet. Please email us at custom@audiocustom.pl.');
      return;
    }

    sending = true;
    btn.disabled = true;
    btn.textContent = 'Sending…';
    form.setAttribute('aria-busy', 'true');

    const body = {
      name: d.name,
      email: d.email,
      products: d.products,
      other_request: d.other_request || null,
      country: d.country,
      quantity: d.quantity,
      notes: d.notes || null,
      consent: true,
      source: sourceValue(),
    };
    const headers = {
      apikey: cfg.supabaseAnonKey,
      'Content-Type': 'application/json',
      Prefer: 'return=minimal',
    };
    // Legacy anon keys are JWTs and go in Authorization too; sb_publishable_ keys don't.
    if (!cfg.supabaseAnonKey.startsWith('sb_')) headers.Authorization = 'Bearer ' + cfg.supabaseAnonKey;

    try {
      const ctrl = new AbortController();
      const timer = setTimeout(() => ctrl.abort(), 15000);
      const res = await fetch(cfg.supabaseUrl.replace(/\/$/, '') + '/rest/v1/waitlist_signups', {
        method: 'POST', headers, body: JSON.stringify(body), signal: ctrl.signal,
      });
      clearTimeout(timer);
      if (res.ok) {
        // GA4 key event; sent only if the visitor accepted analytics (consent.js). No personal data.
        if (window.acTrack) {
          window.acTrack('generate_lead', {
            lead_source: 'waitlist',
            products: d.products.join(',') || (d.other_request ? 'other' : ''),
            product_count: d.products.length,
          });
        }
        succeed();
        return;
      }
      let info = {};
      try { info = await res.json(); } catch (_) { /* ignore */ }
      if (String(info.message || '').includes('waitlist_rate_limited')) {
        showStatus('error', 'You’ve already joined a few times today with this email address. We have your details, and we’ll be in touch.');
      } else if (info.code === '23514' || res.status === 400) {
        showStatus('error', 'Something in the form wasn’t accepted. Please check your details and try again.');
      } else {
        showStatus('error', 'Sorry, we couldn’t save your sign-up (error ' + res.status + '). Please try again in a moment, or email us at custom@audiocustom.pl.');
      }
    } catch (err) {
      showStatus('error', 'We couldn’t reach the server. Check your connection and try again, or email us at custom@audiocustom.pl.');
    } finally {
      sending = false;
      btn.disabled = false;
      btn.textContent = btnLabel;
      form.removeAttribute('aria-busy');
    }
  });
})();
