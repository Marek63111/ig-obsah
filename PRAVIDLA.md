# Pravidlá pre príspevky (Instagram marek63111, TikTok marek631111)

Cieľ: rast sledovateľov, neskôr klienti pre osobného trénera. Všetko ZADARMO (nič plateného).

## Obsah
- Jazyk: slovenčina, bez gramatických chýb.
- Zatiaľ ANONYMNE: žiadne meno, mesto, gym, ponuka konzultácie ani kontakt. Pätička grafiky len „Osobný tréner“.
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
2. V Bufferi (organizácia „My organization“ 6b1158f3accf0650ff8b4bc5) ich vytvoriť ako KONCEPTY (saveToDraft) pre Instagram (kanál 6b11766d8541f09ecb302dc4, metadata instagram type post, shouldShareToFeed true) aj TikTok (kanál 6b117e418541f09ecb309fba, metadata tiktok title).
3. Poslať Marekovi náhľady a popisky na schválenie. Bez jeho jasného súhlasu NIČ nezverejňovať.
4. Po schválení koncepty naplánovať do frontu (addToQueue, schedulingType automatic). Bezplatný Buffer: max 10 naplánovaných na kanál.
5. Doplniť témy do ZOZNAM_TEM.md.
