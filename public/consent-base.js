/* feine jungs – Cookie-Einwilligung, Google Analytics (nur nach Zustimmung), Rechtstexte */
(function(){
  var GA_ID='G-PYN5JWD7T4', KEY='fj-consent-v3';
  window.dataLayer=window.dataLayer||[];
  window.gtag=window.gtag||function(){dataLayer.push(arguments);};
  function loadGA(){
    if(window.__fjGaLoaded)return; window.__fjGaLoaded=true;
    var s=document.createElement('script'); s.async=true;
    s.src='https://www.googletagmanager.com/gtag/js?id='+GA_ID; document.head.appendChild(s);
    gtag('js',new Date()); gtag('config',GA_ID,{anonymize_ip:true});
  }
  window.fjLoadAnalytics=loadGA;
  /* Widerruf: Messung sofort abschalten und Analyse-Cookies (_ga, _ga_*) löschen */
  function stopGA(){
    window['ga-disable-'+GA_ID]=true;
    var host=location.hostname, doms=['', host, '.'+host, '.'+host.split('.').slice(-2).join('.')];
    document.cookie.split(';').forEach(function(x){
      var n=x.split('=')[0].trim(); if(!/^_ga(_|$)/.test(n))return;
      doms.forEach(function(dm){ document.cookie=n+'=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/'+(dm?'; domain='+dm:''); });
    });
  }
  window.fjStopAnalytics=stopGA;
  /* Entscheidung gilt 12 Monate, danach wird einmal neu gefragt (Zustimmung und Ablehnung gleich).
     Ältere Entscheidungen ohne Datum bekommen beim ersten Besuch das heutige Datum. */
  var KEY_AT=KEY+'-at', MAX_AGE=365*24*60*60*1000;
  var stored=null; try{stored=localStorage.getItem(KEY);}catch(e){}
  if(stored==='granted'||stored==='denied'){
    try{
      var at=parseInt(localStorage.getItem(KEY_AT),10);
      if(!at){localStorage.setItem(KEY_AT,String(Date.now()));}
      else if(Date.now()-at>MAX_AGE){localStorage.removeItem(KEY);localStorage.removeItem(KEY_AT);stored=null;stopGA();}
    }catch(e){}
  }
  if(stored==='granted')loadGA(); else if(stored==='denied')window['ga-disable-'+GA_ID]=true;

  var css='.fj-cc{position:fixed;left:16px;right:16px;bottom:16px;z-index:1200;max-width:760px;margin:0 auto;background:#fff;color:#20231f;border:1px solid #d9dfda;border-top:3px solid #f45d00;box-shadow:0 18px 50px rgba(20,30,20,.28);padding:22px 24px;font-family:"DM Sans",Arial,sans-serif;display:none;opacity:0;transform:translateY(14px);transition:opacity .4s cubic-bezier(.23,1,.32,1),transform .4s cubic-bezier(.23,1,.32,1)}'
   +'.fj-cc.show{display:block}.fj-cc.in{opacity:1;transform:none}'
   +'.fj-cc p{margin:0 0 16px;font-size:14px;line-height:1.6;color:#20231f}.fj-cc b{font-family:"Instrument Sans",Arial,sans-serif;font-weight:600;font-size:16px;display:block;margin-bottom:4px;color:#20231f}'
   +'.fj-cc b i{font-style:normal;color:#f45d00}.fj-cc a{color:#31513a;text-decoration:underline}'
   +'.fj-cc-btns{display:flex;gap:10px;flex-wrap:wrap}'
   +'.fj-cc button{flex:1 1 180px;min-height:48px;padding:0 18px;border:1px solid #606b55;background:#fff;color:#31513a;font:600 11px "IBM Plex Mono",monospace;letter-spacing:.1em;text-transform:uppercase;cursor:pointer;transition:background .2s,color .2s}'
   +'.fj-cc button:hover{background:#eef1ec}.fj-cc button.pri{background:#606b55;border-color:#606b55;color:#fff}.fj-cc button.pri:hover{background:#f45d00;border-color:#f45d00}'
   +'body.fj-intro-on .fj-cc{visibility:hidden}';
  function build(){
    if(document.getElementById('fjCookie'))return document.getElementById('fjCookie');
    var st=document.createElement('style'); st.textContent=css; document.head.appendChild(st);
    var d=document.createElement('div'); d.className='fj-cc'; d.id='fjCookie';
    d.setAttribute('role','dialog'); d.setAttribute('aria-live','polite'); d.setAttribute('aria-label','Cookie-Einwilligung');
    d.innerHTML='<p><b>Kurz gefragt<i>.</i></b>Wir würden gerne messen, wie unsere Seite genutzt wird (Google Analytics), und bei einer abgeschickten Anfrage erfassen, ob sie über eine Google-Anzeige kam (Google Ads). Beides ist freiwillig – ohne „Alle akzeptieren“ wird nichts davon geladen. Notwendige Speicherungen (z. B. euer Warenkorb) bleiben unberührt. Details in der <a href="/datenschutz">Datenschutzerklärung</a>.</p>'
      +'<div class="fj-cc-btns"><button type="button" id="fjCcNo">Nur notwendige</button><button type="button" class="pri" id="fjCcYes">Alle akzeptieren</button></div>';
    document.body.appendChild(d);
    function decide(v){ try{localStorage.setItem(KEY,v);localStorage.setItem(KEY_AT,String(Date.now()));}catch(e){} d.classList.remove('in'); setTimeout(function(){d.classList.remove('show');},400); if(v==='granted'){window['ga-disable-'+GA_ID]=false;if(window.fjAllowAds)window.fjAllowAds();loadGA();document.dispatchEvent(new Event('fj-consent-granted'));} else {stopGA();if(window.fjStopAds)window.fjStopAds();} }
    d.querySelector('#fjCcYes').addEventListener('click',function(){decide('granted');});
    d.querySelector('#fjCcNo').addEventListener('click',function(){decide('denied');});
    return d;
  }
  function show(){ var d=build(); d.classList.add('show'); requestAnimationFrame(function(){requestAnimationFrame(function(){d.classList.add('in');});}); }
  window.fjConsentOpen=show;
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[href="#cookie-einstellungen"]'); if(!a)return;
    e.preventDefault(); show();
  },true);
  function init(){
    if(stored!=='granted'&&stored!=='denied')show();
    /* Impressum/Datenschutz der App auf die vollständigen Rechtstexte umleiten */
    document.addEventListener('click',function(e){
      var b=e.target.closest&&e.target.closest('button'); if(!b)return;
      var t=(b.textContent||'').trim().toLowerCase(), url=null;
      if(t==='datenschutz'||t==='datenschutzhinweise')url='/datenschutz';
      else if(t==='impressum')url='/impressum';
      if(!url)return;
      e.preventDefault(); e.stopPropagation();
      if(b.closest('[role=dialog]'))window.open(url,'_blank','noopener'); else location.href=url;
    },true);
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init); else init();


  /* Headline-Punkte: gleicher Abstand ueberall, Orange nur beim Schlusspunkt von H1/H2 */
  (function(){
    var st=document.createElement('style');
    st.textContent='main h1 .op,main h2 .op,main h3 .op{color:inherit!important}main h1 .op.op-end,main h2 .op.op-end{color:#f45d00!important}.op,.hero .orange-period{display:inline!important;vertical-align:baseline!important;line-height:inherit!important;position:static!important;transform:none!important}';
    document.head.appendChild(st);
    function mark(){
      document.querySelectorAll('main h1,main h2').forEach(function(h){
        var ops=h.querySelectorAll('.op'); if(!ops.length)return;
        var last=ops[ops.length-1], ends=/\.\s*$/.test(h.textContent||'');
        ops.forEach(function(o){ if(o!==last||!ends)o.classList.remove('op-end'); });
        if(ends)last.classList.add('op-end');
      });
    }
    var t=null; function soon(){ clearTimeout(t); t=setTimeout(mark,60); }
    function start(){ mark(); new MutationObserver(soon).observe(document.body,{childList:true,subtree:true}); }
    if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start); else start();
  })();
})();
