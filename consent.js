// Audio Custom · Google Analytics 4 with Consent Mode v2, loaded only after consent.
// Every consent type starts "denied". Accept grants analytics_storage only; ads stay denied.
// The choice is kept in localStorage ("ac-consent": "granted" | "denied").
// gtag.js is not requested at all until the visitor accepts.
(function () {
  var GA_ID = 'G-CY52CGH8DX'; // GA4 measurement ID: the only place to set it
  var KEY = 'ac-consent';

  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  window.gtag = gtag;
  gtag('consent', 'default', {
    analytics_storage: 'denied',
    ad_storage: 'denied',
    ad_user_data: 'denied',
    ad_personalization: 'denied',
    wait_for_update: 500
  });
  gtag('set', 'ads_data_redaction', true);

  var loaded = false;
  function loadGa() {
    if (loaded || !/^G-[A-Z0-9]+$/.test(GA_ID) || GA_ID === 'G-XXXXXXXXXX') return;
    loaded = true;
    gtag('consent', 'update', { analytics_storage: 'granted' });
    gtag('js', new Date());
    gtag('config', GA_ID, { allow_google_signals: false, allow_ad_personalization_signals: false });
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
    document.head.appendChild(s);
  }

  // Remove GA cookies after the visitor withdraws consent.
  function clearGaCookies() {
    document.cookie.split(';').forEach(function (c) {
      var name = c.split('=')[0].trim();
      if (name === '_ga' || name.indexOf('_ga_') === 0) {
        var host = location.hostname;
        ['', host, '.' + host, '.' + host.split('.').slice(-2).join('.')].forEach(function (d) {
          document.cookie = name + '=; Max-Age=0; path=/' + (d ? '; domain=' + d : '');
        });
      }
    });
  }

  function stored() {
    try { return localStorage.getItem(KEY); } catch (e) { return null; }
  }
  function store(v) {
    try { localStorage.setItem(KEY, v); } catch (e) { /* private mode: ask again next time */ }
  }

  // Sends an event only when analytics is on (gtag queues it until gtag.js has loaded).
  window.acTrack = function (name, params) {
    if (loaded) gtag('event', name, params || {});
  };

  var banner;
  function hideBanner() { if (banner) { banner.hidden = true; } }
  function showBanner(focus) {
    if (!banner) {
      banner = document.createElement('div');
      banner.className = 'consent';
      banner.setAttribute('role', 'region');
      banner.setAttribute('aria-label', 'Cookie consent');
      banner.innerHTML =
        '<p>We\'d like to use Google Analytics cookies to see which pages people visit. ' +
        'Nothing is sent until you accept. <a href="/privacy/#analytics">Privacy policy</a></p>' +
        '<div class="consent-actions">' +
        '<button type="button" class="btn btn-ghost" data-consent="denied">Reject</button>' +
        '<button type="button" class="btn btn-primary" data-consent="granted">Accept</button>' +
        '</div>';
      banner.addEventListener('click', function (e) {
        var b = e.target.closest('[data-consent]');
        if (!b) return;
        var v = b.getAttribute('data-consent');
        var was = stored();
        store(v);
        hideBanner();
        if (v === 'granted') {
          loadGa();
        } else {
          if (loaded) gtag('consent', 'update', { analytics_storage: 'denied' });
          clearGaCookies();
          // gtag.js already running on this page: reload to stop it (cookies are cleared again on load).
          if (was === 'granted' && loaded) location.reload();
        }
      });
      document.body.appendChild(banner);
    }
    banner.hidden = false;
    if (focus) banner.querySelector('button').focus({ preventScroll: true });
  }

  var choice = stored();
  if (choice === 'granted') loadGa();
  else if (choice === 'denied') clearGaCookies();

  function init() {
    if (choice !== 'granted' && choice !== 'denied') showBanner();
    document.querySelectorAll('[data-cookie-settings]').forEach(function (a) {
      a.addEventListener('click', function (e) { e.preventDefault(); showBanner(true); });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
