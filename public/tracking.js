/* FEINE JUNGS – optionale Werbe-Messung (Google Ads + Meta-Pixel)
   Ralph trägt hier die echten Kennungen ein. Solange ein Wert leer oder ein Platzhalter ist,
   wird nichts geladen und nichts gesendet – auch kein Request an Google oder Meta.
   Geladen wird nur nach Einwilligung im Cookie-Banner („Alle akzeptieren“), analog zu GA4
   (Schlüssel fj-consent-v2 in consent-base.js).
   Sobald eine Kennung aktiv ist, den Abschnitt in der Datenschutzerklärung prüfen.
   Formular-Erfolg ruft window.fjTrackInquiry() auf (Anfrage-Dialog, /weihnachtsfeier, /gluehwein). */
(function () {
  var CFG = window.FJ_TRACKING = {
    /* Google Ads Conversion ID, Format AW- und Ziffern, z. B. 'AW-1234567890'. */
    googleAdsId: 'AW-XXXXXXXXX',
    /* Conversion-Label aus Google Ads zum Ereignis „Anfrage gesendet“. Leer = kein Conversion-Event. */
    googleAdsConversionLabel: '',
    /* Meta-Pixel-ID, nur Ziffern, z. B. '123456789012345'. */
    metaPixelId: ''
  };

  function adsId() {
    return /^AW-\d{5,}$/.test(String(CFG.googleAdsId || '').trim()) ? String(CFG.googleAdsId).trim() : '';
  }
  function adsLabel() {
    var v = String(CFG.googleAdsConversionLabel || '').trim();
    if (!v || /platzhalter|todo|xxx/i.test(v) || /^(AW-)?X+$/i.test(v)) return '';
    return /^[A-Za-z0-9_-]{8,}$/.test(v) ? v : '';
  }
  function pixelId() {
    var v = String(CFG.metaPixelId || '').trim();
    return /^\d{8,20}$/.test(v) ? v : '';
  }
  function consentGranted() {
    try { return localStorage.getItem('fj-consent-v2') === 'granted'; } catch (e) { return false; }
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
    var aw = adsId(), label = adsLabel(), px = pixelId();
    if (!aw && !px) return;
    lastFire = now;
    if (aw && label && window.gtag) {
      window.gtag('event', 'conversion', { send_to: aw + '/' + label });
    }
    if (px && window.fbq) window.fbq('track', 'Lead');
  };

  document.addEventListener('fj-consent-granted', load);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', load);
  else load();
})();
