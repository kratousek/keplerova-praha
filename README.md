# Keplerova Praha / Kepler's Prague (GitHub Pages)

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
