# feine-jungs-website

Quelle der Website **feinejungs.de** (FEINE JUNGS GmbH). Dieses Repository ist der maßgebliche Stand: Was auf `main` liegt, ist live.

## Veröffentlichen

- Vercel-Projekt `feinejungs-website` (Framework „Other“, **kein Build-Schritt**). Vercel liefert den Ordner `public/` als
  Website-Wurzel aus und wendet `vercel.json` an (Rewrites, Header). `build.js` gibt nur eine Zeile aus.
- **Jeder Merge auf `main` wird automatisch als Produktion bereitgestellt** und auf feinejungs.de und www.feinejungs.de gelegt.
- Jeder andere Zweig bekommt eine Vorschau-Adresse
  (`feinejungs-website-git-<zweig>-feinejungs-projects.vercel.app`, Zugriff nur mit Vercel-Anmeldung oder Freigabelink).
- Arbeitsweise: Änderung auf einem Zweig (bisher `wagyu-v3-vorschau`) → Vorschau prüfen → Pull Request → Merge → feinejungs.de prüfen.
- Zurück: In Vercel unter *Deployments* die vorige Produktions-Bereitstellung wählen → *Instant Rollback*.

## Aufbau

| Pfad | Inhalt |
|---|---|
| `public/index.html` | Startseite **feinejungs.de**: Auswahl der drei Marken (feine jungs → `/bar`, People Places Studio → peopleplaces.studio, wagyu × champagne → `/wagyu`). Eigenständige Seite ohne Bundle, ohne Cookies. Jede Kachel hat eine eigene Bewegung (feine jungs: orange Tresen-Linie, die Buchstaben setzen sich einzeln darauf; People Places Studio: Balken decken den Schriftzug auf; wagyu × champagne: Gläser füllen sich), einmal pro Besuch: beim Laden kurz nacheinander, am Handy beim Scrollen ins Bild; mit „weniger Bewegung“ im Gerät oder ohne JavaScript steht alles sofort fertig da. Das Wagyu-Zeichen und der feine-jungs-Schriftzug sind dafür inline eingebettet (gleiche Pfade wie `wagyu/bildmarke.svg` und `media/csFvtthkGIvZbBJQ.svg`). Ein Skript im Kopf leitet Zahlungsrückkehr (`?bestellung=`, `?buchung=`) und alte Sprungmarken (`#anfrage` …) nach `/bar` weiter. Solange Tickets verkauft werden, zeigt die Wagyu-Kachel immer sichtbar den Termin (`.wx-when`) und den Knopf „Jetzt Tickets sichern“ und führt direkt in den Ticket-Dialog (`data-ticket` an der Kachel, das Skript am Seitenende setzt es als Ziel) |
| `public/bar.html` | feine-jungs-Seite **feinejungs.de/bar** (bis Dezember 2026 die Startseite): lädt das kompilierte Preact-Bundle (`j/`) und das CSS (`c/`), enthält kleine CSS-Ergänzungen im `<style>`-Block |
| `public/j/00–03.txt` | Bundle der feine-jungs-Seite (minifiziertes JavaScript, Routen `/`, `/bar`, `/weihnachtsfeier`, `/wagyu`), in 4 Teile zerlegt; der Lader in `bar.html` setzt sie zusammen |
| `public/c/00–04.txt` | Tailwind-CSS der feine-jungs-Seite, ebenfalls zerlegt |
| `public/wagyu.html` | Eventseite **feinejungs.de/wagyu** (`/wagyu-x-champagne` leitet dorthin weiter): wird von `tools/wagyu-page.js` aus `bar.html` erzeugt, gleiches Bundle (Route `/wagyu`), zeigt nur den Wagyu-Abschnitt; Buchung direkt auf der Seite, Direktlink zum Dialog: `/wagyu?event=2026-12-17` bzw. `…-18` |
| `public/*.html` | Unterseiten: `weihnachtsfeier`, `gluehwein` (auch `/afterwork`), `einloesen`, `widerruf`, `agb`, `impressum`, `datenschutz`. `eventagentur.html` liegt noch im Ordner, `/eventagentur` leitet aber auf peopleplaces.studio weiter (`vercel.json`). |
| Saison Weihnachtsfeier und Glühwein | Beide sind nur vom **1.11. bis 23.12.** (deutsche Zeit) sichtbar und schalten sich jedes Jahr von selbst ab und wieder an (Datumsprüfung im Browser, kein Deploy nötig). Außerhalb der Saison leiten `/weihnachtsfeier`, `/gluehwein` und `/afterwork` auf `/bar` um; auf `/bar` verschwinden der Weihnachtsfeier-Hinweis und beide Pakete im Buchungsformular. Stellen: Kopf von `weihnachtsfeier.html`, `gluehwein.html` und `bar.html` (`fj-xmas-off`, `data-xmas`) sowie `fjXo` im Bundle. Jahreszahl und Dezember-Kontingent auf der Seite folgen dem laufenden Jahr; das Kontingent im Bezahlsystem (`public-booking-v3`, `2026-12`) ist noch fest auf 2026. Die Frühbucher-Aktion (−20 % bis 31.10.2026) ist entfernt. |
| `public/robots.txt`, `sitemap.xml`, `llms.txt` | Crawler- und KI-Dateien an der Website-Wurzel. `sitemap.xml` listet die indexierbaren öffentlichen Routen. `llms.txt` fasst Unternehmen, drei Marken, Region und Kontakt zusammen. |
| `public/tracking.js` | Google Ads Conversion `AW-18225926550` (Aktion „Lead-Formular senden“). gtag lädt nur nach „Alle akzeptieren“ (`fj-consent-v3`, wie GA4); `fjTrackInquiry()` sendet dann `send_to: AW-18225926550/xFhzCPTh5LscEJaj5vJD`. Meta-Pixel bleibt ohne ID aus. |
| wagyu × champagne nach dem Abend | Ab 19.12.2026 (Datum in Europe/Berlin) schaltet die Seite von selbst vom Ticketverkauf auf „exklusiver Abend auf Anfrage“: Startseiten-Kachel, Angebotskarte, Terminliste, `/wagyu` und das Paket im Formular (Firma und Privat, Anfrage über `anfrage.js`). Ticket-Dialog, Direktlink `?event=` und gespeicherte Wagyu-Warenkörbe sind dann aus. Für einen neuen Termin: Daten und Preise im Bundle (`kr`, `fjWp`, Texte) und das Stichdatum an drei Stellen anpassen (`fjWo` im Bundle, Kopf-Skript in `bar.html`, Kopf-Skript in `index.html`); in der Startseiten-Kachel (`index.html`) außerdem Terminzeile `.wx-when`, Preis in der Liste und den Ticket-Link `data-ticket`; Titel und Vorschautexte in `tools/wagyu-page.js`. Ist ein Termin vor dem Stichdatum ausverkauft, Terminzeile, Knopf und `data-ticket` in der Kachel von Hand anpassen (die Startseite fragt keine Verfügbarkeit ab). |
| Marken getrennt | Auf `/bar` blendet ein Stilblock in `bar.html` den Eventagentur-Block und den großen Wagyu-Block aus; beide stecken weiter im Bundle, weil `/wagyu` denselben Baustein nutzt. Gutscheine (`#gutscheine`) und die Wagyu-Karte bei den Angeboten bleiben auf `/bar`. |
| `public/broschuere.html`, `public/broschuere/` | Broschüre **feinejungs.de/broschuere** (Link im Fußbereich der Startseite): Seiten als Bilder (`seite-1…5.webp`) und `feine-jungs-broschuere.pdf` zum Herunterladen. Quelle ist das Design-Artifact „feine jungs – Broschüre“; bei Änderungen Bilder und PDF neu erzeugen und ersetzen |
| `public/consent.js`, `consent-base.js` | Cookie-Einwilligung, Fußbereich und Feinschliff der Unterseiten (u. a. Tanz-am-Berg-Bilder, KI-Hinweis) |
| `public/checkout.js`, `anfrage.js` | Gutschein-/Warenkorb-Kasse und Anfrageformular |
| `public/wagyu-checkout.js` | Wagyu-Kasse v3 (Plätze für „wagyu × champagne“, Zahlung über Mollie) |
| `public/wagyu/` | Wagyu-Abschnitt im Event-Stil: `wagyu-event.css`, `wagyu-theme.js` (Kaufdialoge im Wagyu-Stil), Schriften, Bildmarke |
| `public/fonts/` | Schriften lokal (keine Google-Fonts-Anfragen) |
| `public/media/` | Bilder und Videos lokal (Logos, Stall, Tanz am Berg, ehemalige Manus-CDN-Dateien) |

Es gibt **keinen TSX-Quellcode** der feine-jungs-Seite in diesem Repository; Änderungen an ihr werden direkt im Bundle gemacht.

**Rückkehr von der Zahlung:** Das Backend schickt Kundinnen und Kunden nach der Zahlung auf `https://feinejungs.de/?bestellung=…` bzw. `/?buchung=…` (fest in den Edge Functions). Diese Adressen leitet `vercel.json` und zusätzlich das Skript in `index.html` nach `/bar` weiter, wo Dankes-Popup und Kasse laufen. Beides nicht entfernen, solange das Backend auf `/` zurückleitet.

## feine-jungs-Seite ändern (Bundle)

1. `public/j/00–03.txt` der Reihe nach zu einer Datei zusammenfügen.
2. Gezielt ersetzen (Text oder Element-Aufruf `t("…",{…})`); jede Fundstelle muss **genau einmal** vorkommen.
3. Wieder in 4 etwa gleich große Teile zerlegen und mit `node --check` die zusammengefügte Datei prüfen.
4. In `public/bar.html` die Version im Lader hochzählen (`?v=local-N`), sonst liefern Browser-Caches den alten Stand.
5. **Danach immer `node tools/wagyu-page.js` ausführen**, damit die Eventseite `public/wagyu.html` denselben Stand hat.
6. Bei geänderten CSS/JS-Dateien unter `public/wagyu/` bzw. `wagyu-checkout.js` ebenso den `?v=`-Parameter in `bar.html` erhöhen.

## Kasse und Backend

- Backend ist Supabase (Edge Functions, Datenbank); Zahlungen laufen über Mollie. Schlüssel liegen **nicht** in diesem Repository.
- `wagyu-checkout.js`: Auf feinejungs.de/www spricht die Kasse mit der Produktion (`LIVE_ENABLED = true`).
  Auf Vorschau-Adressen und `localhost` spricht sie mit dem Supabase-**Testprojekt** ohne Zahlungsanbieter
  (Hinweis „Vorschau / Testsystem“ im Dialog) – dort entsteht keine Bezahlseite und kein echter Kauf.
- `/widerruf`: elektronische Widerrufsfunktion nach § 356a BGB (Edge Function `public-withdrawal`, Eingangsbestätigung per Mail).
- Rabattcodes (WXC-…) im Wagyu-Warenkorb: bis zu **zwei** je Bestellung, ihre Nachlässe addieren sich je Ticket. Jeder Code wird einzeln über
  `wagyu-promo-check` geprüft. Beim Kauf gehen zwei Codes in Kurzform im Feld `voucher_code` an die Kasse: `WXC-` + die 8 Zeichen des ersten
  + die 8 Zeichen des zweiten Codes, ohne Bindestriche (genau 20 Zeichen – mehr reicht `wagyu-cart` in diesem Feld nicht durch).
  Verbindlich gerechnet und eingelöst wird in der Datenbank (`wagyu_plaetze.reserve_cart`). Gutschein (FJ-…) und Rabattcode lassen sich nicht kombinieren.

## Prüfen nach dem Merge

- Startseite, `/bar` und alle Unterseiten laden (HTTP 200), keine JavaScript-Fehler in der Konsole.
- Wagyu-Dialog öffnet, Platzzähler zeigt Werte für 17.12. und 18.12., Warenkorb und Kassenformular erscheinen.
- Kein Testkauf auf feinejungs.de ohne ausdrückliche Freigabe.

## Rechtliches

Impressum, AGB (inkl. Widerrufsbelehrung) und Datenschutzerklärung liegen als eigene Seiten unter `public/`.
Einzelne Bilder und Grafiken sind mit KI erstellt; der Hinweis steht im Fußbereich jeder Seite und im Impressum.
