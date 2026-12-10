"""Erzeugt tools/broschuere/broschuere.html (5 Seiten A4) aus den Texten der Website.

Logos (feine-jungs-Schriftzug, wagyu-Gläser) werden direkt aus public/index.html übernommen,
damit sie immer der Startseite entsprechen. Danach: python3 tools/broschuere/render.py
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
index = (ROOT / "public/index.html").read_text()
svgs = re.findall(r'<svg class="logo".*?</svg>', index, re.S)
FJ_SVG = svgs[0].replace('class="logo"', 'class="fj-logo"')
# Gläser ohne Animations-Clips (sonst doppelte IDs, wenn die Marke zweimal vorkommt)
WX_SVG = re.sub(r'<clipPath.*?</clipPath>', '', svgs[1])
WX_SVG = WX_SVG.replace(' clip-path="url(#wx-fl)"', '').replace(' clip-path="url(#wx-fr)"', '')
WX_SVG = WX_SVG.replace('class="logo"', 'class="wx-logo"')

# Fotos verkleinert als JPEG in _bilder/ (nicht im Repo), damit das PDF als Mailanhang klein bleibt
from PIL import Image
SRC = ROOT / "public/media"
TMP = HERE / "_bilder"
for f in ["iIHGNmWLvpGKKFQg.webp", "tLdJzhPiMGuWRBgP.webp", "oJPdEXBJbZevXUED.webp", "stall.webp",
          "tanz-am-berg/dj.webp"]:
    out = TMP / f.replace(".webp", ".jpg")
    out.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(SRC / f).convert("RGB")
    im.thumbnail((1300, 1300))
    im.save(out, "JPEG", quality=82, optimize=True, progressive=True)
M = "_bilder/"
TOPBAR = '<div class="topbar">Ein Haus. Drei Marken.</div>'


def li(items):
    return "".join(f"<li><i></i>{t}</li>" for t in items)


def fmt(rows):
    return "".join(f'<div class="fmt"><h4>{h}</h4><p>{p}</p></div>' for h, p in rows)


CSS = """
@font-face{font-family:"Wagyu";src:url("../../public/wagyu/fonts/Wagyu-Fuenf-Klar-Medium.ttf") format("truetype");font-weight:500}
@page{size:A4;margin:0}
*,*::before,*::after{box-sizing:border-box}
html,body{margin:0;padding:0}
body{font-family:Arial,Helvetica,sans-serif;color:#121212;-webkit-font-smoothing:antialiased;-webkit-print-color-adjust:exact;print-color-adjust:exact;background:#ddd}
a{color:inherit;text-decoration:none}
.page{width:210mm;height:297mm;overflow:hidden;position:relative;background:#fff;display:flex;flex-direction:column;page-break-after:always;break-after:page}
.page:last-child{page-break-after:auto;break-after:auto}
@media screen{.page{margin:0 auto 10mm}}
.topbar{flex:none;height:10mm;display:flex;align-items:center;justify-content:center;background:#121212;color:#fff;font-size:10pt;font-weight:700}

/* Markenkennzeichen wie auf der Startseite */
.kind{display:flex;align-items:center;gap:2.4mm;font-size:8.5pt;font-weight:700;line-height:1.3}
.kind i{flex:none;width:2.4mm;height:2.4mm}
.claim{margin:0}
.claim::after{content:"";display:block;height:.9mm;margin-top:4mm}
.go{display:inline-flex;align-items:center;min-height:10mm;padding:0 5mm;font-size:9.5pt;font-weight:700;align-self:flex-start}
ul.dots{margin:0;padding:0;list-style:none;font-size:8.6pt;line-height:1.45}
ul.dots li{display:flex;gap:2.2mm;align-items:baseline}
ul.dots li+li{margin-top:1.4mm}
ul.dots li i{flex:none;width:1.5mm;height:1.5mm;transform:translateY(-.4mm)}

.fj{--bg:#4A5441;--ac:#f45d00;--fg:#fff}
.pps{--bg:#F6D906;--ac:#8B3DFF;--fg:#121212}
.wx{--bg:#341031;--ac:#F04142;--fg:#fff}
.fj .claim::after,.fj ul.dots i,.fj .kind i{background:#f45d00}
.pps .claim::after{background:#121212}
.pps ul.dots i,.pps .kind i{background:#8B3DFF}
.wx .claim::after,.wx ul.dots i,.wx .kind i{background:#F04142}
.fj .go{background:#f45d00;color:#fff}
.pps .go{background:#8B3DFF;color:#fff}
.wx .go{background:#F04142;color:#290B18}
.fj-logo{display:block;width:100%;height:auto;overflow:visible}
.ppsmark{font-weight:700;letter-spacing:-.05em;line-height:.92}
.ppsmark span{display:block}
.ppsmark span:first-child{color:#8B3DFF}
.wx-logo{display:block;height:auto;overflow:visible}
.wxword{font-family:Wagyu,Georgia,serif;font-weight:500;letter-spacing:-.02em;color:#FEF5E3}
.wxword b{font-weight:500;color:#F04142;font-size:1.35em;line-height:0;margin:0 .04em}

/* Seite 1: die Startseite */
.tiles{flex:none;height:170mm;display:flex}
.tile{flex:1 1 0;min-width:0;padding:9mm 7mm 8mm;display:flex;flex-direction:column;background:var(--bg);color:var(--fg)}
.tile .fj-logo{margin-top:8mm}
.tile .ppsmark{margin-top:7mm;font-size:30pt}
.tile .wx-logo{width:66%;align-self:center;margin:auto 0}
.tile .claim{margin-top:auto;padding-top:8mm;font-size:15pt;line-height:1.15;letter-spacing:-.02em}
.tile.pps .claim{font-weight:700;font-size:14pt}
.tile.wx .claim{font-family:Wagyu,Georgia,serif;font-weight:500;font-size:16pt;line-height:1.05;padding-top:0}
.tile .go{margin-top:6mm}
.sum{flex:1;display:flex;flex-direction:column;padding:8mm 0 0}
.sum h2{padding:0 7mm;font-size:16pt}
.sum .cols3{flex:1;display:grid;grid-template-columns:repeat(3,1fr);margin-top:5mm;padding-bottom:2mm}
.sum .col{padding:0 7mm;display:flex;flex-direction:column}
.sum .col h4{margin:0;padding-top:3mm;border-top:.9mm solid var(--ac);font-size:12pt}
.sum .col h5{margin:.6mm 0 0;font-size:8.4pt;font-weight:700;color:#5f6259}
.sum .col p{margin:1.2mm 0 3mm;font-size:8.6pt;line-height:1.42;color:#3A3A3A}
.sum .col .pg{margin-top:auto;padding-top:3mm;font-size:8pt;font-weight:700;color:#121212}
.sum ul.dots{font-size:8.2pt;color:#3A3A3A}
.foot{flex:none;padding:5mm 7mm 6mm;font-size:8pt;line-height:1.55;color:#3A3A3A;display:flex;justify-content:space-between;gap:6mm;align-items:flex-end}
.foot strong{color:#121212}
.foot .r{text-align:right;white-space:nowrap}

/* Markenseiten: Kopf wie die Kachel der Startseite */
.band{flex:none;height:90mm;display:grid;grid-template-columns:1fr 74mm;grid-template-rows:100%;overflow:hidden;background:var(--bg);color:var(--fg)}
.band .txt{padding:10mm 10mm 9mm 14mm;display:flex;flex-direction:column;min-width:0}
.band .fj-logo{width:92mm;margin-top:7mm}
.band .ppsmark{margin-top:5mm;font-size:25pt}
.band .wxword{margin-top:9mm;font-size:24pt}
.band .claim{margin-top:auto;font-size:19pt;line-height:1.12;letter-spacing:-.02em}
.pps .band .claim{font-weight:700;font-size:15.5pt;padding-top:4mm}
.wx .band .claim{font-family:Wagyu,Georgia,serif;font-weight:500;font-size:22pt;line-height:1.04}
.band .go{margin-top:5mm}
.band .img{background-size:cover;background-position:center}
.band .art{display:flex;align-items:center;justify-content:center;padding:12mm 14mm 12mm 0;min-width:0}
.band .art .wx-logo{width:100%;max-height:62mm}

.body{flex:1;padding:10mm 14mm 9mm;display:flex;flex-direction:column;min-height:0}
h2{margin:0;font-size:19pt;line-height:1.12;letter-spacing:-.02em;font-weight:700}
h2 em{font-style:normal;color:var(--ac)}
.pps h2 em{color:#8B3DFF}
.lead{margin:3.5mm 0 0;font-size:10pt;line-height:1.5;color:#3A3A3A;max-width:160mm}
.facts{display:grid;grid-template-columns:repeat(3,1fr);gap:6mm;margin-top:6mm}
.facts div{border-top:.5mm solid #121212;padding-top:2.5mm;font-size:8.5pt;line-height:1.35;color:#3A3A3A}
.facts b{display:block;font-size:17pt;line-height:1.1;color:#121212;letter-spacing:-.02em;margin-bottom:.8mm}
.label{margin:0 0 3mm;font-size:8pt;font-weight:700;letter-spacing:.08em;text-transform:uppercase}
.fj .label{color:#f45d00}
.pps .label{color:#121212}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:9mm;margin-top:7mm}
.fmt{padding:2mm 0 2.1mm;border-top:.25mm solid #d6d6d0}
.fmt h4{margin:0;font-size:10pt;line-height:1.3}
.fmt p{margin:.6mm 0 0;font-size:8.6pt;line-height:1.42;color:#4a4a4a}
.fmt h4 small{font-weight:400;color:#7a7a72;font-size:7.6pt;margin-left:1.5mm}

/* feine jungs unten */
.fjrow{margin-top:auto;display:grid;grid-template-columns:44mm 44mm 1fr;gap:4mm;height:44mm}
.fjrow .ph{background-size:cover;background-position:center}
.fjrow .box{background:#4A5441;color:#fff;padding:4.5mm 5mm;display:flex;flex-direction:column;justify-content:center;gap:3mm}
.fjrow .box h4{margin:0;font-size:10.5pt}
.fjrow .box p{margin:.8mm 0 0;font-size:8.4pt;line-height:1.42;color:#e4e6df}
.fjrow .box .k{font-size:7.4pt;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#f45d00}

/* People Places Studio */
.grid3{display:grid;grid-template-columns:repeat(3,1fr);column-gap:6mm;margin-top:7mm}
.grid3 .fmt:nth-child(-n+3){border-top:.6mm solid #121212}
.note{margin:2.5mm 0 0;font-size:8.4pt;color:#5f6259}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:5mm;margin-top:6mm}
.step{background:#F6D906;padding:4mm 4.5mm 4.5mm}
.step b{display:block;font-size:20pt;line-height:1;color:#8B3DFF;letter-spacing:-.04em}
.step h4{margin:2.5mm 0 0;font-size:10pt}
.step p{margin:1mm 0 0;font-size:8.4pt;line-height:1.42}
.ref{margin-top:auto;display:grid;grid-template-columns:1fr 50mm;height:50mm;background:#121212;color:#fff}
.ref .t{padding:5.5mm 6mm;display:flex;flex-direction:column}
.ref .k{font-size:7.4pt;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#F6D906}
.ref h4{margin:1.8mm 0 0;font-size:14pt;letter-spacing:-.02em}
.ref p{margin:1.6mm 0 0;font-size:8.4pt;line-height:1.42;color:#d8d8d8}
.ref .nums{margin-top:auto;display:flex;gap:7mm;font-size:7.8pt;color:#bdbdbd}
.ref .nums b{display:block;font-size:15pt;color:#fff;letter-spacing:-.02em}
.ref .ph{background-size:cover;background-position:center}

/* People Places Studio: Beispiele */
.exhead{flex:none;background:#F6D906;padding:9mm 14mm 8mm}
.exhead h2{margin-top:4mm;font-size:22pt}
.exhead p{margin:2.5mm 0 0;font-size:10pt;line-height:1.5;max-width:165mm}
.exgrid{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:6mm 6mm;padding:8mm 14mm 0;min-height:0}
.exgrid figure{margin:0;display:flex;flex-direction:column;min-height:0}
.exgrid .ph{flex:1;background-size:cover;background-position:center}
.exgrid figcaption{padding-top:2.6mm;border-bottom:.6mm solid #8B3DFF;padding-bottom:2.4mm}
.exgrid figcaption b{display:block;font-size:10.5pt}
.exgrid figcaption span{display:block;margin-top:.6mm;font-size:8.4pt;line-height:1.4;color:#4a4a4a}
.excta{flex:none;margin:7mm 14mm 9mm;background:#121212;color:#fff;padding:5mm 6mm;display:flex;justify-content:space-between;align-items:center;gap:6mm}
.excta h4{margin:0;font-size:13pt}
.excta p{margin:1.2mm 0 0;font-size:8.6pt;color:#d8d8d8}
.excta .go{background:#8B3DFF;color:#fff;flex:none}
.excta small{display:block;margin-top:1.5mm;font-size:7pt;color:#9a9a9a}

/* wagyu × champagne: ganze Seite im Event-Stil */
.page.wx{background:#341031;color:#FEF5E3}
.wx .band{border-bottom:.3mm solid rgba(254,245,227,.18)}
.wx h2{font-family:Wagyu,Georgia,serif;font-weight:500;font-size:40pt;line-height:1;letter-spacing:-.03em;color:#FEF5E3}
.wx h2 em{color:#F04142}
.wx .lead{color:#e9d9cf;font-size:10.5pt}
.wx .facts div{border-top-color:#F04142;color:#d9c6bf}
.wx .facts b{font-family:Wagyu,Georgia,serif;font-weight:500;color:#FEF5E3;font-size:20pt}
.wx .facts{margin-top:10mm}
.wxcards{display:grid;grid-template-columns:1fr 1fr;gap:5mm;margin-top:11mm}
.wxcards div{border:.3mm solid rgba(254,245,227,.28);padding:5mm 5.5mm}
.wxcards .k{font-size:7.4pt;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#F04142}
.wxcards h4{margin:2mm 0 0;font-family:Wagyu,Georgia,serif;font-weight:500;font-size:15pt;line-height:1.1}
.wxcards p{margin:1.8mm 0 0;font-size:8.6pt;line-height:1.45;color:#e2d2c9}
.wxcta{margin-top:7mm;border:.4mm solid #F04142;padding:5mm 6mm;display:flex;justify-content:space-between;align-items:center;gap:6mm}
.wxcta .k{font-size:7.4pt;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#F04142}
.wxcta h4{margin:1.5mm 0 0;font-family:Wagyu,Georgia,serif;font-weight:500;font-size:16pt}
.wxcta span{font-size:9pt;font-weight:700;white-space:nowrap}
.wxfoot{margin-top:auto;padding-top:4mm;border-top:.3mm solid rgba(254,245,227,.25);display:flex;justify-content:space-between;font-size:7.6pt;font-weight:700;letter-spacing:.1em;text-transform:uppercase}

/* Seite 5: Zusammenspiel + Kontakt */
.last{flex:1;display:grid;grid-template-columns:86mm 1fr;min-height:0}
.last .ph{background-size:cover;background-position:center}
.last .c{padding:13mm 14mm 10mm 11mm;display:flex;flex-direction:column;justify-content:space-between}
.last h3{margin:0;font-size:24pt;line-height:1.08;letter-spacing:-.02em}
.last h3 em{font-style:normal;color:#f45d00}
.last .c>p{margin:3mm 0 0;font-size:9.4pt;line-height:1.5;color:#3A3A3A}
.brands{margin:0;padding:0;list-style:none}
.brands li{display:grid;grid-template-columns:3.4mm 1fr;gap:3.5mm;padding:4.5mm 0;border-top:.25mm solid #d6d6d0;font-size:9.8pt;line-height:1.4;color:#3A3A3A}
.brands li:last-child{border-bottom:.25mm solid #d6d6d0}
.brands li i{width:3.4mm;height:3.4mm;margin-top:.7mm}
.brands b{color:#121212}
.hello{}
.person{margin-top:5mm;padding-top:4mm;border-top:.5mm solid #121212;font-size:9.6pt;line-height:1.65}
.person b{font-size:11pt}
.person span{color:#5f6259}
.legal{flex:none;padding:4.5mm 14mm 5.5mm;font-size:7.2pt;line-height:1.5;color:#6a6a6a;border-top:.25mm solid #e3e3de}
"""

# ---------- Seite 1: Titel wie die Startseite ----------
p1 = f"""
<section class="page">
{TOPBAR}
<div class="tiles">
 <a class="tile fj" href="https://feinejungs.de/bar">
  <span class="kind"><i></i>Mobile Bar und Getränke</span>
  {FJ_SVG}
  <p class="claim">Die Bar, die zu euch fährt.</p>
  <span class="go">Zu feine jungs</span>
 </a>
 <a class="tile pps" href="https://peopleplaces.studio/">
  <span class="kind"><i></i>Eventagentur</span>
  <span class="ppsmark"><span>people</span><span>places</span><span>studio</span></span>
  <p class="claim">Wir machen aus Anlässen besondere Events.</p>
  <span class="go">Zu People Places Studio</span>
 </a>
 <a class="tile wx" href="https://feinejungs.de/wagyu">
  <span class="kind"><i></i>Eventreihe</span>
  {WX_SVG}
  <p class="claim">Fünf Wagyu-Gänge, fünf prickelnde Begleiter.</p>
  <span class="go">Zu wagyu × champagne</span>
 </a>
</div>
<div class="sum">
 <h2>Wer macht was.</h2>
 <div class="cols3">
  <div class="col fj"><h4>feine jungs</h4><h5>Mobile Bar und Getränke</h5><p>Bar-Module oder Bar-Ape, Getränke, Team und Service. Für Firmen und private Feiern.</p>
   <ul class="dots">{li(["Firmenevent, Weihnachtsfeier, Glühwein After Work", "Bar-Abend, Sektempfang, Tasting, JGA, Saturdays", "8 bis 500 Gäste"])}</ul><span class="pg">Seite 2 →</span></div>
  <div class="col pps"><h4>People Places Studio</h4><h5>Eventagentur</h5><p>Das ganze Event nach eurem Budget, von der Location bis zum Ablauf.</p>
   <ul class="dots">{li(["Location, Catering, Programm und Technik", "20 bis 500 Gäste, festes oder offenes Budget", "Ein Ansprechpartner, eine Rechnung"])}</ul><span class="pg">Seite 3 und 4 →</span></div>
  <div class="col wx"><h4>wagyu × champagne</h4><h5>Eventreihe</h5><p>Unser eigener Abend: fünf Wagyu-Gänge, fünf prickelnde Begleiter.</p>
   <ul class="dots">{li(["100 % Fullblood Wagyu, Champagner und Schaumwein", "Im InfoTurm Stuttgart", "Öffentlich oder exklusiv für eure Gäste"])}</ul><span class="pg">Seite 5 →</span></div>
 </div>
</div>
<div class="foot">
 <span>feine jungs, People Places Studio und wagyu × champagne<br>sind Marken der <strong>FEINE JUNGS GmbH</strong>.</span>
 <span class="r"><strong>0177 775 36 88</strong> · hello@feinejungs.de<br>feinejungs.de · peopleplaces.studio</span>
</div>
</section>"""

# ---------- Seite 2: feine jungs ----------
p2 = f"""
<section class="page fj">
{TOPBAR}
<div class="band">
 <div class="txt">
  <span class="kind"><i></i>Mobile Bar und Getränke</span>
  {FJ_SVG}
  <p class="claim">Die Bar, die zu euch fährt.</p>
  <a class="go" href="https://feinejungs.de/bar">feinejungs.de/bar</a>
 </div>
 <div class="img" style="background-image:url('{M}iIHGNmWLvpGKKFQg.jpg');background-position:30% 60%"></div>
</div>
<div class="body">
 <h2>Seid Gast auf eurem eigenen Event<em>.</em></h2>
 <p class="lead">Mobile Bar-Module, Getränke, Personal und Service aus einer Hand – vom Firmenevent bis zur Hochzeit. Auf Wunsch kommen unsere Apes dazu.</p>
 <div class="facts">
  <div><b>8–500</b>Gäste</div>
  <div><b>30 km</b>Anfahrt inklusive</div>
  <div><b>24 h</b>bis zum Angebot</div>
 </div>
 <div class="cols">
  <div>
   <p class="label">Für Unternehmen</p>
   {fmt([
    ("Firmenevent", "Bar-Ape, Team, Auf- und Abbau. Getränke fest dabei, 1 bis 8 Stunden."),
    ("Weihnachtsfeier <small>November und Dezember</small>", "Bar, Glühwein und Schaumwein – im Büro, in der Halle oder auf dem Hof."),
    ("Glühwein After Work <small>November und Dezember</small>", "Die Bar-Ape kommt nach Dienstschluss: Glühwein und Glüh-Aperol."),
    ("Komplette Events", "Location, Catering und Programm nach Budget – mit People Places Studio."),
   ])}
  </div>
  <div>
   <p class="label">Für Private</p>
   {fmt([
    ("Bar-Abend", "Vier Stunden offene Bar, ein Preis pro Gast."),
    ("Sektempfang", "Zwei Stunden Kessler Brut, etwa fürs Standesamt."),
    ("Tasting im Stall", "Sechs Schaumweine, zwei Stunden, 6 bis 12 Personen."),
    ("JGA", "Eine Stunde Schaumwein unbegrenzt, ab 6 Personen."),
    ("Saturdays", "Champagner und Austern an der Ape, ab 20 Personen."),
   ])}
  </div>
 </div>
 <div class="fjrow">
  <div class="ph" style="background-image:url('{M}oJPdEXBJbZevXUED.jpg');background-position:50% 35%"></div>
  <div class="ph" style="background-image:url('{M}tLdJzhPiMGuWRBgP.jpg')"></div>
  <div class="box">
   <div><span class="k">Das Add-on</span><h4>Unsere Apes.</h4><p>Die Bar-Ape als Hingucker für Schaumwein, Champagner und Bier – zu jedem Event dazubuchbar.</p></div>
   <div><span class="k">Für den guten Anlass</span><h4>Erlebnisse verschenken.</h4><p>Wertgutscheine für alle Erlebnisse von feine jungs.</p></div>
  </div>
 </div>
</div>
</section>"""

# ---------- Seite 3: People Places Studio ----------
p3 = f"""
<section class="page pps">
{TOPBAR}
<div class="band">
 <div class="txt">
  <span class="kind"><i></i>Eventagentur</span>
  <span class="ppsmark"><span>people</span><span>places</span><span>studio</span></span>
  <p class="claim">Wir machen aus Anlässen besondere Events.</p>
  <a class="go" href="https://peopleplaces.studio/">peopleplaces.studio</a>
 </div>
 <div class="img" style="background-image:url('fotos/pps-markenlaunch-dachterrasse.jpg');background-position:60% 50%"></div>
</div>
<div class="body">
 <h2>Ihr nennt das Budget. Wir machen den Rest<em>.</em></h2>
 <p class="lead">Wir konzipieren, planen und realisieren Events vom ersten Gedanken bis zum letzten Gast – für Unternehmen und private Feiern mit 20 bis 500 Gästen, mit festem oder offenem Budget.</p>
 <div class="grid3">
  {fmt([
   ("Location", "Hof, Halle, Weingut, Rooftop oder euer eigenes Gelände."),
   ("Catering", "Von Flying Buffet über Streetfood bis zum gesetzten Menü."),
   ("Getränke und Bar", "Mobile Bar und Service von feine jungs, auf Wunsch mit Bar-Ape."),
   ("Programm und Musik", "DJ, Live-Act, Moderation, Tasting oder Teamprogramm."),
   ("Technik und Ausstattung", "Licht, Ton, Strom, Zelte, Mobiliar und Deko."),
   ("Ablauf und Personal", "Zeitplan, Dienstleister und eine Ansprechperson vor Ort."),
  ])}
 </div>
 <p class="note">Auch einzelne Leistungen sind buchbar – wir übernehmen so viel, wie ihr wollt.</p>
 <div class="steps">
  <div class="step"><b>1</b><h4>Ihr nennt den Rahmen.</h4><p>Anlass, Gästezahl, Wunschtermin und Budget – fest oder offen.</p></div>
  <div class="step"><b>2</b><h4>Wir planen alles.</h4><p>Vorschlag in 24 Stunden, aus unserem Netzwerk aus Gastronomen, Caterern und Eventprofis.</p></div>
  <div class="step"><b>3</b><h4>Ihr feiert.</h4><p>Ein Ansprechpartner, ein fester Kostenrahmen, eine Rechnung.</p></div>
 </div>
 <div class="ref">
  <div class="t">
   <span class="k">Projekt · Oktober 2026</span>
   <h4>Tanz am Berg.</h4>
   <p>Ein Tag mit elektronischer Musik am Bergwald Renningen, freier Eintritt, zusammen mit der Stadt Renningen. Von uns: Konzept, Planung und Durchführung mit DJs, Licht, zwei Bars und einer Glühwein-Ape. 2027 geht es weiter.</p>
   <div class="nums"><span><b>1.200+</b>Gäste</span><span><b>6</b>DJs</span><span><b>3</b>Ausschankstationen</span><span><b>11–22</b>Uhr</span></div>
  </div>
  <div class="ph" style="background-image:url('{M}tanz-am-berg/dj.jpg')"></div>
 </div>
</div>
</section>"""

# ---------- Seite 4: People Places Studio – Beispiele ----------
def ex(img, title, text, pos="center"):
    return f'<figure><div class="ph" style="background-image:url(\'fotos/{img}\');background-position:{pos}"></div><figcaption><b>{title}</b><span>{text}</span></figcaption></figure>'

p3b = f"""
<section class="page pps">
{TOPBAR}
<div class="exhead">
 <span class="kind"><i></i>Eventagentur · People Places Studio</span>
 <h2>So kann euer Event aussehen<em>.</em></h2>
 <p>Vom Sommerfest bis zur Weihnachtsfeier: Wir finden die Location und stellen alles zusammen, was euer Anlass braucht.</p>
</div>
<div class="exgrid">
 {ex("pps-weihnachtsfeier-ballsaal.jpg", "Weihnachtsfeier im Ballsaal", "Saal, Menü, Getränke, Tischplan, Dekoration und Ablauf.")}
 {ex("pps-sommerfest-see.jpg", "Sommerfest am See", "Location am Wasser, Catering, Bar, Live-Musik und Lounge-Möbel.", "60% center")}
 {ex("pps-empfang-museum.jpg", "Empfang im Museum", "Museum als Location, Bar, Blumen und Service.")}
 {ex("pps-finca-dinner.jpg", "Dinner auf der Finca", "Lange Tafel im Innenhof, Menü, Live-Musik und Kerzenlicht.")}
</div>
<div class="excta">
 <div><h4>Euer Anlass ist nicht dabei?</h4><p>Schildert ihn uns – ihr bekommt innerhalb von 24 Stunden einen Vorschlag.</p><small>Beispielbilder, mit KI erstellt.</small></div>
 <a class="go" href="https://peopleplaces.studio/">peopleplaces.studio</a>
</div>
</section>"""

# ---------- Seite 5: wagyu × champagne ----------
p4 = f"""
<section class="page wx">
{TOPBAR}
<div class="band">
 <div class="txt">
  <span class="kind"><i></i>Eventreihe</span>
  <span class="wxword">wagyu<b>X</b>champagne</span>
  <p class="claim">Fünf Wagyu-Gänge, fünf prickelnde Begleiter.</p>
  <a class="go" href="https://feinejungs.de/wagyu">feinejungs.de/wagyu</a>
 </div>
 <div class="art">{WX_SVG}</div>
</div>
<div class="body">
 <h2>Wagyu trifft<br><em>Perlage.</em></h2>
 <p class="lead">Fünf Gänge aus 100 % Fullblood Wagyu, dazu fünf Gläser Champagner und Schaumwein. Fleischsommelier Luz meets feine jungs – im InfoTurm Stuttgart.</p>
 <div class="facts">
  <div><b>5 Gänge</b>100 % Fullblood Wagyu</div>
  <div><b>5 Gläser</b>Champagner und Schaumwein</div>
  <div><b>InfoTurm</b>Stuttgart</div>
 </div>
 <div class="wxcards">
  <div><span class="k">Öffentliche Abende</span><h4>Tickets online.</h4><p>Der nächste öffentliche Termin folgt. Plätze bucht ihr direkt auf feinejungs.de/wagyu – auch als Geschenk.</p></div>
  <div><span class="k">Exklusiv</span><h4>Euer eigener Abend.</h4><p>Den ganzen Abend gibt es exklusiv für eure Gäste: als Firmenabend für Kunden oder Team oder privat.</p></div>
 </div>
 <div class="wxcta">
  <div><span class="k">Für Unternehmen</span><h4>Der Abend exklusiv für euer Team oder eure Kunden.</h4></div>
  <span>Auf Anfrage</span>
 </div>
 <div class="wxfoot"><span>Luz Selection × feine jungs</span><span>feinejungs.de/wagyu</span></div>
</div>
</section>"""

# ---------- Seite 5: Zusammenspiel + Kontakt ----------
p5 = f"""
<section class="page">
{TOPBAR}
<div class="last">
 <div class="ph" style="background-image:url('{M}stall.jpg')"></div>
 <div class="c">
  <div><h3>Drei Marken.<br>Ein Ansprechpartner<em>.</em></h3>
  <p>People Places Studio plant euer Event von der Location bis zum Ablauf. feine jungs steht hinter der Bar. Und wer es besonders mag, bucht wagyu × champagne als exklusiven Abend.</p></div>
  <ul class="brands">
   <li><i style="background:#f45d00"></i><span><b>feine jungs</b> – Bar, Getränke, Team und Service<br>feinejungs.de/bar</span></li>
   <li><i style="background:#8B3DFF"></i><span><b>People Places Studio</b> – das ganze Event nach Budget<br>peopleplaces.studio</span></li>
   <li><i style="background:#F04142"></i><span><b>wagyu × champagne</b> – unsere Eventreihe<br>feinejungs.de/wagyu</span></li>
  </ul>
  <div class="hello">
   <h3>Wir freuen uns<br>auf euch<em>.</em></h3>
   <p style="margin:3mm 0 0;font-size:9.4pt;line-height:1.5;color:#3A3A3A">Erzählt uns von eurem Anlass – wir melden uns innerhalb von 24 Stunden mit einem Vorschlag.</p>
   <div class="person">
    <b>Ralph Walz</b><br><span>Geschäftsführer</span><br>
    <a href="tel:+491777753688">0177 775 36 88</a><br>
    <a href="mailto:hello@feinejungs.de">hello@feinejungs.de</a><br>
    Instagram @feinejungs
   </div>
  </div>
 </div>
</div>
<div class="legal">FEINE JUNGS GmbH · Weil der Städter Straße 12 · 71272 Renningen · HRB 802843 AG Stuttgart · Einzelne Bilder und Grafiken wurden mit KI erstellt.</div>
</section>"""

html = f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><title>feine jungs – Broschüre</title>
<style>{CSS}</style></head><body>
{p1}{p2}{p3}{p3b}{p4}{p5}
</body></html>"""
(HERE / "broschuere.html").write_text(html)
print("geschrieben:", HERE / "broschuere.html")
