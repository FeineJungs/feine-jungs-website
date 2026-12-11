/* Erzeugt public/wagyu.html (Eventseite feinejungs.de/wagyu) aus public/bar.html (feine-jungs-Seite).
   Nach JEDER Änderung an public/bar.html erneut ausführen:  node tools/wagyu-page.js
   Die Seite nutzt dasselbe Bundle wie die feine-jungs-Seite (Route "/wagyu"); über die Klasse
   html.fj-wagyu-page blendet wagyu-event.css alle Abschnitte außer „Erlebnisse“ aus.
   Kauf, Warenkorb und Kasse laufen damit unverändert direkt auf der Eventseite. */
const fs = require('fs'), path = require('path')
const root = path.join(__dirname, '..', 'public')
let h = fs.readFileSync(path.join(root, 'bar.html'), 'utf8')

function swap(re, to, label) {
  const n = (h.match(re) || []).length
  if (n !== 1) throw new Error(`wagyu-page: „${label}“ ${n}× gefunden statt 1×`)
  h = h.replace(re, to)
}

const TITLE = 'wagyu × champagne – 17. & 18.12.2026 im InfoTurm Stuttgart | feine jungs'
const DESC = 'Wagyu Tasting „Wagyu × Champagne“ der FEINE JUNGS GmbH: fünf Wagyu-Gänge aus 100 % Fullblood Wagyu, fünf prickelnde Begleiter im InfoTurm Stuttgart. Öffentlich oder als exklusives Firmenevent. Do 17.12. mit Champagner (ausverkauft), Fr 18.12. mit Champagner und Schaumwein (350 €).'
const URL = 'https://feinejungs.de/wagyu'
const IMG = 'https://feinejungs.de/media/og-wagyu.jpg'

swap(/<html lang="de">/, '<html lang="de" class="fj-wagyu-page">', 'html')
swap(/<meta name="description" content="[^"]*" \/>/, `<meta name="description" content="${DESC}" />`, 'description')
swap(/<meta name="theme-color" content="[^"]*" \/>/, '<meta name="theme-color" content="#341031" />', 'theme-color')
swap(/<title>[^<]*<\/title>\n<link rel="canonical" href="[^"]*" \/>\n(?:<!-- fj-og:start -->[\s\S]*?<!-- fj-og:end -->\n)?/, `<title>${TITLE}</title>
<link rel="canonical" href="${URL}" />
<meta property="og:type" content="website" />
<meta property="og:site_name" content="feine jungs" />
<meta property="og:locale" content="de_DE" />
<meta property="og:url" content="${URL}" />
<meta property="og:title" content="wagyu × champagne – Wagyu Tasting, 17. & 18. Dezember 2026, InfoTurm Stuttgart" />
<meta property="og:description" content="Wagyu Tasting der FEINE JUNGS GmbH. Fünf Wagyu-Gänge, fünf prickelnde Begleiter. Öffentlich oder als exklusives Firmenevent." />
<meta property="og:image" content="${IMG}" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:image:alt" content="wagyu × champagne" />
<meta name="twitter:card" content="summary_large_image" />`, 'title')
// Kein Start-Intro auf der Eventseite: direkt zum Event.
swap(/<link rel="preload" as="image" href="[^"]*" \/>\n/, '', 'preload')
swap(/<div id="fj-intro" aria-hidden="true">[\s\S]*?<\/div>\n<script>/, '<script>', 'intro')
// Inhalt für Suchmaschinen / ohne JavaScript
swap(/<div id="root">[\s\S]*<\/div><\/div>\n(?=<!-- fj-seo-faq:start -->|<\/body>)/, `<div id="root"><div style="max-width:860px;margin:0 auto;padding:40px 20px;font-family:Arial,sans-serif;color:#fef5e3;background:#341031;line-height:1.6">
<h1>wagyu × champagne – Wagyu trifft Perlage.</h1>
<p>Wagyu Tasting: fünf Wagyu-Gänge aus 100 % Fullblood Wagyu, fünf prickelnde Begleiter. Öffentlich im InfoTurm Stuttgart oder als exklusives Firmenevent. Fleischsommelier Luz meets feine jungs.</p>
<ul data-wx-on>
<li><strong>Donnerstag, 17.12.2026</strong> – mit Champagner: ausverkauft</li>
<li><strong>Freitag, 18.12.2026</strong> – mit einer Kuration aus Champagner und Schaumweinen: 350 € pro Person</li>
</ul>
<p data-wx-on>Preise inkl. MwSt. Plätze direkt online buchen und sicher bezahlen – die Bestätigung kommt per E-Mail. Auch als Geschenk buchbar.</p>
<p data-wx-off>Als exklusiver Abend für eure Gäste, privat oder als Firma: Termin und Gästezahl nach Wunsch, Angebot auf Anfrage. Der nächste öffentliche Termin folgt.</p>
<p>Eine Veranstaltung von LUZ SELECTION × FEINE JUNGS · <a href="/" style="color:#fef5e3">feinejungs.de</a> · <a href="/impressum" style="color:#fef5e3">Impressum</a> · <a href="/agb" style="color:#fef5e3">AGB</a> · <a href="/datenschutz" style="color:#fef5e3">Datenschutz</a></p>
</div></div>
`, 'root')
swap(/<!-- fj-seo-faq:start -->[\s\S]*?<!-- fj-seo-faq:end -->\n?/, '', 'faq')
swap(/<script type="application\/ld\+json" id="fj-bar-jsonld">[\s\S]*?<\/script>\n/, `<script type="application/ld+json" id="fj-wagyu-jsonld">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Event",
      "name": "Wagyu × Champagne – Wagyu Tasting",
      "description": "Exklusive Event-Reihe der FEINE JUNGS GmbH: Wagyu Tasting, öffentlich im InfoTurm Stuttgart oder als exklusives Firmenevent buchbar.",
      "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
      "eventStatus": "https://schema.org/EventScheduled",
      "startDate": "2026-12-18",
      "endDate": "2026-12-18",
      "url": "https://feinejungs.de/wagyu",
      "image": "${IMG}",
      "location": {
        "@type": "Place",
        "name": "InfoTurm Stuttgart",
        "address": {"@type": "PostalAddress", "addressLocality": "Stuttgart", "addressCountry": "DE"}
      },
      "organizer": {"@id": "https://feinejungs.de/#organization"},
      "offers": {
        "@type": "Offer",
        "price": "350",
        "priceCurrency": "EUR",
        "url": "https://feinejungs.de/wagyu",
        "availability": "https://schema.org/InStock"
      }
    },
    {
      "@type": "Service",
      "name": "Wagyu × Champagne als exklusives Firmenevent",
      "serviceType": "Wagyu Tasting",
      "url": "https://feinejungs.de/wagyu",
      "description": "Wagyu Tasting der Reihe Wagyu × Champagne, öffentlich oder als exklusives Firmenevent buchbar.",
      "provider": {
        "@type": ["LocalBusiness", "EventPlanner"],
        "@id": "https://feinejungs.de/#organization",
        "name": "FEINE JUNGS GmbH",
        "url": "https://feinejungs.de/",
        "telephone": "+49 177 7753688",
        "email": "hello@feinejungs.de",
        "address": {
          "@type": "PostalAddress",
          "streetAddress": "Weil der Städter Straße 12",
          "postalCode": "71272",
          "addressLocality": "Renningen",
          "addressCountry": "DE"
        }
      },
      "areaServed": ["Renningen", "Stuttgart", "Böblingen", "Sindelfingen", "Leonberg", "Ludwigsburg", "Region Stuttgart"]
    }
  ]
}
</script>
`, 'jsonld')

// Nach dem Abend (Klasse fj-wx-off, gesetzt in bar.html): Titel und Beschreibung ohne Termin und Preis.
swap(/<\/head>/, `<script>if(document.documentElement.classList.contains("fj-wx-off")){document.title="wagyu × champagne – exklusiv für eure Gäste | feine jungs";var m=document.querySelector('meta[name="description"]');m&&m.setAttribute("content","Fünf Wagyu-Gänge aus 100 % Fullblood Wagyu, fünf prickelnde Begleiter. Fleischsommelier Luz meets feine jungs. Als exklusiver Abend für eure Gäste, privat oder als Firma, auf Anfrage.")}</script>
</head>`, 'head-ende')

fs.writeFileSync(path.join(root, 'wagyu.html'), h)
console.log('public/wagyu.html geschrieben (' + h.length + ' Zeichen)')
