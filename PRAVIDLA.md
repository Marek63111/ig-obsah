# Pravidlá pre príspevky (Instagram marek63111, TikTok marek631111)

Cieľ: rast sledovateľov, neskôr klienti pre osobného trénera. Všetko ZADARMO (nič plateného).

## Obsah
- Jazyk: slovenčina, bez gramatických chýb.
- Príspevky sú anonymné: žiadne meno, mesto, gym, ponuka konzultácie ani kontakt. Pätička grafiky len „Osobný tréner“.
- Účet ako celok nie je tajný: Marekov súkromný účet @marek6311 odkazuje v bio na @marek63111 (dec 2026). Prepojenie s Marekom len cez profil, nie v jednotlivých príspevkoch.
- Žiadne hashtagy s mestom (#zlatemoravce, #nitra ...).
- 5 príspevkov týždenne, mix ~polovica zábavné (situácie z gymu, ankety) a polovica vzdelávacie (technika cvikov, mýty, recepty s bielkovinami).
- Fakty musia byť správne; pri výživových hodnotách písať „približne“.
- Žiadne cudzie memy/obrázky ani postavy chránené autorským právom – len vlastné grafiky.
- Neopakovať témy – pozri ZOZNAM_TEM.md.

## Grafika
- Generátor: nastroje/gen.py (HTML → PNG cez Playwright + /usr/bin/google-chrome), 1080x1350 (4:5).
- Pri dizajne je voľná ruka (farby, rozloženie, štýl). Doterajší štýl – tmavé pozadie #0f1115 a limetkový akcent #b8f34a – sa Marekovi páči, dá sa ním pokračovať.
- Písma: Anton (nadpisy), DM Sans (text), Archivo Black (štítky). line-height nadpisov 1.32 (kvôli diakritike).
- Pred odoslaním vždy skontrolovať vykreslenie (diakritika, prekrývanie).

## Postup každý týždeň
1. Pripraviť 5 príspevkov, nahrať obrázky do priečinka RRRR-MM-tyzdenN/ v tomto repozitári (verejné URL raw.githubusercontent.com/Marek63111/ig-obsah/main/...).
2. TikTok dostáva VIDEÁ, nie obrázky (obrázky tam takmer nikto nevidí). Z grafík každého príspevku sprav video: `python3 nastroje/video.py RRRR-MM-tyzdenN PREFIX tiktok/RRRR-MM-tyzdenN/PREFIX.mp4` a nahraj ich do repozitára. Instagram zostáva pri obrázkoch (Marekovo rozhodnutie, dec 2026).
3. V Bufferi (organizácia „My organization“ 6b1158f3accf0650ff8b4bc5) ich vytvoriť ako KONCEPTY (saveToDraft) pre Instagram (kanál 6b11766d8541f09ecb302dc4, metadata instagram type post, shouldShareToFeed true, obrázky) aj TikTok (kanál 6b117e418541f09ecb309fba, metadata tiktok title, jeden asset typu video s url na .mp4 a thumbnailOffset 1000).
4. Poslať Marekovi náhľady a popisky na schválenie. Bez jeho jasného súhlasu NIČ nezverejňovať.
5. Po schválení koncepty naplánovať do frontu (addToQueue, schedulingType automatic). Bezplatný Buffer: max 10 naplánovaných na kanál.
6. Doplniť témy do ZOZNAM_TEM.md.

## Profil Instagram (nastavený 5. 12. 2026)
- Meno: „Osobný tréner | Fitness tipy“, kategória Fitness tréner, profilovka profil/profilovka.jpg (limetkový kruh s jednoručkou).
- Bio: „Za lepším ja 💪 / Cviky • strava • mindset / Tipy, ktoré fungujú. Ulož si a skús 👇“.
- Highlighty (Cviky, Strava, Mindset …) až keď bude dosť obsahu. Darčeky za sledovanie (napr. plán zadarmo) až pri 30–50 príspevkoch.
- Plán nemeniť: 5 príspevkov týždenne, mix zábavné/vzdelávacie. Január = témy k novoročným predsavzatiam, formát rovnaký.
