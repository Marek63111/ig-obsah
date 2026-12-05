# Pravidlá pre príspevky (Instagram marek63111, TikTok marek631111)

Cieľ: rast sledovateľov, neskôr klienti pre osobného trénera. Všetko ZADARMO (nič plateného).
Marek nechal na dizajne a obsahu voľnú ruku (5. 12. 2026) – každý týždeň však posiela náhľady na schválenie (postup nižšie).

## Obsah
- Jazyk: slovenčina, bez gramatických chýb.
- **Fakty musia byť 100 % správne a opatrne formulované.** Nič nezveličovať ani nezjednodušovať tak, že to prestane platiť
  (príklad: brušáky SPAĽUJÚ kalórie ako každý pohyb, len nespaľujú tuk „z brucha“). Nesľubovať výsledky („o 2 týždne…“).
  Pri výživových hodnotách písať „približne“ a „hodnoty sú orientačné“. Pri receptoch hodnoty prepočítať zo surovín.
- Príspevky sú anonymné: žiadne meno, mesto, gym, ponuka konzultácie ani kontakt. Pätička: vľavo „Osobný tréner“, vpravo @marek63111.
- Účet ako celok nie je tajný: Marekov súkromný účet @marek6311 odkazuje v bio na @marek63111 (dec 2026). Prepojenie s Marekom len cez profil, nie v jednotlivých príspevkoch.
- Účet je LEN o fitness (tvorbu webov sem nemiešať – tú Marek propaguje cez svoj web a iné kanály).
- Žiadne hashtagy s mestom (#zlatemoravce, #nitra ...). **Najviac 5 hashtagov** (limit Instagramu od 12/2025).
- 5 príspevkov týždenne, mix ~polovica zábavné (situácie z gymu, ankety) a polovica vzdelávacie (technika cvikov, mýty, recepty s bielkovinami).
- Formát: kolotoč 4–6 snímok – obálka s otázkou/háčikom → obsah (jedna myšlienka na snímku) → záverečná výzva.
- **Výzvy:** hlavne „Ulož si“, „Pošli kamošovi, ktorý…“ a „Sleduj“. Výzvu „napíš do komentára“ používať len výnimočne
  (približne každý 10. príspevok), kým účet nemá viac sledovateľov – prázdne komentáre pôsobia zle (Marekova požiadavka).
- Žiadne cudzie memy/obrázky ani postavy chránené autorským právom – len vlastné grafiky a ilustrácie.
- Neopakovať témy – pozri ZOZNAM_TEM.md.

## Povinná kontrola faktov (pred odoslaním Marekovi) – omyl si nemôžeme dovoliť
Úloha beží často bez Mareka a nevieme zaručiť najvyššiu úroveň rozmýšľania, preto je táto kontrola povinná pri KAŽDOM príspevku:
1. Vypíš si každé faktické tvrdenie zo snímok aj popisku zvlášť a pri každom si polož otázku: „Platí to vždy a pre každého?“
   Ak nie úplne, preformuluj opatrnejšie („väčšinou“, „pomáha“, „približne“) alebo tvrdenie vyhoď.
2. Výživu, zdravie a techniku cvikov over cez webové vyhľadávanie (dôveryhodné zdroje). Ak sa zdroje nezhodujú, tému vynechaj.
3. Žiadne sľuby výsledkov, čísla bez zdroja, zdravotné rady ani tvrdenia typu „spaľuje tuk“, „lieči“, „za X dní“.
4. Výživové hodnoty receptov prepočítaj zo surovín (bežné hodnoty na 100 g) a zaokrúhli s „približne“.
5. Na koniec si prečítaj celý príspevok ešte raz ako prísny tréner a hľadaj chybu. Pri akejkoľvek pochybnosti radšej jednoduchšia, istá téma.
V správe Marekovi pri každom príspevku jednou vetou uveď, čo si overil.

## Grafika (od 5. 12. 2026 – dizajn podľa Marekovho webu)
- Generátor: `nastroje/gen.py` (HTML → PNG cez Playwright + /usr/bin/google-chrome), 1080x1350 (4:5). Príspevky sú v slovníku POSTS,
  typy snímok: cover, recipe_cover, item, compare, compare_side, listok, ingredients, steps, values, versus, split, statement, cta.
- Ilustrácie (postavičky, cviky, jedlo, ikony) sú vlastné SVG v `nastroje/kresby.py` – pri nových témach dokresliť, čo treba.
- Farby ako web: pozadie #080807, krémová #f3efe4, zlatá #f2c14e. NIKDY červená. Písmo Archivo (súbory v nastroje/fonts, OFL).
- `render()` hlási „!! PRETEKÁ“, ak sa obsah nezmestí – vtedy zmenšiť text/ilustráciu. Vždy si pozrieť vykreslenie (diakritika, prekrývanie).
- Na IG ukladať ako JPG (quality 93, subsampling 0) do priečinka RRRR-MM-…/ (verejné URL raw.githubusercontent.com/Marek63111/ig-obsah/main/...).
- Starý dizajn (limetka) je v nastroje/gen_stary.py – už nepoužívať.

## TikTok
- TikTok dostáva VIDEÁ, nie obrázky. Postup: obálky bez šípky „Potiahni“ cez `gen.render(VYSTUP, None, only_first=True, swipe=False)`,
  k nim ostatné snímky, potom `python3 nastroje/video.py PRIECINOK PREFIX tiktok/RRRR-MM-…/PREFIX.mp4 HUDBA`.
- Hudba je vlastná (`nastroje/hudba.py` → nastroje/hudba/energia|chill|drive.m4a). Humor: drive/energia, technika: energia, mýty a recepty: chill.
- Instagram zostáva pri obrázkoch (Marekovo rozhodnutie, dec 2026).

## Postup každý týždeň
1. Pripraviť 5 príspevkov (gen.py), nahrať obrázky aj TikTok videá do repozitára.
2. V Bufferi (organizácia „My organization“ 6b1158f3accf0650ff8b4bc5) ich vytvoriť ako KONCEPTY (saveToDraft) pre Instagram (kanál 6b11766d8541f09ecb302dc4, metadata instagram type post, shouldShareToFeed true, obrázky s altText) aj TikTok (kanál 6b117e418541f09ecb309fba, metadata tiktok title, jeden asset typu video s url na .mp4 a thumbnailOffset 1000).
3. Poslať Marekovi náhľady a popisky na schválenie. Bez jeho jasného súhlasu NIČ nezverejňovať.
4. Po schválení koncepty naplánovať do frontu (addToQueue, schedulingType automatic). Bezplatný Buffer: max 10 naplánovaných na kanál.
5. Doplniť témy do ZOZNAM_TEM.md.

## Profil Instagram
- Meno: „Osobný tréner | Fitness tipy“, kategória Fitness tréner.
- Profilovka: profil/profilovka.jpg – zlatý kruh s tmavou jednoručkou (farby webu, zmenená 5. 12. 2026). Pri zmene štýlu webu/príspevkov ju zladiť.
- Bio: „Za lepším ja 💪 / Cviky • strava • mindset / Tipy, ktoré fungujú. Ulož si a skús 👇“. Keď bude web online, dať ho do odkazu v bio.
- Príbehy (stories) zatiaľ NEPRIDÁVAŤ – Marek ich chce až neskôr (rozhodnutie 5. 12. 2026). Highlighty (Cviky, Strava, Mindset …) až keď bude dosť obsahu. Darčeky za sledovanie (napr. plán zadarmo) až pri 30–50 príspevkoch.
- Plán nemeniť: 5 príspevkov týždenne, mix zábavné/vzdelávacie. Január = témy k novoročným predsavzatiam, formát rovnaký.
