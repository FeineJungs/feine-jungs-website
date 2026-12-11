/* FEINE JUNGS – Werbe-Messung
   Google Ads, Konto 370-180-7980, Conversion „Lead-Formular senden“ (SUBMIT_LEAD_FORM).
   gtag lädt nur nach „Alle akzeptieren“ (Schlüssel fj-consent-v3, dieselbe Schwelle wie GA4
   in consent-base.js). Eine erfolgreiche Anfrage ruft fjTrackInquiry() auf und sendet
   gtag('event','conversion',{send_to:'AW-18225926550/xFhzCPTh5LscEJaj5vJD'}).
   Meta-Pixel: keine ID hinterlegt, bleibt aus. Es wird kein Meta-Skript geladen. */
(function () {
  var CFG = window.FJ_TRACKING = {
    googleAdsId: 'AW-18225926550',
    /* Voller send_to der aktiven Conversion-Aktion. Leer oder ungültig = kein Conversion-Event. */
    googleAdsSendTo: 'AW-18225926550/xFhzCPTh5LscEJaj5vJD',
    /* Meta-Pixel-ID, nur Ziffern. Leer = aus. */
    metaPixelId: ''
  };

  function adsId() {
    return /^AW-\d{5,}$/.test(String(CFG.googleAdsId || '').trim()) ? String(CFG.googleAdsId).trim() : '';
  }
  function adsSendTo() {
    var v = String(CFG.googleAdsSendTo || '').trim();
    var id = adsId();
    if (!id || v.indexOf(id + '/') !== 0) return '';
    return /^AW-\d{5,}\/[A-Za-z0-9_-]{8,}$/.test(v) ? v : '';
  }
  function pixelId() {
    var v = String(CFG.metaPixelId || '').trim();
    return /^\d{8,20}$/.test(v) ? v : '';
  }
  function consentGranted() {
    try { return localStorage.getItem('fj-consent-v3') === 'granted'; } catch (e) { return false; }
  }

  function loadMeta(id) {
    if (window.fbq) return;
    /* Standard-Snippet, nur nach Einwilligung und nur mit gültiger ID. Kein <noscript>-Pixel. */
    !function (f, b, e, v, n, t, s) {
      if (f.fbq) return;
      n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
      if (!f._fbq) f._fbq = n;
      n.push = n; n.loaded = !0; n.version = '2.0'; n.queue = [];
      t = b.createElement(e); t.async = !0; t.src = v;
      s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s);
    }(window, document, 'script', 'https://connect.facebook.net/en_US/fbevents.js');
    window.fbq('init', id);
    window.fbq('track', 'PageView');
  }

  window.fjStopAds = function () { window.__fjAdsStopped = true; };
  window.fjAllowAds = function () { window.__fjAdsStopped = false; };

  function load() {
    if (window.__fjAdsStopped || !consentGranted()) return;
    var aw = adsId(), px = pixelId();
    if (!aw && !px) return;
    if (window.__fjAdsLoaded) return;
    window.__fjAdsLoaded = true;
    if (aw) {
      window.dataLayer = window.dataLayer || [];
      window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
      var s = document.createElement('script');
      s.async = true;
      s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(aw);
      document.head.appendChild(s);
      window.gtag('js', new Date());
      window.gtag('config', aw);
    }
    if (px) loadMeta(px);
  }
  window.fjLoadAds = load;

  /* Anfrage erfolgreich abgeschickt. Ohne Einwilligung oder ohne echte IDs ein No-Op. */
  var lastFire = 0;
  window.fjTrackInquiry = function () {
    if (window.__fjAdsStopped || !consentGranted()) return;
    var now = Date.now();
    if (now - lastFire < 4000) return;
    load();
    var sendTo = adsSendTo(), px = pixelId();
    if (!sendTo && !px) return;
    lastFire = now;
    if (sendTo && window.gtag) {
      window.gtag('event', 'conversion', { send_to: sendTo });
    }
    if (px && window.fbq) window.fbq('track', 'Lead');
  };

  document.addEventListener('fj-consent-granted', load);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', load);
  else load();
})();
