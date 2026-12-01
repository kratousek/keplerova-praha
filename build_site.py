#!/usr/bin/env python3
"""
Generator statickeho webu pro GitHub Pages (CZ + EN)
z vybranych kapitol kurzu 02_Astronomie_a_Optika.
"""
import base64
import json
import os
import shutil
from pathlib import Path

BASE = Path("/root/Elektrodynamika/02_Astronomie_a_Optika")
OUT = BASE / "gh-pages-site"
ASSETS = OUT / "assets"

# Nastavte na False, az budete chtit web pustit do Googlu:
NOINDEX = True


def extract_png(nb_rel: str, cell_idx: int, out_idx: int, dest_name: str):
    nb = json.loads((BASE / nb_rel).read_text(encoding="utf-8"))
    out = nb["cells"][cell_idx]["outputs"][out_idx]
    raw = base64.b64decode(out["data"]["image/png"])
    dest = ASSETS / "img" / dest_name
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(raw)


def copy_asset(src_rel: str, sub: str, dest_name: str = None):
    src = BASE / src_rel
    dest = ASSETS / sub / (dest_name or src.name)
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dest)


def prepare_assets():
    # 1. Extrakce grafu primo z notebooku
    extract_png("Kepler_a_Tycho/16_Prednaska_Kdyz_Planety_Zpivaji_Falesne.ipynb", 4, 0, "mars_8min_srovnani.png")
    extract_png("Kepler_a_Tycho/16_Prednaska_Kdyz_Planety_Zpivaji_Falesne.ipynb", 7, 1, "hudba_intervaly.png")
    extract_png("Kepler_a_Tycho/16_Prednaska_Kdyz_Planety_Zpivaji_Falesne.ipynb", 12, 4, "zeme_mifa.png")
    extract_png("Kepler_a_Tycho/16_Prednaska_Kdyz_Planety_Zpivaji_Falesne.ipynb", 15, 3, "hudba_statistika.png")
    extract_png("Kepler_a_Tycho/16_Prednaska_Kdyz_Planety_Zpivaji_Falesne.ipynb", 19, 0, "hudba_rezonance.png")

    extract_png("Keplerova_Optika/02b_Studovna_Dirkova_Komora_a_Prumer_Mesice.ipynb", 4, 0, "komora_otvory.png")
    extract_png("Keplerova_Optika/02b_Studovna_Dirkova_Komora_a_Prumer_Mesice.ipynb", 6, 0, "komora_profil.png")
    extract_png("Keplerova_Optika/02b_Studovna_Dirkova_Komora_a_Prumer_Mesice.ipynb", 8, 0, "komora_petina.png")

    extract_png("Kepler_Valdstejnuv_Horoskop/02_oprava_a_prepocet.ipynb", 17, 1, "valdstejn_cas.png")
    extract_png("Kepler_Valdstejnuv_Horoskop/02_oprava_a_prepocet.ipynb", 26, 0, "valdstejn_tri_schemata.png")

    # 2. Historicke obrazky a diagramy
    imgs = [
        "Kepler_a_Tycho/obrazky/retrogradni_smycky.png",
        "Kepler_a_Tycho/obrazky/tycho_nastenny_kvadrant.jpg",
        "Kepler_a_Tycho/obrazky/geometrie_zastupna_hypoteza.png",
        "Kepler_a_Tycho/obrazky/kepler_1609_triangulace_zeme.png",
        "Kepler_a_Tycho/obrazky/kepler_1609_lunula_elipsa.png",
        "Kepler_Valdstejnuv_Horoskop/obrazky/rukopis1608_list_Aa.jpg",
        "Kepler_Valdstejnuv_Horoskop/obrazky/frisch1858_s293_thema.png",
    ]
    for p in imgs:
        copy_asset(p, "img")

    # 3. Videa
    for v in [
        "Kepler_a_Tycho/videa/preclik_marsu_1580_1596.mp4",
        "Kepler_a_Tycho/videa/rezonance_2_1_librace.mp4",
    ]:
        copy_asset(v, "video")

    # 4. Zvuky
    for a in [
        "Kepler_a_Tycho/zvuky/prednaska_kviz_vzorek_A.wav",
        "Kepler_a_Tycho/zvuky/prednaska_kviz_vzorek_B.wav",
        "Kepler_a_Tycho/zvuky/prednaska_kviz_vzorek_C.wav",
        "Kepler_a_Tycho/zvuky/prednaska_vesmir_1.wav",
        "Kepler_a_Tycho/zvuky/prednaska_vesmir_2.wav",
        "Kepler_a_Tycho/zvuky/prednaska_zeme_mifa_srovnani.wav",
        "Kepler_a_Tycho/zvuky/prednaska_finale_galileovy_mesice.wav",
        "Kepler_a_Tycho/zvuky/prednaska_finale_trappist1_choral.wav",
    ]:
        copy_asset(a, "audio")


CSS = """
:root {
  --bg: #faf8f4;
  --surface: #ffffff;
  --ink: #1e2430;
  --muted: #5a6475;
  --accent: #1d3557;
  --accent-2: #b5651d;
  --border: #e5dfd5;
  --callout-bg: #f3efe6;
  --quiz-bg: #eef3f9;
  --radius: 12px;
  --shadow: 0 4px 20px rgba(29, 53, 87, 0.06);
}

* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  background: var(--bg);
  color: var(--ink);
  line-height: 1.72;
  font-size: 17px;
}

header.topbar {
  position: sticky;
  top: 0;
  z-index: 50;
  background: rgba(29, 53, 87, 0.96);
  backdrop-filter: blur(8px);
  color: #fff;
  border-bottom: 1px solid rgba(255,255,255,0.12);
}

.topbar-inner {
  max-width: 1060px;
  margin: 0 auto;
  padding: 0.7rem 1.25rem;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  flex-wrap: wrap;
}

.brand {
  font-family: Georgia, "Times New Roman", serif;
  font-weight: 700;
  font-size: 1.15rem;
  color: #fff;
  text-decoration: none;
  letter-spacing: 0.01em;
}
.brand span { color: #f4c97a; }

nav.menu {
  display: flex;
  align-items: center;
  gap: 0.9rem;
  flex-wrap: wrap;
  font-size: 0.93rem;
}
nav.menu a {
  color: rgba(255,255,255,0.88);
  text-decoration: none;
  padding: 0.25rem 0.45rem;
  border-radius: 6px;
  transition: background 0.15s, color 0.15s;
}
nav.menu a:hover, nav.menu a.active {
  color: #fff;
  background: rgba(255,255,255,0.14);
}
nav.menu a.lang-switch {
  border: 1px solid rgba(244, 201, 122, 0.65);
  color: #f4c97a;
  font-weight: 600;
  padding: 0.22rem 0.6rem;
}
nav.menu a.lang-switch:hover {
  background: #f4c97a;
  color: #1d3557;
}

.draft-banner {
  background: #f6ecd9;
  color: #6b440a;
  text-align: center;
  font-size: 0.88rem;
  padding: 0.45rem 1rem;
  border-bottom: 1px solid #e6d3b1;
}

.hero {
  background: linear-gradient(135deg, #162844 0%, #1d3557 60%, #2a4a73 100%);
  color: #fff;
  padding: 3.6rem 1.25rem 3.2rem;
}
.hero-inner {
  max-width: 900px;
  margin: 0 auto;
}
.hero .eyebrow {
  text-transform: uppercase;
  letter-spacing: 0.12em;
  font-size: 0.8rem;
  color: #f4c97a;
  font-weight: 700;
  margin-bottom: 0.6rem;
}
.hero h1 {
  font-family: Georgia, "Times New Roman", serif;
  font-size: clamp(2rem, 4.5vw, 3rem);
  line-height: 1.18;
  margin: 0 0 1rem;
  font-weight: 700;
}
.hero p.lead {
  font-size: 1.15rem;
  color: rgba(255,255,255,0.9);
  max-width: 65ch;
  margin: 0;
}

main.container {
  max-width: 1020px;
  margin: 0 auto;
  padding: 2.2rem 1.25rem 4rem;
}
main.article {
  max-width: 780px;
  margin: 0 auto;
  padding: 2.2rem 1.25rem 4.5rem;
}

h1, h2, h3 {
  font-family: Georgia, "Times New Roman", serif;
  color: var(--accent);
  line-height: 1.28;
}
main.article h1 { font-size: clamp(1.85rem, 3.6vw, 2.45rem); margin-top: 0; margin-bottom: 0.5rem; }
main.article h2 {
  font-size: 1.55rem;
  margin-top: 2.6rem;
  padding-bottom: 0.35rem;
  border-bottom: 2px solid var(--border);
}
main.article h3 { font-size: 1.2rem; margin-top: 1.7rem; }

.meta-line {
  color: var(--muted);
  font-size: 0.94rem;
  margin-bottom: 1.6rem;
}

.cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(290px, 1fr));
  gap: 1.4rem;
  margin-top: 1.8rem;
}
.card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  overflow: hidden;
  box-shadow: var(--shadow);
  display: flex;
  flex-direction: column;
  text-decoration: none;
  color: inherit;
  transition: transform 0.16s ease, box-shadow 0.16s ease;
}
.card:hover {
  transform: translateY(-3px);
  box-shadow: 0 10px 28px rgba(29, 53, 87, 0.12);
}
.card-img {
  width: 100%;
  height: 190px;
  object-fit: cover;
  background: #142238;
  border-bottom: 1px solid var(--border);
}
.card-body {
  padding: 1.25rem 1.35rem 1.4rem;
  display: flex;
  flex-direction: column;
  flex: 1;
}
.card-tag {
  font-size: 0.78rem;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--accent-2);
  font-weight: 700;
  margin-bottom: 0.35rem;
}
.card h3 { margin: 0 0 0.5rem; font-size: 1.22rem; color: var(--accent); }
.card p { margin: 0 0 1rem; color: var(--muted); font-size: 0.96rem; flex: 1; }
.card-cta { font-weight: 600; color: var(--accent); font-size: 0.94rem; }

.callout {
  background: var(--callout-bg);
  border-left: 4px solid var(--accent-2);
  padding: 1.05rem 1.25rem;
  border-radius: 0 var(--radius) var(--radius) 0;
  margin: 1.5rem 0;
}
.callout strong.title { display: block; color: var(--accent); margin-bottom: 0.3rem; }

.takeaway {
  background: #eaf1f8;
  border-left: 4px solid var(--accent);
  padding: 1.15rem 1.35rem;
  border-radius: 0 var(--radius) var(--radius) 0;
  margin: 2.2rem 0 1.5rem;
}

.quiz-box {
  background: var(--quiz-bg);
  border: 1px solid #cdd9ea;
  border-radius: var(--radius);
  padding: 1.25rem 1.35rem;
  margin: 1.8rem 0;
}
.quiz-box h3 { margin-top: 0; color: var(--accent); }

.audio-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 0.9rem;
  margin: 1rem 0;
}
.audio-card {
  background: #fff;
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 0.8rem 0.9rem;
}
.audio-card .label {
  font-weight: 700;
  font-size: 0.93rem;
  color: var(--accent);
  margin-bottom: 0.45rem;
}
audio { width: 100%; height: 38px; }

details {
  background: #fff;
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 0.75rem 1rem;
  margin: 1rem 0;
}
summary {
  cursor: pointer;
  font-weight: 700;
  color: var(--accent);
  list-style: none;
}
summary::-webkit-details-marker { display: none; }
summary::before {
  content: "▸ ";
  color: var(--accent-2);
}
details[open] summary::before { content: "▾ "; }
details > *:not(summary) { margin-top: 0.7rem; }

figure {
  margin: 1.7rem 0;
  background: #fff;
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 0.75rem;
  box-shadow: var(--shadow);
}
figure img, figure video {
  width: 100%;
  height: auto;
  display: block;
  border-radius: 8px;
}
figcaption {
  font-size: 0.89rem;
  color: var(--muted);
  margin-top: 0.65rem;
  padding: 0 0.25rem;
  line-height: 1.5;
}

.two-col {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 1.2rem;
  align-items: start;
}

table {
  width: 100%;
  border-collapse: collapse;
  margin: 1.4rem 0;
  background: #fff;
  border: 1px solid var(--border);
  border-radius: 10px;
  overflow: hidden;
  font-size: 0.94rem;
}
th, td {
  padding: 0.65rem 0.85rem;
  border-bottom: 1px solid var(--border);
  text-align: left;
  vertical-align: top;
}
th { background: #f2ede4; color: var(--accent); font-weight: 700; }

.glossary-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 1rem;
  margin-top: 1.4rem;
}
.term-card {
  background: #fff;
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 1.05rem 1.2rem;
  box-shadow: var(--shadow);
}
.term-card h3 { margin: 0 0 0.35rem; font-size: 1.12rem; }
.term-card .metaphor { color: var(--accent-2); font-weight: 600; font-size: 0.95rem; margin-bottom: 0.4rem; }
.term-card p { margin: 0; font-size: 0.94rem; color: var(--muted); }

.pager {
  display: flex;
  justify-content: space-between;
  gap: 1rem;
  margin-top: 3rem;
  padding-top: 1.4rem;
  border-top: 1px solid var(--border);
  flex-wrap: wrap;
}
.pager a {
  text-decoration: none;
  color: var(--accent);
  font-weight: 600;
  padding: 0.55rem 0.95rem;
  background: #fff;
  border: 1px solid var(--border);
  border-radius: 8px;
}
.pager a:hover { background: var(--callout-bg); }

footer.site-footer {
  border-top: 1px solid var(--border);
  background: #f2ede4;
  color: var(--muted);
  font-size: 0.88rem;
  padding: 1.8rem 1.25rem;
  text-align: center;
}
"""


def render_page(lang: str, slug: str, title: str, body_html: str, is_home: bool = False):
    prefix = "" if lang == "cs" else "../"
    other_href = f"en/{slug}" if lang == "cs" else f"../{slug}"
    other_label = "EN" if lang == "cs" else "CZ"

    nav_items = (
        [
            ("index.html", "Úvod"),
            ("mars.html", "1. Mars"),
            ("hudba.html", "2. Hudba sfér"),
            ("mesic.html", "3. Měsíc v komoře"),
            ("valdstejn.html", "4. Valdštejn"),
            ("slovnicek.html", "Slovníček"),
        ]
        if lang == "cs"
        else [
            ("index.html", "Home"),
            ("mars.html", "1. Mars"),
            ("hudba.html", "2. Music"),
            ("mesic.html", "3. Pinhole Moon"),
            ("valdstejn.html", "4. Wallenstein"),
            ("slovnicek.html", "Glossary"),
        ]
    )

    nav_links = "\n".join(
        f'<a href="{href}" class="{"active" if href == slug else ""}">{label}</a>'
        for href, label in nav_items
    )

    brand_text = (
        "Keplerova <span>Praha</span>" if lang == "cs" else "Kepler’s <span>Prague</span>"
    )
    draft_text = (
        "Pracovní ukázková verze kurzu pro běžné čtenáře — bez programování, s reálnými daty, videi a zvukem."
        if lang == "cs"
        else "Preview edition for general readers — no programming required, backed by real historical data, video, and audio."
    )
    footer_text = (
        "Výběr z interaktivního astronomického kurzu <em>Kepler a Tycho / Astronomia nova / Optika</em>. Všechny grafy, zvuky a animace vycházejí z reálných historických dat a efemeridy JPL DE440."
        if lang == "cs"
        else "Selected stories from the interactive astronomy course <em>Kepler &amp; Tycho / Astronomia Nova / Optics</em>. All charts, sounds, and animations are computed from historical records and JPL DE440 ephemerides."
    )
    robots_tag = '<meta name="robots" content="noindex, nofollow">' if NOINDEX else ""

    html = f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  {robots_tag}
  <title>{title}</title>
  <link rel="stylesheet" href="{prefix}assets/css/style.css">
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <a class="brand" href="index.html">{brand_text}</a>
      <nav class="menu">
        {nav_links}
        <a class="lang-switch" href="{other_href}" title="Switch language">{other_label}</a>
      </nav>
    </div>
  </header>
  <div class="draft-banner">{draft_text}</div>
  {body_html}
  <footer class="site-footer">
    <div style="max-width: 780px; margin: 0 auto;">{footer_text}</div>
  </footer>
</body>
</html>
"""
    dest = OUT / (slug if lang == "cs" else f"en/{slug}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html, encoding="utf-8")


def build_pages():
    (ASSETS / "css").mkdir(parents=True, exist_ok=True)
    (ASSETS / "css" / "style.css").write_text(CSS.strip() + "\n", encoding="utf-8")

    # ======================== INDEX (CZ & EN) ========================
    index_cs = """
  <section class="hero">
    <div class="hero-inner">
      <div class="eyebrow">Rudolfínská Praha · 1600–1625</div>
      <h1>Keplerova Praha: Jak se měří nebe</h1>
      <p class="lead">Čtyři skutečné vědecké detektivky z doby Tychona Brahe a Johanna Keplera. Žádný Python, žádné dlouhé vzorce — jen příběhy, historické dřevořezy, krátká videa a poslechové pokusy, ve kterých si sami ověříte, jak vznikla moderní astronomie.</p>
    </div>
  </section>

  <main class="container">
    <figure style="margin-top: 0;">
      <video controls preload="metadata" poster="assets/img/preclik_poster_cs.png">
        <source src="assets/video/preclik_marsu_1580_1596.mp4" type="video/mp4">
      </video>
      <figcaption><strong>30sekundová ochutnávka:</strong> Proč Mars na obloze občas zastaví a začne couvat? <strong>Vlevo</strong> se Země a Mars předbíhají kolem Slunce, <strong>vpravo</strong> tatáž šipka pohledu vykresluje Keplerův „preclík“ se zpětnými smyčkami (1580–1596).</figcaption>
    </figure>

    <h2 style="margin-top: 2.2rem;">Vyberte si příběh</h2>
    <div class="cards">
      <a class="card" href="mars.html">
        <img class="card-img" src="assets/img/retrogradni_smycky.png" alt="Retrográdní smyčky Marsu">
        <div class="card-body">
          <div class="card-tag">Příběh 1 · 10 min čtení + video</div>
          <h3>Jak Kepler dobyl Mars</h3>
          <p>Jak zjistit tvar dráhy cizí planety, když se sami pohybujeme na Zemi a vidíme jen směry? Příběh o 8 obloukových minutách, které zbořily dva tisíce let starou představu o dokonalých kruzích.</p>
          <span class="card-cta">Číst příběh →</span>
        </div>
      </a>

      <a class="card" href="hudba.html">
        <img class="card-img" src="assets/img/hudba_intervaly.png" alt="Hudba sfér">
        <div class="card-body">
          <div class="card-tag">Příběh 2 · 10 min + poslechový kvíz</div>
          <h3>Když planety zpívají falešně</h3>
          <p>Kepler věřil, že planety zpívají nebeskou harmonii. Pusťte si jejich skutečné tóny, zkuste náš slepý poslechový kvíz a zjistěte, kde ve vesmíru nakonec hraje opravdová symfonie.</p>
          <span class="card-cta">Spustit poslech →</span>
        </div>
      </a>

      <a class="card" href="mesic.html">
        <img class="card-img" src="assets/img/komora_otvory.png" alt="Zatmění v dírkové komoře">
        <div class="card-body">
          <div class="card-tag">Příběh 3 · 6 min čtení</div>
          <h3>Proč se Měsíc v dírkové komoře „scvrkne“</h3>
          <p>Tycho Brahe byl přesvědčen, že Měsíc je při zatmění o pětinu menší než při úplňku. Kepler roku 1604 v Praze odhalil prostý optický klam, který mátl astronomy celé století.</p>
          <span class="card-cta">Vyřešit hádanku →</span>
        </div>
      </a>

      <a class="card" href="valdstejn.html">
        <img class="card-img" src="assets/img/rukopis1608_list_Aa.jpg" alt="Keplerův rukopis horoskopu pro Valdštejna">
        <div class="card-body">
          <div class="card-tag">Příběh 4 · 8 min čtení</div>
          <h3>Keplerův horoskop pro Valdštejna</h3>
          <p>Historická detektivka z let 1608 a 1625: pro jakou hodinu Kepler tajemnému „vznešenému pánu z Čech“ vlastně počítal a co prozradil přepočet moderní efemeridou NASA DE440?</p>
          <span class="card-cta">Otevřít spis →</span>
        </div>
      </a>
    </div>

    <div class="callout" style="margin-top: 2.2rem;">
      <strong class="title">Nevíte, co je ekvant, opozice nebo oblouková minuta?</strong>
      Připravili jsme krátký <a href="slovnicek.html">Slovníček 10 pojmů v lidských přirovnáních</a> — žádné učebnicové definice, každé slovo má jednu jasnou představu z běžného života.
    </div>
  </main>
"""

    index_en = """
  <section class="hero">
    <div class="hero-inner">
      <div class="eyebrow">Rudolfine Prague · 1600–1625</div>
      <h1>Kepler’s Prague: How to Measure the Sky</h1>
      <p class="lead">Four true scientific detective stories from the Prague of Tycho Brahe and Johannes Kepler. No Python code, no dense derivations — just compelling stories, 1609 woodcuts, short animations, and interactive listening experiments backed by real historical data.</p>
    </div>
  </section>

  <main class="container">
    <figure style="margin-top: 0;">
      <video controls preload="metadata" poster="../assets/img/preclik_poster_en.png">
        <source src="../assets/video/preclik_marsu_1580_1596_en.mp4" type="video/mp4">
      </video>
      <figcaption><strong>30-second preview:</strong> Why does Mars occasionally pause and drift backwards across the stars? On the <strong>left</strong>, Earth overtakes Mars around the Sun; on the <strong>right</strong>, the exact same line of sight draws Kepler’s famous “pretzel” with retrograde loops (1580–1596).</figcaption>
    </figure>

    <h2 style="margin-top: 2.2rem;">Choose a Story</h2>
    <div class="cards">
      <a class="card" href="mars.html">
        <img class="card-img" src="../assets/img/preclik_poster_en.png" alt="Retrograde loops of Mars">
        <div class="card-body">
          <div class="card-tag">Story 1 · 10 min read + video</div>
          <h3>How Kepler Conquered Mars</h3>
          <p>How do you reconstruct the orbit of another planet when you are riding a moving Earth and can only measure directions? The story of 8 arcminutes that toppled two millennia of circular orbits.</p>
          <span class="card-cta">Read the story →</span>
        </div>
      </a>

      <a class="card" href="hudba.html">
        <img class="card-img" src="../assets/img/hudba_intervaly_en.png" alt="Music of the Spheres">
        <div class="card-body">
          <div class="card-tag">Story 2 · 10 min + listening quiz</div>
          <h3>When Planets Sing Out of Tune</h3>
          <p>Kepler believed the planets sang a celestial harmony. Listen to their actual orbital melodies, try our blind audio quiz, and discover where the real symphony of the cosmos actually plays.</p>
          <span class="card-cta">Start listening →</span>
        </div>
      </a>

      <a class="card" href="mesic.html">
        <img class="card-img" src="../assets/img/komora_otvory_en.png" alt="Eclipse in a pinhole camera">
        <div class="card-body">
          <div class="card-tag">Story 3 · 6 min read</div>
          <h3>Why the Moon “Shrinks” in a Pinhole Camera</h3>
          <p>Tycho Brahe was convinced the Moon was one-fifth smaller during solar eclipses than at full moon. In 1604 Prague, Kepler exposed the simple optical illusion that had fooled astronomers for a century.</p>
          <span class="card-cta">Solve the puzzle →</span>
        </div>
      </a>

      <a class="card" href="valdstejn.html">
        <img class="card-img" src="../assets/img/rukopis1608_list_Aa.jpg" alt="Kepler's 1608 Wallenstein horoscope manuscript">
        <div class="card-body">
          <div class="card-tag">Story 4 · 8 min read</div>
          <h3>Kepler’s Horoscope for Wallenstein</h3>
          <p>A historical detective case from 1608 and 1625: which exact birth minute did Kepler calculate for the mysterious “nobleman from Bohemia,” and what does NASA’s modern DE440 ephemeris reveal?</p>
          <span class="card-cta">Open the case →</span>
        </div>
      </a>
    </div>

    <div class="callout" style="margin-top: 2.2rem;">
      <strong class="title">Not sure what an equant, opposition, or arcminute is?</strong>
      Check our concise <a href="slovnicek.html">Visual Glossary of 10 Key Terms</a> — no textbook jargon, just one vivid everyday analogy per concept.
    </div>
  </main>
"""

    render_page("cs", "index.html", "Keplerova Praha — Jak se měří nebe", index_cs, is_home=True)
    render_page("en", "index.html", "Kepler’s Prague — How to Measure the Sky", index_en, is_home=True)

    # ======================== STORY 1: MARS (CZ & EN) ========================
    mars_cs = """
  <main class="article">
    <div class="meta-line">Příběh 1 · Astronomia nova (Praha, 1609) · cca 10 minut čtení</div>
    <h1>Jak Kepler dobyl Mars</h1>

    <div class="callout">
      <strong class="title">O co tu jde</strong>
      Když se v noci podíváte na oblohu, nevidíte dráhu planety v prostoru — vidíte jen <strong>směr</strong>, kterým leží mezi hvězdami. A navíc sami stojíte na pohybující se Zemi. Jak z takových pozorování zjistit, kudy Mars doopravdy letí?
    </div>

    <h2>1. Na obloze není nakreslená dráha</h2>
    <p>Mars se mezi hvězdami posouvá z noci na noc na východ, ale zhruba každé dva roky zpomalí, zastaví se, několik týdnů couvá a pak se zase rozjede dopředu. Nakreslí tak na nebi proslulou <strong>retrográdní smyčku</strong>. Z pohledu ze Země to vypadá záhadně — ale stačí se podívat shora na závod dvou běžců na oválu: když rychlejší Země na vnitřní dráze předbíhá pomalejší Mars, zdá se nám na chvíli, že Mars couvá.</p>

    <figure>
      <video controls preload="metadata" poster="assets/img/preclik_poster_cs.png">
        <source src="assets/video/preclik_marsu_1580_1596.mp4" type="video/mp4">
      </video>
      <figcaption>Dva pohledy na tentýž pohyb Marsu v letech 1580–1596: <strong>vlevo</strong> skutečné oběhy Země a Marsu kolem Slunce, <strong>vpravo</strong> stejná šipka pohledu kreslí Keplerův geocentrický preclík se zpětnými smyčkami.</figcaption>
    </figure>

    <h2>2. Tychonův poklad: přesnost bez dalekohledu</h2>
    <p>Když Johannes Kepler v roce 1600 přijel do Prahy a Benátek nad Jizerou za dánským astronomem <strong>Tychonem Brahe</strong>, neměl k dispozici dalekohled (ten Galileo namířil na nebe až o devět let později). Měl ale něco jiného: dvacet let měření z obřích kovových kvadrantů a sextantů s přesností kolem <strong>1 až 2 obloukových minut</strong> — zhruba třicetiny průměru úplňku.</p>

    <figure>
      <img src="assets/img/tycho_nastenny_kvadrant.jpg" alt="Tychonův nástěnný kvadrant">
      <figcaption>Tychonův slavný nástěnný kvadrant: přesnost měření úhlů pouhým okem dosahovala hranice lidského zraku.</figcaption>
    </figure>

    <h2>3. První past: model může dobře předpovídat směr a přesto lhát</h2>
    <p>Kepler nejdřív zkusil zachránit klasickou kruhovou dráhu. Posunul Slunce mimo střed kružnice a přidal tzv. <strong>ekvant</strong> — bod, ze kterého planeta vypadá, jako by jela rovnoměrně na tempomat. Jeho „zástupná hypotéza“ dokázala vystihnout všechny Tychonovy opozice Marsu s chybou pod 2 obloukové minuty!</p>

    <figure>
      <img src="assets/img/geometrie_zastupna_hypoteza.png" alt="Geometrie zástupné hypotézy">
      <figcaption>Kružnice s posunutým středem a ekvantem (excentricity jsou pro čitelnost zvětšené). Dokázala výborně napodobit směr Marsu v opozicích, ale selhala při kontrole vzdáleností.</figcaption>
    </figure>

    <p>Jenže Kepler udělal něco, co dodnes definuje poctivou vědu: <strong>otestoval model na jiné vlastnosti</strong>, než podle které ho nastavil. Zkontroloval, jak vysoko nad nebo pod rovinou zemské dráhy se Mars jeví — a ukázalo se, že model dává špatnou vzdálenost. Když vzdálenost opravil (tzv. půlená výstřednost), směr Marsu v mezipolohách ujel o <strong>8 obloukových minut</strong>.</p>

    <figure>
      <img src="assets/img/mars_8min_srovnani.png" alt="Odchylka kruhových modelů od elipsy — slavných 8 minut">
      <figcaption>Proč padla kružnice: zástupná hypotéza (červeně) sedí ve směru do 2,5′, ale lže ve vzdálenosti. Kružnice se správnou vzdáleností (modře) ujede až o 8–9 obloukových minut — víc než čtyřnásobek Tychonovy chyby.</figcaption>
    </figure>

    <div class="callout">
      <strong class="title">Slavná věta z roku 1609</strong>
      Osm obloukových minut je jen čtvrtina průměru úplňku. Jiný astronom by nad tím mávl rukou. Kepler ale Tychonovým měřením věřil natolik, že napsal: <em>„Těchto jediných osm minut ukázalo cestu k reformě celé astronomie.“</em>
    </div>

    <h2>4. Mars jako kosmický maják: nejdřív změřit Zemi</h2>
    <p>Aby mohl změřit dráhu Marsu, musel Kepler nejprve přesně znát dráhu naší vlastní pozorovatelny — Země. Vymyslel geniální trik: Mars oběhne Slunce za <strong>687 dní</strong>. Kdykoli se na něj podíváme po přesně 687 dnech, stojí Mars v prostoru na <strong>téměř stejném místě</strong> — ale Země mezitím oběhla skoro dva roky a je jinde.</p>
    <p>Dva různé směry k témuž „majáku“ (Marsu) vytvoří trojúhelník a dovolí zaměřit polohu Země — přesně jako zeměměřiči triangulují vzdálený vrchol hory.</p>

    <figure>
      <img src="assets/img/kepler_1609_triangulace_zeme.png" alt="Keplerův dřevořez triangulace Země z roku 1609">
      <figcaption>Původní Keplerův dřevořez z <em>Astronomia nova</em> (1609): Mars jako pevný maják umožňuje bod po bodu zmapovat dráhu Země.</figcaption>
    </figure>

    <h2>5. Vejce, „baculatá dráha“ a elipsa</h2>
    <p>Jakmile znal dráhu Země, obrátil postup a bod po bodu zaměřil dráhu Marsu. Ukázalo se, že mezi kružnicí a jeho původním „vejcem“ zůstává tenký srpek — <strong>lunula</strong>. Přesně uprostřed mezi kružnicí a vejcem ležela čistá, jednoduchá křivka známá už od antického Řecka: <strong>elipsa</strong> se Sluncem v jednom ohnisku.</p>

    <figure>
      <img src="assets/img/kepler_1609_lunula_elipsa.png" alt="Keplerův dřevořez lunuly a elipsy">
      <figcaption>Originální dřevořez z roku 1609: skutečná dráha Marsu je na bocích nepatrně „splácnutá“ dovnitř oproti kružnici — právě o tu tenkou lunulu, která z kružnice dělá elipsu.</figcaption>
    </figure>

    <div class="takeaway">
      <strong>Jednou větou:</strong> Kepler nezbořil dva tisíce let starou představu o kruhových drahách geniální intuicí, ale trpělivou triangulací a respektem k 8 obloukovým minutám v Tychonových datech.
    </div>

    <div class="pager">
      <a href="index.html">← Zpět na úvod</a>
      <a href="hudba.html">Další: Když planety zpívají falešně →</a>
    </div>
  </main>
"""

    mars_en = """
  <main class="article">
    <div class="meta-line">Story 1 · Astronomia Nova (Prague, 1609) · ~10 min read</div>
    <h1>How Kepler Conquered Mars</h1>

    <div class="callout">
      <strong class="title">The core question</strong>
      When you look up at the night sky, no orbit is drawn among the stars — you only see a <strong>direction</strong>. Worse still, you are observing from a moving Earth. How can you reconstruct the true shape of Mars’s orbit from directions alone?
    </div>

    <h2>1. There is no orbit painted on the sky</h2>
    <p>Night after night, Mars drifts eastward against the stars — until roughly every two years it slows down, halts, drifts backwards for weeks, and then resumes its forward march, tracing a <strong>retrograde loop</strong>. From Earth it looks mysterious, yet from above it is simply a race on an oval track: as faster inner Earth overtakes slower outer Mars, Mars briefly appears to move backwards.</p>

    <figure>
      <video controls preload="metadata" poster="../assets/img/preclik_poster_en.png">
        <source src="../assets/video/preclik_marsu_1580_1596_en.mp4" type="video/mp4">
      </video>
      <figcaption>Two views of the exact same motion (1580–1596): Earth and Mars orbiting the Sun (<strong>left</strong>), while the same line of sight traces Kepler’s geocentric pretzel with retrograde loops (<strong>right</strong>).</figcaption>
    </figure>

    <h2>2. Tycho’s treasure: precision before the telescope</h2>
    <p>When Johannes Kepler arrived in Prague in 1600 to work with Danish astronomer <strong>Tycho Brahe</strong>, nobody had yet pointed a telescope at the sky. What Tycho possessed was twenty years of naked-eye sightings made with giant brass quadrants and sextants — accurate to <strong>1–2 arcminutes</strong>, about one-fifteenth of the full Moon’s width.</p>

    <figure>
      <img src="../assets/img/tycho_nastenny_kvadrant.jpg" alt="Tycho's mural quadrant">
      <figcaption>Tycho Brahe’s famous mural quadrant, pushing naked-eye positional astronomy to the physical limit of human vision.</figcaption>
    </figure>

    <h2>3. The first trap: a model can match directions and still be wrong</h2>
    <p>Kepler first tried to save the circle. He shifted the Sun off-center and added an <strong>equant</strong> — a point from which the planet appears to cruise at steady speed. His “vicarious hypothesis” matched all twelve of Tycho’s Mars oppositions to better than 2 arcminutes!</p>

    <figure>
      <img src="../assets/img/geometrie_zastupna_hypoteza_en.png" alt="Geometry of the vicarious hypothesis">
      <figcaption>An off-center circle with an equant (eccentricities exaggerated for clarity). It nailed Mars’s directions at opposition, yet failed when tested on distances.</figcaption>
    </figure>

    <p>Then Kepler did what defines honest science: he <strong>tested the model on a different observable</strong> than the one used to fit it. Mars’s height above or below the ecliptic betrayed that the model’s distances were wrong. Once Kepler fixed the distances (“bisected eccentricity”), Mars’s directions in between drifted off by <strong>8 arcminutes</strong>.</p>

    <figure>
      <img src="../assets/img/mars_8min_srovnani_en.png" alt="The 8 arcminute discrepancy">
      <figcaption>Why the circle died: the vicarious hypothesis (red) stays within 2.5′ in longitude but gets distances wrong. The distance-correct circle (blue) misses by 8–9 arcminutes — more than four times Tycho’s measurement error.</figcaption>
    </figure>

    <div class="callout">
      <strong class="title">The famous line from 1609</strong>
      Eight arcminutes is just a quarter of the full Moon’s diameter. Another astronomer might have shrugged it off. Kepler trusted Tycho’s data so deeply that he wrote: <em>“These eight minutes alone pointed the way to the reformation of all astronomy.”</em>
    </div>

    <h2>4. Mars as a cosmic lighthouse: measuring Earth first</h2>
    <p>Before mapping Mars, Kepler had to map our own moving observatory — Earth. His trick was brilliant: Mars orbits the Sun every <strong>687 days</strong>. Whenever we observe Mars exactly 687 days apart, Mars sits at the <strong>same point in space</strong>, while Earth has moved somewhere else along its orbit.</p>
    <p>Two sightlines to the same “lighthouse” form a triangle, letting Kepler triangulate Earth’s position just like a surveyor measuring a distant mountain peak.</p>

    <figure>
      <img src="../assets/img/kepler_1609_triangulace_zeme.png" alt="Kepler's 1609 woodcut of Earth triangulation">
      <figcaption>Kepler’s original 1609 woodcut from <em>Astronomia Nova</em>: using Mars as a fixed beacon to chart Earth’s orbit point by point.</figcaption>
    </figure>

    <h2>5. The egg, the “chubby orbit,” and the ellipse</h2>
    <p>Once Earth’s orbit was known, Kepler reversed the triangulation and plotted Mars point by point. Between a circle and his earlier oval “egg” sat a thin crescent — a <strong>lunule</strong>. Right in the middle lay a clean, classical curve known since ancient Greece: an <strong>ellipse</strong> with the Sun at one focus.</p>

    <figure>
      <img src="../assets/img/kepler_1609_lunula_elipsa.png" alt="Kepler's 1609 woodcut of the lunule and ellipse">
      <figcaption>Original 1609 woodcut: Mars’s true orbit dips slightly inward from the circle on its flanks — by the exact crescent that turns a circle into an ellipse.</figcaption>
    </figure>

    <div class="takeaway">
      <strong>In one sentence:</strong> Kepler didn’t topple 2,000 years of circular orbits by mystical guesswork, but by patient triangulation and refusing to ignore 8 arcminutes in Tycho’s data.
    </div>

    <div class="pager">
      <a href="index.html">← Back to Home</a>
      <a href="hudba.html">Next: When Planets Sing Out of Tune →</a>
    </div>
  </main>
"""

    render_page("cs", "mars.html", "Jak Kepler dobyl Mars — Keplerova Praha", mars_cs)
    render_page("en", "mars.html", "How Kepler Conquered Mars — Kepler’s Prague", mars_en)

    # ======================== STORY 2: MUSIC OF THE SPHERES (CZ & EN) ========================
    hudba_cs = """
  <main class="article">
    <div class="meta-line">Příběh 2 · Harmonices Mundi (1619) · cca 10 minut + poslechový kvíz</div>
    <h1>Když planety zpívají falešně</h1>

    <div class="callout">
      <strong class="title">O co tu jde</strong>
      Elipsa vysvětlila, <em>jak</em> se planety pohybují, ale ne <em>proč</em>. Kepler věřil, že Sluneční soustava je naladěná jako hudební akord. Pojďme si ty planety opravdu pustit — a pak poctivě otestovat, jestli slyšíme božskou harmonii, nebo náhodu.
    </div>

    <h2>1. Jak planeta „zpívá“ svou dráhu</h2>
    <p>Když planeta obíhá po elipse, u Slunce (v perihéliu) zrychlí a daleko od Slunce (v aféliu) zpomalí. Kepler převedl poměr její největší a nejmenší úhlové rychlosti na <strong>hudební interval</strong>. Čím je dráha protáhlejší, tím větší rozsah tónů planeta vyzpívá. Země má dráhu skoro kruhovou — její zpěv je podle Keplera jen smutný půltón <strong>mi–fa–mi</strong> (<em>miseria et fames</em>, bída a hlad).</p>

    <figure>
      <img src="assets/img/hudba_intervaly.png" alt="Hudební intervaly planet podle Keplera">
      <figcaption>Skutečné poměry rychlostí planet ve srovnání s čistými hudebními intervaly, které jim přiřadil Kepler v roce 1619. Země a Saturn sedí překvapivě blízko, Mars a Merkur ale znatelně „ujíždějí“.</figcaption>
    </figure>

    <div class="quiz-box">
      <h3>🎧 Slepý poslechový kvíz 1: Poznáte tvar dráhy podle sluchu?</h3>
      <p>Níže jsou tři neoznačené planety — jeden oběh trvá 2,5 sekundy. Která má <strong>skoro kruhovou dráhu</strong> (Venuše), která <strong>středně protáhlou</strong> (Jupiter) a která <strong>nejvíc vytaženou elipsu</strong> (Merkur)?</p>
      <div class="audio-grid">
        <div class="audio-card">
          <div class="label">Vzorek A</div>
          <audio controls preload="none" src="assets/audio/prednaska_kviz_vzorek_A.wav"></audio>
        </div>
        <div class="audio-card">
          <div class="label">Vzorek B</div>
          <audio controls preload="none" src="assets/audio/prednaska_kviz_vzorek_B.wav"></audio>
        </div>
        <div class="audio-card">
          <div class="label">Vzorek C</div>
          <audio controls preload="none" src="assets/audio/prednaska_kviz_vzorek_C.wav"></audio>
        </div>
      </div>
      <details>
        <summary>Odhalit řešení kvízu</summary>
        <ul>
          <li><strong>Vzorek A = Venuše</strong> (excentricita 0,0068): téměř dokonalá kružnice — tón je skoro rovný (pohne se jen o 47 centů, tedy necelou polovinu půltónu).</li>
          <li><strong>Vzorek B = Merkur</strong> (excentricita 0,2056): nejvýstřednější planeta! Daleko od Slunce se vleče v hlubokém tónu a u Slunce vystřelí o víc než oktávu a tercii (1444 centů).</li>
          <li><strong>Vzorek C = Jupiter</strong> (excentricita 0,0489): plynulý oblouk o 339 centů (kousek nad malou tercií).</li>
        </ul>
      </details>
    </div>

    <h2>2. Země zpívá mi–fa–mi</h2>
    <figure>
      <img src="assets/img/zeme_mifa.png" alt="Země zpívá mi-fa-mi">
      <figcaption>Porovnání čistého půltónu <em>mi–fa</em> s melodií zemské dráhy.</figcaption>
    </figure>
    <div class="audio-card" style="max-width: 420px;">
      <div class="label">🔊 Poslech: čisté mi–fa vs. Země</div>
      <audio controls preload="none" src="assets/audio/prednaska_zeme_mifa_srovnani.wav"></audio>
    </div>

    <h2>3. Je to kosmická harmonie, nebo jen náhoda?</h2>
    <div class="quiz-box">
      <h3>🎧 Slepý poslechový kvíz 2: Skutečný vesmír vs. náhodný generátor</h3>
      <p>Jeden z těchto dvou šestihlasých akordů hraje <strong>skutečná Sluneční soustava</strong>. Druhý vygeneroval počítač z úplně <strong>náhodných</strong> výstředností. Poznáte, který je skutečný?</p>
      <div class="audio-grid">
        <div class="audio-card">
          <div class="label">Vesmír 1</div>
          <audio controls preload="none" src="assets/audio/prednaska_vesmir_1.wav"></audio>
        </div>
        <div class="audio-card">
          <div class="label">Vesmír 2</div>
          <audio controls preload="none" src="assets/audio/prednaska_vesmir_2.wav"></audio>
        </div>
      </div>
      <details>
        <summary>Odhalit, který vesmír je náš</summary>
        <p><strong>Vesmír 1</strong> je skutečná Sluneční soustava a <strong>Vesmír 2</strong> je náhodná soustava. Pointa? Sluchem je od sebe skoro nerozeznáte — oba akordy zní stejně „nečistě“!</p>
        <p>Když počítač vylosoval <strong>100 000 náhodných soustav</strong>, zhruba <strong>každá osmá</strong> byla k čistým hudebním intervalům stejně blízko (nebo ještě blíž) než naše Sluneční soustava. Keplerova hudba sfér byla krásná, ale statisticky šlo o náhodu.</p>
      </details>
    </div>

    <figure>
      <img src="assets/img/hudba_statistika.png" alt="Statistický test hudby sfér na 100 000 náhodných soustavách">
      <figcaption>Statistická zkouška: kde leží naše Sluneční soustava v porovnání se 100 000 náhodně vygenerovanými soustavami. Na skutečný přírodní zákon to nestačí.</figcaption>
    </figure>

    <h2>4. Finále: kde ve vesmíru hraje opravdová symfonie</h2>
    <p>Přesto Keplerovo hledání nebylo marné — uprostřed knihy o hudbě sfér totiž jako „diamant v popelu“ objevil svůj <strong>třetí zákon</strong>. A moderní astronomie nakonec <em>opravdovou</em> hudbu ve vesmíru našla: jmenuje se <strong>orbitální rezonance</strong>. Když se planety nebo měsíce gravitačně popostrčí při každém setkání, jejich oběžné doby se zamknou do přesných malých celých čísel!</p>

    <figure>
      <img src="assets/img/hudba_rezonance.png" alt="Skutečná symfonie vesmíru — orbitální rezonance">
      <figcaption>Skutečné hudební poměry ve vesmíru: Galileovy měsíce Jupiteru (Io : Europa : Ganymedes = 4 : 2 : 1, dvě čisté oktávy) a sedmiplanetární systém TRAPPIST-1.</figcaption>
    </figure>

    <div class="audio-grid">
      <div class="audio-card">
        <div class="label">🔊 Galileovy měsíce (4 : 2 : 1 — čisté oktávy)</div>
        <audio controls preload="none" src="assets/audio/prednaska_finale_galileovy_mesice.wav"></audio>
      </div>
      <div class="audio-card">
        <div class="label">🔊 Chorál exoplanet TRAPPIST-1 (7 planet v rezonanci)</div>
        <audio controls preload="none" src="assets/audio/prednaska_finale_trappist1_choral.wav"></audio>
      </div>
    </div>

    <figure>
      <video controls preload="metadata">
        <source src="assets/video/rezonance_2_1_librace.mp4" type="video/mp4">
      </video>
      <figcaption>Animace rezonance 2 : 1 — gravitační „metronom“, který udržuje tělesa v přesném rytmu po miliardy let.</figcaption>
    </figure>

    <div class="takeaway">
      <strong>Jednou větou:</strong> Keplerova hudba jednotlivých planet byla statistickou iluzí, ale jeho třetí zákon přežil — a skutečnou vesmírnou harmonii dnes opravdu slyšíme v orbitálních rezonancích měsíců a exoplanet.
    </div>

    <div class="pager">
      <a href="mars.html">← Předchozí: Jak Kepler dobyl Mars</a>
      <a href="mesic.html">Další: Proč se Měsíc v komoře „scvrkne“ →</a>
    </div>
  </main>
"""

    hudba_en = """
  <main class="article">
    <div class="meta-line">Story 2 · Harmonices Mundi (1619) · ~10 min + listening quiz</div>
    <h1>When Planets Sing Out of Tune</h1>

    <div class="callout">
      <strong class="title">The core question</strong>
      The ellipse explained <em>how</em> planets move, but not <em>why</em>. Kepler believed the Solar System was tuned like a musical chord. Let’s actually listen to the planets — and honestly test whether we are hearing cosmic harmony or pure chance.
    </div>

    <h2>1. How a planet “sings” its orbit</h2>
    <p>Along an ellipse, a planet speeds up near the Sun (perihelion) and slows down far away (aphelion). Kepler mapped the ratio of its fastest and slowest angular speeds onto a <strong>musical interval</strong>. The more stretched the orbit, the wider the melody. Earth’s orbit is nearly circular — so to Kepler, Earth sang only a mournful semitone: <strong>mi–fa–mi</strong> (<em>miseria et fames</em>, misery and famine).</p>

    <figure>
      <img src="../assets/img/hudba_intervaly_en.png" alt="Planetary musical intervals according to Kepler">
      <figcaption>Actual planetary speed ratios compared with Kepler’s pure musical intervals (1619). Earth and Saturn land remarkably close, while Mars and Mercury drift noticeably off-key.</figcaption>
    </figure>

    <div class="quiz-box">
      <h3>🎧 Blind Listening Quiz 1: Can you hear the shape of an orbit?</h3>
      <p>Below are three unlabeled planets (one orbit = 2.5 seconds). Which one has a <strong>nearly circular orbit</strong> (Venus), which is <strong>moderately stretched</strong> (Jupiter), and which is the <strong>most eccentric ellipse</strong> (Mercury)?</p>
      <div class="audio-grid">
        <div class="audio-card">
          <div class="label">Sample A</div>
          <audio controls preload="none" src="../assets/audio/prednaska_kviz_vzorek_A.wav"></audio>
        </div>
        <div class="audio-card">
          <div class="label">Sample B</div>
          <audio controls preload="none" src="../assets/audio/prednaska_kviz_vzorek_B.wav"></audio>
        </div>
        <div class="audio-card">
          <div class="label">Sample C</div>
          <audio controls preload="none" src="../assets/audio/prednaska_kviz_vzorek_C.wav"></audio>
        </div>
      </div>
      <details>
        <summary>Reveal the answers</summary>
        <ul>
          <li><strong>Sample A = Venus</strong> (eccentricity 0.0068): almost a perfect circle — the pitch barely budges (47 cents, less than half a semitone).</li>
          <li><strong>Sample B = Mercury</strong> (eccentricity 0.2056): the most eccentric planet! It lingers low far from the Sun and rockets upward by over an octave and a third (1,444 cents) at perihelion.</li>
          <li><strong>Sample C = Jupiter</strong> (eccentricity 0.0489): a smooth sweep of 339 cents (just above a minor third).</li>
        </ul>
      </details>
    </div>

    <h2>2. Earth sings mi–fa–mi</h2>
    <figure>
      <img src="../assets/img/zeme_mifa_en.png" alt="Earth sings mi-fa-mi">
      <figcaption>Comparing a pure musical semitone (<em>mi–fa</em>) against Earth’s orbital pitch curve.</figcaption>
    </figure>
    <div class="audio-card" style="max-width: 420px;">
      <div class="label">🔊 Listen: pure mi–fa vs. Earth’s orbit</div>
      <audio controls preload="none" src="../assets/audio/prednaska_zeme_mifa_srovnani.wav"></audio>
    </div>

    <h2>3. Cosmic harmony, or statistical coincidence?</h2>
    <div class="quiz-box">
      <h3>🎧 Blind Listening Quiz 2: Real Solar System vs. Random Universe</h3>
      <p>One of these two six-voice chords is our <strong>real Solar System</strong>. The other was generated by a computer using <strong>random</strong> eccentricities. Can your ears tell which is real?</p>
      <div class="audio-grid">
        <div class="audio-card">
          <div class="label">Universe 1</div>
          <audio controls preload="none" src="../assets/audio/prednaska_vesmir_1.wav"></audio>
        </div>
        <div class="audio-card">
          <div class="label">Universe 2</div>
          <audio controls preload="none" src="../assets/audio/prednaska_vesmir_2.wav"></audio>
        </div>
      </div>
      <details>
        <summary>Reveal which universe is ours</summary>
        <p><strong>Universe 1</strong> is our real Solar System, and <strong>Universe 2</strong> is the random draw. By ear, they sound equally “out of tune”!</p>
        <p>When we simulated <strong>100,000 random planetary systems</strong>, roughly <strong>1 in 8</strong> landed just as close (or closer) to pure musical intervals as our Solar System. Kepler’s harmony of eccentricities was poetic — but statistically a coincidence.</p>
      </details>
    </div>

    <figure>
      <img src="../assets/img/hudba_statistika_en.png" alt="Statistical test of 100,000 random solar systems">
      <figcaption>Statistical verdict: where our Solar System sits among 100,000 random systems. Not unusual enough to be a physical law.</figcaption>
    </figure>

    <h2>4. Finale: where the real symphony of the cosmos plays</h2>
    <p>Yet Kepler’s quest wasn’t wasted — buried inside <em>Harmonices Mundi</em> he discovered his <strong>Third Law</strong>. And modern astronomy did eventually find genuine musical ratios in space: <strong>orbital resonances</strong>. When moons or exoplanets rhythmically tug on one another, their orbital periods lock into crisp whole-number ratios!</p>

    <figure>
      <img src="../assets/img/hudba_rezonance_en.png" alt="Orbital resonances — the real cosmic symphony">
      <figcaption>True musical ratios in nature: Jupiter’s Galilean moons (Io : Europa : Ganymede = 4 : 2 : 1, two pure octaves) and the seven-planet TRAPPIST-1 resonant chain.</figcaption>
    </figure>

    <div class="audio-grid">
      <div class="audio-card">
        <div class="label">🔊 Galilean Moons (4 : 2 : 1 — pure octaves)</div>
        <audio controls preload="none" src="../assets/audio/prednaska_finale_galileovy_mesice.wav"></audio>
      </div>
      <div class="audio-card">
        <div class="label">🔊 TRAPPIST-1 Exoplanet Choral (7 planets in resonance)</div>
        <audio controls preload="none" src="../assets/audio/prednaska_finale_trappist1_choral.wav"></audio>
      </div>
    </div>

    <figure>
      <video controls preload="metadata">
        <source src="../assets/video/rezonance_2_1_librace_en.mp4" type="video/mp4">
      </video>
      <figcaption>Animation of a 2 : 1 orbital resonance — a gravitational metronome keeping worlds in lockstep for billions of years.</figcaption>
    </figure>

    <div class="takeaway">
      <strong>In one sentence:</strong> Kepler’s musical intervals for individual planets were a statistical illusion, but his Third Law endured — and real cosmic harmony truly exists in the orbital resonances of moons and exoplanets.
    </div>

    <div class="pager">
      <a href="mars.html">← Previous: How Kepler Conquered Mars</a>
      <a href="mesic.html">Next: Why the Moon “Shrinks” in a Pinhole Camera →</a>
    </div>
  </main>
"""

    render_page("cs", "hudba.html", "Když planety zpívají falešně — Keplerova Praha", hudba_cs)
    render_page("en", "hudba.html", "When Planets Sing Out of Tune — Kepler’s Prague", hudba_en)

    # ======================== STORY 3: PINHOLE MOON (CZ & EN) ========================
    mesic_cs = """
  <main class="article">
    <div class="meta-line">Příběh 3 · Keplerova optika (Praha, 1604) · cca 6 minut čtení</div>
    <h1>Proč se Měsíc v dírkové komoře „scvrkne“</h1>

    <div class="callout">
      <strong class="title">O co tu jde</strong>
      Astronomové 16. století měřili zatmění Slunce bezpečně pomocí dírkové komory (<em>camera obscura</em>). A pořád jim vycházela jedna záhada: Měsíc při zatmění vypadal zhruba <strong>o pětinu menší</strong> než při úplňku. Tycho Brahe dokonce věřil, že se Měsíc opravdu zmenšuje!
    </div>

    <h2>1. Hádanka pro oko a kružítko</h2>
    <p>Představte si zatemněnou místnost s malým kulatým otvorem ve stěně a stínítko 10 metrů za ním. Slunce a Měsíc mají na obloze téměř stejný úhlový průměr (asi 0,5°), takže přes ideální bodový otvor by měly na stínítku oba průměr <strong>87,3 mm</strong>.</p>
    <p>Jenže reálný otvor nemůže být bod — jinak by neprošlo skoro žádné světlo. Co se stane s obrazem částečného zatmění, když otvor zvětšíme z 1 mm na 5, 10 a 20 mm?</p>

    <figure>
      <img src="assets/img/komora_otvory.png" alt="Částečné zatmění pro různé průměry otvoru dírkové komory">
      <figcaption>Simulace částečného zatmění Slunce pro průměry otvoru 1 mm, 5 mm, 10 mm a 20 mm (stínítko 10 m za otvorem). Všimněte si, jak se světlý kotouč rozšiřuje ven a tmavý výřez Měsíce se zmenšuje dovnitř.</figcaption>
    </figure>

    <div class="quiz-box">
      <h3>🤔 Zkuste si tipnout před vysvětlením</h3>
      <p>Proč při větším otvoru vypadá Slunce na stínítku <strong>větší</strong>, ale tmavý Měsíc uvnitř zatmění <strong>menší</strong>?</p>
      <details>
        <summary>Zobrazit Keplerovo vysvětlení z roku 1604</summary>
        <p>Každý bod svítícího Slunce promítne na stínítko malé kolečko o velikosti otvoru (říká se tomu <strong>konvoluce</strong>). Na vnějším okraji Slunce se světlo „rozteče“ <strong>ven</strong> o poloměr otvoru na každou stranu — takže Slunce vypadá o celý průměr otvoru <strong>větší</strong>.</p>
        <p>Na okraji tmavého Měsíce se ale světlo okolního Slunce rozteče <strong>dovnitř do stínu</strong> — takže tmavé jádro Měsíce je o celý průměr otvoru <strong>menší</strong>!</p>
      </details>
    </div>

    <h2>2. Kam položí pozorovatel hrot kružítka</h2>
    <p>Když astronom měří kružítkem na stínítku, instinktivně přiloží hrot tam, kde <strong>světlo začíná</strong> (u Slunce) a kde <strong>začíná úplná tma</strong> (u Měsíce). Podívejte se na řez jasem přes střed obrazu:</p>

    <figure>
      <img src="assets/img/komora_profil.png" alt="Řez jasem obrazu Slunce a Měsíce v dírkové komoře">
      <figcaption>Řez jasem při 10mm otvoru: skutečný průměr obou těles je 87,3 mm. Při měření podle okraje polostínu ale pozorovatel naměří Slunce 95,8 mm a Měsíc jen 78,6 mm — poměr 0,82!</figcaption>
    </figure>

    <h2>3. Odkud přesně se vzala Tychonova „pětina“</h2>
    <p>Kepler spočítal, že stačí otvor o průměru zhruba <strong>11 mm</strong> na desetimetrové chodbě, aby poměr zdánlivého průměru Měsíce ke Slunci klesl na <strong>0,80</strong> — tedy přesně tu „pětinu“, která tak mátla Tychona Brahe.</p>

    <figure>
      <img src="assets/img/komora_petina.png" alt="Zdánlivý poměr průměrů Měsíce a Slunce podle velikosti otvoru">
      <figcaption>Čím větší otvor dírkové komory, tím víc se Měsíc zdánlivě „scvrkává“. Keplerova jednoduchá oprava (odečíst poloměr otvoru u Slunce a přičíst ho u Měsíce) záhadu jedním tahem vyřešila.</figcaption>
    </figure>

    <div class="takeaway">
      <strong>Jednou větou:</strong> Měsíc se při zatmění nezmenšuje — jen jsme se dívali na chybu vlastního přístroje. Kepler v Praze roku 1604 ukázal, že k pochopení oblohy musíme nejdřív pochopit cestu světla až na naše stínítko (a do našeho oka).
    </div>

    <div class="pager">
      <a href="hudba.html">← Předchozí: Když planety zpívají falešně</a>
      <a href="valdstejn.html">Další: Keplerův horoskop pro Valdštejna →</a>
    </div>
  </main>
"""

    mesic_en = """
  <main class="article">
    <div class="meta-line">Story 3 · Kepler’s Optics (Prague, 1604) · ~6 min read</div>
    <h1>Why the Moon “Shrinks” in a Pinhole Camera</h1>

    <div class="callout">
      <strong class="title">The core question</strong>
      Sixteenth-century astronomers safely measured solar eclipses with a pinhole camera (<em>camera obscura</em>). Yet they kept hitting the same baffling result: during an eclipse, the Moon looked about <strong>one-fifth smaller</strong> than at full moon. Tycho Brahe even suspected the Moon physically shrank!
    </div>

    <h2>1. A puzzle for the eye and dividers</h2>
    <p>Picture a darkened room with a small round aperture in the wall and a projection screen 10 meters behind it. Because the Sun and Moon have nearly the same angular size on the sky (~0.5°), an idealized pinpoint hole would project both as disks <strong>87.3 mm</strong> wide.</p>
    <p>A real aperture cannot be an infinitesimal point, or almost no light gets through. What happens to the projected partial eclipse as we widen the hole from 1 mm to 5, 10, and 20 mm?</p>

    <figure>
      <img src="../assets/img/komora_otvory_en.png" alt="Partial solar eclipse through 1, 5, 10, and 20 mm pinholes">
      <figcaption>Simulated partial solar eclipse through 1 mm, 5 mm, 10 mm, and 20 mm apertures (screen 10 m away). Notice how the bright solar disk swells outward while the dark lunar bite shrinks inward.</figcaption>
    </figure>

    <div class="quiz-box">
      <h3>🤔 Guess before reading the answer</h3>
      <p>Why does a wider pinhole make the bright Sun look <strong>larger</strong> on the screen, yet make the dark Moon silhouetted against it look <strong>smaller</strong>?</p>
      <details>
        <summary>Reveal Kepler’s 1604 solution</summary>
        <p>Every point on the glowing Sun projects a tiny disk the size of the pinhole (mathematically, a <strong>convolution</strong>). Along the Sun’s outer rim, light bleeds <strong>outward</strong> by one pinhole radius on every side — making the Sun look wider by a full pinhole diameter.</p>
        <p>Along the dark Moon’s rim, however, sunlight bleeds <strong>inward into the shadow</strong> — shrinking the dark lunar core by a full pinhole diameter!</p>
      </details>
    </div>

    <h2>2. Where the observer places the compass tip</h2>
    <p>Measuring on the screen with dividers, an astronomer naturally places the point where <strong>light first begins</strong> (for the Sun) and where <strong>full darkness begins</strong> (for the Moon). Look at the brightness cross-section across the center:</p>

    <figure>
      <img src="../assets/img/komora_profil_en.png" alt="Brightness profile of Sun and Moon in a pinhole camera">
      <figcaption>Brightness profile for a 10 mm aperture: both bodies are truly 87.3 mm wide. Measuring the outer edge of the penumbra yields 95.8 mm for the Sun and only 78.6 mm for the Moon — a ratio of 0.82!</figcaption>
    </figure>

    <h2>3. Where Tycho’s “one-fifth” came from</h2>
    <p>Kepler showed that an aperture just <strong>11 mm</strong> wide in a 10-meter chamber drops the apparent Moon-to-Sun ratio to <strong>0.80</strong> — the exact “one-fifth” discrepancy that had puzzled Tycho Brahe.</p>

    <figure>
      <img src="../assets/img/komora_petina_en.png" alt="Apparent Moon-to-Sun diameter ratio vs aperture size">
      <figcaption>The wider the pinhole, the more the Moon appears to “shrink.” Kepler’s simple rule — subtract the aperture radius from the Sun and add it to the Moon — solved the century-old mystery at a stroke.</figcaption>
    </figure>

    <div class="takeaway">
      <strong>In one sentence:</strong> The Moon never shrank during eclipses — astronomers were measuring a built-in artifact of their own instrument. In 1604 Prague, Kepler proved that to trust our view of the sky, we must first understand how light travels to the screen (and into the eye).
    </div>

    <div class="pager">
      <a href="hudba.html">← Previous: When Planets Sing Out of Tune</a>
      <a href="valdstejn.html">Next: Kepler’s Horoscope for Wallenstein →</a>
    </div>
  </main>
"""

    render_page("cs", "mesic.html", "Proč se Měsíc v dírkové komoře scvrkne — Keplerova Praha", mesic_cs)
    render_page("en", "mesic.html", "Why the Moon Shrinks in a Pinhole Camera — Kepler’s Prague", mesic_en)

    # ======================== STORY 4: WALLENSTEIN (CZ & EN) ========================
    valdstejn_cs = """
  <main class="article">
    <div class="meta-line">Příběh 4 · Praha 1608 a 1625 · cca 8 minut čtení</div>
    <h1>Keplerův horoskop pro Valdštejna</h1>

    <div class="callout">
      <strong class="title">O co tu jde</strong>
      Roku 1608 si u císařského matematika Johanna Keplera objednal lékař dr. Stromair horoskop pro „vznešeného pána z Čech“, jehož jméno Kepler prý neznal. Dnes víme, že šlo o pětadvacetiletého <strong>Albrechta z Valdštejna</strong>. Když jsme Keplerova čísla přepočítali moderní efemeridou NASA JPL DE440, vylezla z toho překvapivá detektivka.
    </div>

    <h2>1. Zakázka z roku 1608 a záhada chybějících devíti minut</h2>
    <p>Kepler dostal datum narození <strong>14. září 1583</strong> (tehdy v Čechách ještě platil juliánský kalendář — gregoriánsky 24. září), čas <strong>4 h 30 min po poledni</strong> a zeměpisnou šířku 51°. Sestavil horoskop a přidal podrobný povahopis.</p>

    <div class="two-col">
      <figure style="margin: 0;">
        <img src="assets/img/rukopis1608_list_Aa.jpg" alt="Originální rukopis Keplerova horoskopu z roku 1608">
        <figcaption>Původní rukopis z roku 1608 s pozdějšími poznámkami na okraji.</figcaption>
      </figure>
      <figure style="margin: 0;">
        <img src="assets/img/frisch1858_s293_thema.png" alt="Horoskopické schéma v edici Frisch 1858">
        <figcaption>Čtvercové horoskopické schéma z roku 1608 (tištěná edice Frisch 1858).</figcaption>
      </figure>
    </div>

    <p style="margin-top: 1.4rem;">Jenže když přepočítáme polohy planet a os horoskopu (<em>ascendent</em> a <em>Medium Coeli</em>) moderní efemeridou <strong>JPL DE440</strong>, objeví se zvláštní rozpor:</p>
    <ul>
      <li><strong>Polohy planet jsou na rok 1608 obdivuhodně přesné:</strong> Mars, Venuše a Saturn sedí na <strong>1–2 obloukové minuty</strong>, Slunce na 6′, jen Merkur je o 24′ vedle.</li>
      <li><strong>Osy oblohy ale vůbec nesedí na 4 h 30 min!</strong> Ukazují oblohu přibližně o <strong>9 až 10 minut dříve</strong> — kolem <strong>4 h 20–21 min</strong> pravého slunečního času. V rukopise je u času dokonce připsané drobné číslo „21“.</li>
    </ul>

    <figure>
      <img src="assets/img/valdstejn_cas.png" alt="Kterou hodinu Kepler skutečně spočítal — přepočet DE440">
      <figcaption>Porovnání Keplerových os horoskopu se skutečnou oblohou (DE440): obě zaokrouhlené osy souhlasí kolem 4 h 20–21 min, nikoli v udaných 4 h 30 min.</figcaption>
    </figure>

    <h2>2. Druhý díl roku 1625: „oprava“ času a Valdštejnovy poznámky</h2>
    <p>O sedmnáct let později — v lednu 1625, když už byl Valdštejn mocným vojevůdcem — poslal Keplerovi původní horoskop zpět s vlastními poznámkami na okraji, co se mu v životě opravdu stalo (třeba těžká „uherská nemoc“ ve 22. roce místo předpovězeného 21. roku).</p>
    <p>Kepler tehdy horoskop přepočítal a posunul čas narození na <strong>4 h 36½ min</strong>. A co je nejzajímavější: pouhý převod oblouku, který Kepler uvádí (69° 08′ × 4 časové minuty na stupeň), dá <strong>4 h 36 min 32 s</strong> — jeho dobová aritmetika tedy sedí na dvě sekundy!</p>

    <figure>
      <img src="assets/img/valdstejn_tri_schemata.png" alt="Tři horoskopy vedle sebe: 1608, 1625 a DE440">
      <figcaption>Tři tváře jednoho horoskopu: vlevo Kepler 1608, uprostřed jeho oprava z roku 1625, vpravo moderní DE440 pro přesných 4 h 30 min.</figcaption>
    </figure>

    <h2>3. Co umí rozhodnout matematika — a co už ne</h2>
    <p>Přepočet ukázal i něco cenného o samotné astronomii: v textu z roku 1608 Kepler zmiňuje několik čistě astronomických jevů (velkou konjunkci Saturnu a Jupitera 1603, další v roce 1623, polohu Marsu daleko od Země ve vzdálenosti 2,37 AU) — a <strong>všechny do jednoho sedí s DE440</strong>.</p>
    <p>Matematika tak přesně rozhodla, <em>jaký</em> čas je v číslech schovaný (4 h 20–21 min v roce 1608 a 4 h 36½ min v roce 1625). Proč ale čas v roce 1608 nesouhlasil s udanou půl pátou — jestli šlo o přehlédnutí, přepis, nebo vědomou úpravu — to už z rovnic nevyčteme.</p>

    <div class="takeaway">
      <strong>Jednou větou:</strong> Valdštejnův horoskop je nádhernou ukázkou hranice exaktní vědy: výpočet dokáže s přesností na minutu odhalit, <em>co</em> astronom spočítal, ale nikdy sám neprozradí lidský úmysl za tím.
    </div>

    <div class="pager">
      <a href="mesic.html">← Předchozí: Proč se Měsíc v komoře „scvrkne“</a>
      <a href="slovnicek.html">Slovníček pojmů →</a>
    </div>
  </main>
"""

    valdstejn_en = """
  <main class="article">
    <div class="meta-line">Story 4 · Prague, 1608 &amp; 1625 · ~8 min read</div>
    <h1>Kepler’s Horoscope for Wallenstein</h1>

    <div class="callout">
      <strong class="title">The core question</strong>
      In 1608, a Prague physician named Dr. Stromair commissioned imperial mathematician Johannes Kepler to cast a horoscope for an unnamed “nobleman from Bohemia.” Today we know he was 25-year-old <strong>Albrecht von Wallenstein</strong>. Recomputing Kepler’s numbers with NASA’s modern JPL DE440 ephemeris turns the manuscript into a real historical detective story.
    </div>

    <h2>1. The 1608 commission and nine missing minutes</h2>
    <p>Kepler was given a birth date of <strong>September 14, 1583</strong> (Julian calendar, still used in Bohemia that autumn — September 24 Gregorian), a time of <strong>4:30 PM</strong>, and latitude 51°. He drew up the chart and wrote a detailed character portrait.</p>

    <div class="two-col">
      <figure style="margin: 0;">
        <img src="../assets/img/rukopis1608_list_Aa.jpg" alt="Original 1608 manuscript of Wallenstein's horoscope">
        <figcaption>The original 1608 manuscript with later marginal notes.</figcaption>
      </figure>
      <figure style="margin: 0;">
        <img src="../assets/img/frisch1858_s293_thema.png" alt="Square horoscope chart in Frisch 1858 edition">
        <figcaption>The square horoscope chart from 1608 (Frisch 1858 printed edition).</figcaption>
      </figure>
    </div>

    <p style="margin-top: 1.4rem;">When we check Kepler’s planetary positions and sky axes (<em>Ascendant</em> and <em>Midheaven / MC</em>) against modern <strong>JPL DE440</strong> ephemerides, a striking contrast emerges:</p>
    <ul>
      <li><strong>His planets are remarkably accurate for 1608:</strong> Mars, Venus, and Saturn match modern astronomy within <strong>1–2 arcminutes</strong>, the Sun within 6′, and only Mercury is off by 24′.</li>
      <li><strong>Yet the sky axes do not match 4:30 PM at all!</strong> They correspond to the sky roughly <strong>9–10 minutes earlier</strong> — around <strong>4:20–4:21 PM</strong> true solar time. Even a tiny handwritten “21” appears in the manuscript.</li>
    </ul>

    <figure>
      <img src="../assets/img/valdstejn_cas_en.png" alt="Which exact hour did Kepler compute — DE440 verification">
      <figcaption>Matching Kepler’s sky axes against DE440: both rounded axes agree around 4:20–4:21 PM, clearly away from the stated 4:30 PM.</figcaption>
    </figure>

    <h2>2. Act II in 1625: “correcting” the birth time</h2>
    <p>Seventeen years later — in January 1625, now a powerful military commander — Wallenstein returned the original horoscope with his own marginal notes comparing predictions against his life (for instance, a near-fatal “Hungarian fever” in his 22nd year instead of the predicted 21st).</p>
    <p>Kepler recalculated the chart and shifted the birth time to <strong>4:36½ PM</strong>. A quick check of the arc Kepler cites (69° 08′ × 4 minutes of time per degree) gives <strong>4 h 36 min 32 s</strong> — his period arithmetic checks out to within two seconds!</p>

    <figure>
      <img src="../assets/img/valdstejn_tri_schemata_en.png" alt="Three horoscope charts side by side: 1608, 1625, DE440">
      <figcaption>Three versions side by side: Kepler 1608 (left), his 1625 revision (center), and modern DE440 for the stated 4:30 PM (right).</figcaption>
    </figure>

    <h2>3. What exact calculation can prove — and what it cannot</h2>
    <p>The cross-check also highlights Kepler’s astronomical rigor: every purely astronomical remark in the 1608 text (the 1603 Great Conjunction of Jupiter and Saturn, the next one in 1623, Mars being “very far from Earth” at 2.37 AU) <strong>matches DE440</strong>.</p>
    <p>Math can pinpoint to the minute <em>which</em> clock time is encoded in the numbers (4:20–4:21 PM in 1608, 4:36½ PM in 1625). Why 1608 differed from 4:30 PM — slip, transcription, or deliberate tweak — remains a human question that numbers alone cannot settle.</p>

    <div class="takeaway">
      <strong>In one sentence:</strong> Wallenstein’s horoscope is a crisp lesson in the limits of exact science: calculation can prove to the minute <em>what</em> an astronomer computed, but never the human motive behind it.
    </div>

    <div class="pager">
      <a href="mesic.html">← Previous: Why the Moon “Shrinks” in a Pinhole Camera</a>
      <a href="slovnicek.html">Visual Glossary →</a>
    </div>
  </main>
"""

    render_page("cs", "valdstejn.html", "Keplerův horoskop pro Valdštejna — Keplerova Praha", valdstejn_cs)
    render_page("en", "valdstejn.html", "Kepler’s Horoscope for Wallenstein — Kepler’s Prague", valdstejn_en)

    # ======================== GLOSSARY (CZ & EN) ========================
    slovnicek_cs = """
  <main class="container" style="max-width: 960px;">
    <h1 style="margin-top: 0;">Slovníček 10 pojmů bez učebnicové mlhy</h1>
    <p style="color: var(--muted); max-width: 68ch;">Krátký překladač astronomických slov, na která v příbězích narazíte — vždy jedna srozumitelná představa z běžného života.</p>

    <div class="glossary-grid">
      <div class="term-card">
        <h3>1. Oblouková minuta (′)</h3>
        <div class="metaphor">Šedesátina stupně — asi 1/30 průměru úplňku.</div>
        <p>Úplněk má na obloze asi 30 obloukových minut. Slavných Keplerových <strong>8 minut</strong> je tedy jen čtvrtina úplňku — detail, který ale rozhodl o tvaru planetárních drah.</p>
      </div>
      <div class="term-card">
        <h3>2. Opozice</h3>
        <div class="metaphor">Země přesně mezi Sluncem a Marsem, jako předbíhání na oválu.</div>
        <p>Když je Mars v opozici, svítí na opačné straně oblohy než Slunce (vychází při západu Slunce) a je k Zemi nejblíž.</p>
      </div>
      <div class="term-card">
        <h3>3. Retrográdní smyčka</h3>
        <div class="metaphor">Zdánlivé „couvání“ pomalejšího auta, když ho předjíždíte.</div>
        <p>Planeta ve vesmíru nikdy necouvá — jen ji rychlejší Země na vnitřní dráze na pár týdnů předběhne.</p>
      </div>
      <div class="term-card">
        <h3>4. Ekvant</h3>
        <div class="metaphor">Bod, ze kterého planeta vypadá, že jede na tempomat.</div>
        <p>Starověký geometrický trik: planeta se po kružnici pohybuje nerovnoměrně, ale při pohledu z posunutého bodu (ekvantu) se zdá, že se otáčí stálou úhlovou rychlostí.</p>
      </div>
      <div class="term-card">
        <h3>5. Triangulace</h3>
        <div class="metaphor">Zaměření vzdáleného vrcholu hory ze dvou míst kompasem.</div>
        <p>Když znáte vzdálenost mezi dvěma pozorovatelnami a dva úhly k cíli, trojúhelník přesně určí polohu cíle bez nutnosti k němu dojít.</p>
      </div>
      <div class="term-card">
        <h3>6. Elipsa a excentricita (e)</h3>
        <div class="metaphor">Zploštělá kružnice; číslo e říká, jak moc je „vytažená“.</div>
        <p>Pro <em>e = 0</em> jde o dokonalou kružnici. Venuše má <em>e = 0,007</em> (skoro kruh), Mars <em>0,093</em>, Merkur <em>0,206</em>.</p>
      </div>
      <div class="term-card">
        <h3>7. Perihélium a afélium</h3>
        <div class="metaphor">Nejblíž ke Slunci (nejrychlejší) a nejdál od Slunce (nejpomalejší).</div>
        <p>V perihéliu planeta „padá“ blízko Slunce a zpívá svůj nejvyšší tón; v aféliu zpomalí na nejnižší tón.</p>
      </div>
      <div class="term-card">
        <h3>8. Orbitální rezonance</h3>
        <div class="metaphor">Gravitační metronom — houpání na houpačce v přesném rytmu.</div>
        <p>Když jeden měsíc oběhne přesně dvakrát za jeden oběh souseda (poměr 2 : 1), jejich pravidelná gravitační popostrčení je v tom rytmu udrží.</p>
      </div>
      <div class="term-card">
        <h3>9. Konvoluce (v dírkové komoře)</h3>
        <div class="metaphor">Rozmazání obrázku kulatým razítkem o velikosti otvoru.</div>
        <p>Každý bod světelného zdroje zanechá na stínítku malé kolečko tvaru otvoru. Světlé plochy se tím rozšíří ven, tmavé stíny se zmenší dovnitř.</p>
      </div>
      <div class="term-card">
        <h3>10. JPL DE440</h3>
        <div class="metaphor">Moderní „jízdní řád“ Sluneční soustavy od NASA.</div>
        <p>Extrémně přesný numerický model poloh planet na tisíce let dozadu i dopředu. Používáme ho jako nezávislou kontrolu historických výpočtů z roku 1608.</p>
      </div>
    </div>

    <div class="pager">
      <a href="valdstejn.html">← Zpět na Valdštejna</a>
      <a href="index.html">Zpět na úvod →</a>
    </div>
  </main>
"""

    slovnicek_en = """
  <main class="container" style="max-width: 960px;">
    <h1 style="margin-top: 0;">Glossary of 10 Terms Without Textbook Jargon</h1>
    <p style="color: var(--muted); max-width: 68ch;">A quick plain-English guide to the astronomical words you will encounter in these stories — one everyday image per term.</p>

    <div class="glossary-grid">
      <div class="term-card">
        <h3>1. Arcminute (′)</h3>
        <div class="metaphor">1/60 of a degree — about 1/30 the width of the full Moon.</div>
        <p>The full Moon spans roughly 30 arcminutes. Kepler’s famous <strong>8 arcminutes</strong> is just a quarter of the Moon’s diameter — tiny, yet decisive.</p>
      </div>
      <div class="term-card">
        <h3>2. Opposition</h3>
        <div class="metaphor">Earth directly between the Sun and Mars, like lapping a runner.</div>
        <p>At opposition, Mars shines directly opposite the Sun in our sky (rising at sunset) and passes closest to Earth.</p>
      </div>
      <div class="term-card">
        <h3>3. Retrograde loop</h3>
        <div class="metaphor">A slower car appearing to drift backwards as you overtake it.</div>
        <p>Mars never reverses in space — faster inner Earth simply overtakes it for a few weeks every two years.</p>
      </div>
      <div class="term-card">
        <h3>4. Equant</h3>
        <div class="metaphor">A point from which a planet looks like it’s on cruise control.</div>
        <p>An ancient geometric device: the planet’s true speed varies around a circle, but viewed from the off-center equant point its angular sweep looks steady.</p>
      </div>
      <div class="term-card">
        <h3>5. Triangulation</h3>
        <div class="metaphor">Locating a distant mountain peak from two compass bearings.</div>
        <p>Knowing the baseline between two vantage points and the angles to a target fixes its exact position without ever visiting it.</p>
      </div>
      <div class="term-card">
        <h3>6. Ellipse &amp; eccentricity (e)</h3>
        <div class="metaphor">A slightly stretched circle; e measures how stretched it is.</div>
        <p><em>e = 0</em> is a perfect circle. Venus has <em>e = 0.007</em> (nearly round), Mars <em>0.093</em>, Mercury <em>0.206</em>.</p>
      </div>
      <div class="term-card">
        <h3>7. Perihelion &amp; aphelion</h3>
        <div class="metaphor">Closest to the Sun (fastest) and farthest from it (slowest).</div>
        <p>At perihelion a planet whips past the Sun and sings its highest note; at aphelion it slows to its lowest note.</p>
      </div>
      <div class="term-card">
        <h3>8. Orbital resonance</h3>
        <div class="metaphor">A gravitational metronome — pushing a swing on the beat.</div>
        <p>When one moon completes exactly two orbits for every one of its neighbor (2 : 1), repeated gentle tugs lock them into rhythm.</p>
      </div>
      <div class="term-card">
        <h3>9. Convolution (pinhole camera)</h3>
        <div class="metaphor">Stamping every point of an image with a round pinhole brush.</div>
        <p>Each point of the light source paints a tiny aperture-shaped disk on the screen — swelling bright regions outward and shrinking dark shadows inward.</p>
      </div>
      <div class="term-card">
        <h3>10. JPL DE440</h3>
        <div class="metaphor">NASA’s ultra-precise Solar System timetable.</div>
        <p>A modern numerical ephemeris accurate across millennia. We use it as an independent cross-check on 17th-century calculations.</p>
      </div>
    </div>

    <div class="pager">
      <a href="valdstejn.html">← Back to Wallenstein</a>
      <a href="index.html">Back to Home →</a>
    </div>
  </main>
"""

    render_page("cs", "slovnicek.html", "Slovníček pojmů — Keplerova Praha", slovnicek_cs)
    render_page("en", "slovnicek.html", "Visual Glossary — Kepler’s Prague", slovnicek_en)

    # .nojekyll pro GitHub Pages
    (OUT / ".nojekyll").write_text("", encoding="utf-8")

    # README s postupem pro GitHub Pages
    readme = """# Keplerova Praha / Kepler's Prague (GitHub Pages)

Statický dvojjazyčný (CZ + EN) výběr nejčtivějších kapitol z kurzu `02_Astronomie_a_Optika`, připravený pro nasazení na **GitHub Pages** bez nutnosti programovat.

## Obsah webu
- `index.html` / `en/index.html` — Úvod s 30sekundovou video ukázkou a rozcestníkem
- `mars.html` / `en/mars.html` — Jak Kepler dobyl Mars (8 obloukových minut, triangulace, dřevořezy 1609)
- `hudba.html` / `en/hudba.html` — Když planety zpívají falešně (interaktivní poslechové kvízy + TRAPPIST-1)
- `mesic.html` / `en/mesic.html` — Proč se Měsíc v dírkové komoře „scvrkne“ (Optika 1604)
- `valdstejn.html` / `en/valdstejn.html` — Keplerův horoskop pro Valdštejna (1608/1625 vs. NASA DE440)
- `slovnicek.html` / `en/slovnicek.html` — Slovníček 10 pojmů v běžných přirovnáních

## Jak přegenerovat web
```bash
python3 build_site.py
```
Až budete chtít web pustit do vyhledávačů (Google), změňte v `build_site.py` řádek `NOINDEX = True` na `NOINDEX = False` a znovu spusťte `python3 build_site.py`.

## Jak nasadit na GitHub Pages
1. Vytvořte na GitHubu nový veřejný repozitář (např. `keplerova-praha`).
2. Z této složky (`gh-pages-site`) nahrajte soubory:
   ```bash
   git init
   git add .
   git commit -m "Initial bilingual showcase"
   git branch -M main
   git remote add origin https://github.com/<vas-ucet>/keplerova-praha.git
   git push -u origin main
   ```
3. V repozitáři na GitHubu otevřete **Settings → Pages → Source: Deploy from a branch (`main` / `/ (root)`)** a uložte. Do minuty web poběží na `https://<vas-ucet>.github.io/keplerova-praha/`.
"""
    (OUT / "README.md").write_text(readme, encoding="utf-8")


if __name__ == "__main__":
    prepare_assets()
    build_pages()
    print("OK: Web vygenerovan do", OUT)
