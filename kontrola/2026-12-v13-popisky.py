# Popisky a alt texty po druhej kontrole 25. 12. 2026 (07, 18, 19, 20 opravené) a nová dávka 21, 22 (len koncepty).
# Súbor obsahuje aj všetky staršie platné popisky (v11), aby nad ním mohol bežať over_rad.py.
import os, runpy
_d = os.path.dirname(os.path.abspath(__file__))
_v11 = runpy.run_path(os.path.join(_d, "2026-12-v11-popisky.py"))
IG, TT, ALT = dict(_v11["IG"]), dict(_v11["TT"]), dict(_v11["ALT"])

IG["07-mytus-vecera"] = """Jedlo po 18:00 sa mení na tuk? 🕕 Nie, 18:00 nie je žiadna hranica. O chudnutí rozhoduje hlavne to, koľko za celý deň zješ a vypiješ a koľko energie vydáš. Na čase možno trochu záleží, v príspevku nájdeš, čo zistili štúdie. Pošli to tomu, kto po šiestej neje.

#mytus #chudnutie #vecera #vyziva #fitness"""
TT["07-mytus-vecera"] = ("Jedlo po 18:00 sa mení na tuk?", "Jedlo po 18:00 sa mení na tuk? 🕕 Nie. O chudnutí rozhoduje hlavne to, koľko za celý deň zješ a vypiješ a koľko energie vydáš. Na čase možno trochu záleží – čo zistili štúdie, nájdeš vo videu. Ulož si to! #mytus #chudnutie #vecera #vyziva #fitness", "chill")
ALT["07-mytus-vecera"] = [
    "Jedlo po 18:00 sa mení na tuk? Hodiny ukazujú 18:00",
    "Nie, 18:00 nie je žiadna hranica: o chudnutí rozhoduje hlavne to, koľko za celý deň zješ a vypiješ a koľko energie vydáš. Váhy so stranami zješ a vydáš",
    "Na čase možno trochu záleží: tí, ktorí jedli viac v prvej časti dňa, väčšinou ženy s nadváhou alebo obezitou, schudli za 5 až 16 týždňov diéty o 1 až 2 kg viac. Keď 30 ľudí skúsilo 4 týždne veľké raňajky a 4 týždne veľkú večeru, rozdiel bol takmer nulový. Rozdiel je malý a neistý, štúdií je málo a boli krátke",
    "Večer sa kalórie často skrývajú v jedení pri telke, v čipsoch (100 g asi 530 kcal) a v pive či sladených nápojoch (pol litra asi 200 kcal)",
    "Večer pokojne jedz normálnu porciu s bielkovinami a zeleninou. Ak ťa v noci páli záha, väčšie jedlo si nedávaj tesne pred spaním. Tanier, šípka a mesiac",
    "Pošli to tomu, kto po šiestej neje",
]

IG["18-mytus-kroky"] = """Treba 10 000 krokov denne? 👣 Podľa veľkej analýzy 15 skupín ľudí riziko úmrtia klesalo s krokmi približne do 6 – 8 tisíc (od 60 rokov) a 8 – 10 tisíc (mladší). Iná analýza hornú hranicu nenašla, takže štúdie sa nezhodujú. Ide o pozorovania, nie istý dôkaz príčiny. Najmä keď chodíš málo, aj pár tisíc krokov navyše sa počíta. Ulož si tipy a pošli to kamošovi, ktorý naháňa 10 000 krokov.

#mytus #kroky #chodza #zdravie #fitness"""
TT["18-mytus-kroky"] = ("Treba 10 000 krokov denne?", "Treba 10 000 krokov denne? 👣 Štúdie sa nezhodujú, ale najmä keď chodíš málo, aj pár tisíc krokov navyše sa počíta. Ulož si tipy! #mytus #kroky #chodza #zdravie #fitness", "chill")
ALT["18-mytus-kroky"] = [
    "Treba 10 000 krokov denne? Stopy idúce šikmo hore",
    "Pomáha aj menej: riziko úmrtia klesalo s počtom krokov približne do 6 až 8 tisíc krokov denne u ľudí od 60 rokov a do 8 až 10 tisíc u mladších, potom už výrazne neklesalo. Metaanalýza 15 skupín ľudí, Paluch a kolegovia 2022",
    "Štúdie sa nezhodujú: iná analýza (17 štúdií, 226 889 ľudí) hornú hranicu nenašla: čím viac krokov, tým nižšie riziko, hoci údajov pri veľmi vysokých počtoch bolo málo. Ide o pozorovania, ukazujú súvislosť, nie istý dôkaz, že všetko spôsobili kroky",
    "Pridávaj postupne: zisti, koľko chodíš teraz, krátka prechádzka po jedle, schody namiesto výťahu alebo časť cesty pešo. Ak chodíš málo, aj pár tisíc krokov navyše súvisí s nižším rizikom úmrtia",
    "Ulož si to na neskôr",
]

IG["19-mytus-svalovica"] = """Bez svalovice to nebol dobrý tréning? 💪 Mýtus. Svalovica spoľahlivo neukazuje, či svaly rastú. Keď ten istý cvik opakuješ, svalovica ustupuje a svaly pritom môžu rásť ďalej. Pokrok v sile sleduj podľa opakovaní a záťaže. Ak je bolesť oveľa silnejšia, ako by si čakal, máš tmavý moč alebo veľkú slabosť, hneď vyhľadaj lekársku pomoc (v noci a cez sviatky pohotovosť). Ulož si to a pošli to kamošovi, ktorý bez svalovice nie je spokojný.

#mytus #svalovica #posilnovanie #trening #fitness"""
TT["19-mytus-svalovica"] = ("Bez svalovice to nebolo ono?", "Bez svalovice to nebol dobrý tréning? 💪 Mýtus, svalovica nie je meradlo. Pokrok v sile sleduj podľa opakovaní a záťaže. Ulož si to! #mytus #svalovica #posilnovanie #trening #fitness", "chill")
ALT["19-mytus-svalovica"] = [
    "Bez svalovice to nebolo ono? Zatnutý biceps so znakmi bolesti",
    "Svalovica nie je meradlo: neukazuje spoľahlivo, či bol tréning dobrý, ani či svaly rastú. Najviac sa ozve po novom alebo nezvyklom cviku",
    "Bolí to menej: keď ten istý cvik opakuješ, svalovica ustupuje a svaly pritom môžu rásť ďalej. Mierna svalovica je v poriadku, silná nie je cieľ",
    "Pokrok sleduj podľa čísel: zapisuj si záťaž a počet opakovaní, keď s dobrou technikou zvládneš viac opakovaní alebo väčšiu záťaž, tvoja sila ide hore",
    "Hneď vyhľadaj lekársku pomoc, v noci a cez sviatky pohotovosť, ak je bolesť svalov oveľa silnejšia, ako by si čakal, máš tmavý moč farby čaju alebo koly alebo veľkú slabosť",
    "Ulož si to na tréning",
]

IG["20-novy-zvyk"] = """Nový zvyk za 21 dní? 🌱 V štúdiách to väčšinou trvalo dlhšie, často aj mesiace, a každému inak. Podľa štúdie jeden vynechaný deň nevadí, dôležité je pokračovať. V príspevku sú 3 tipy, ako si zvyk uľahčiť. Ulož si to a pošli to kamošovi s novoročným predsavzatím.

#predsavzatie #zvyky #motivacia #cvicenie #fitness"""
TT["20-novy-zvyk"] = ("Nový zvyk za 21 dní?", "Nový zvyk za 21 dní? 🌱 V štúdiách to väčšinou trvalo dlhšie. Ulož si 3 tipy na predsavzatie! #predsavzatie #zvyky #motivacia #cvicenie #fitness", "drive")
ALT["20-novy-zvyk"] = [
    "Nový zvyk za 21 dní? Tri rastlinky od malej po veľkú",
    "Väčšinou to trvá dlhšie: pri novom každodennom zvyku bol stred 66 dní u 39 z 82 ľudí, u ktorých sa to dalo vypočítať, rozpätie medzi nimi od 18 do 254 dní, štúdia trvala 84 dní a dlhšie časy sú odhad. Vo veľkej štúdii z posilňovní s vyše 30 tisíc ľuďmi trvalo, kým sa z cvičenia stal zvyk, v strede asi 4 až 7 mesiacov",
    "Vynechal si deň? Nevadí, pokračuj. V štúdii jeden vynechaný deň zvyk výrazne nenarušil. Vo veľkej štúdii z posilňovní u 3 zo 4 ľudí platilo, že čím dlhšie nechodili, tým menšia bola šanca, že prídu ďalší deň",
    "Ako si zvyk uľahčiť: rovnaký čas alebo po niečom známom, začni jednoducho, počítaj s mesiacmi",
    "Ulož si to na neskôr",
]

IG["21-vlaknina"] = """Koľko vlákniny denne? 🍎 Odporúčania sa líšia: WHO aj európsky úrad EFSA uvádzajú pre dospelých 25 g denne, Veľká Británia 30 g. Podľa prieskumov ľudia vo väčšine európskych krajín aj v USA zjedia v priemere menej. V príspevku sa dozvieš, kde ju nájdeš a prečo ju pridávať postupne. Ak máš ochorenie čriev, poraď sa s lekárom. Ulož si to na nákup!

#vlaknina #strava #vyziva #zdravejedlo #fitness"""
TT["21-vlaknina"] = ("Koľko vlákniny denne?", "Koľko vlákniny denne? 🍎 WHO a EFSA uvádzajú pre dospelých 25 g, Veľká Británia 30 g. Pridávaj ju postupne! #vlaknina #strava #vyziva #zdravejedlo #fitness", "chill")
ALT["21-vlaknina"] = [
    "Koľko vlákniny denne? Klas obilia, jablko a miska fazule",
    "Odporúčania pre dospelých sa líšia: 25 g denne podľa Svetovej zdravotníckej organizácie aj európskeho úradu EFSA, 30 g denne vo Veľkej Británii. Podľa prieskumov ľudia vo väčšine európskych krajín, v Británii aj v USA zjedia v priemere menej, ako sa odporúča",
    "Kde ju nájdeš: strukoviny ako šošovica a fazuľa, obilniny ako ovsené vločky a celozrnný chlieb, zelenina a ovocie, napríklad mrkva, hruška, maliny",
    "Pridávaj postupne: ak ješ vlákniny málo, pridávaj ju počas niekoľkých dní až týždňov a pi dosť tekutín, pri náhlej veľkej zmene sa môžeš nafukovať. Pri ochorení čriev sa poraď s lekárom",
    "Ulož si to na nákup",
]

IG["22-po-sviatkoch"] = """Späť do gymu po sviatkoch? 🎁➡️🏋️ V štúdiách sa sila pri pauze do 3 – 4 týždňov väčšinou udržala. Potom začne klesať rýchlejšie, takže ak si zdravý, vráť sa čo najskôr. Ak si bol chorý alebo zranený, poraď sa s lekárom, kedy a ako začať. Zameškané tréningy nemusíš dobiehať, stačí pokračovať podľa bežného plánu. Ulož si to a pošli to kamošovi, ktorý po sviatkoch odkladá tréning.

#posilnovna #trening #motivacia #zaciatocnik #fitness"""
TT["22-po-sviatkoch"] = ("Späť do gymu po sviatkoch", "Späť do gymu po sviatkoch? 🎁 Krátku pauzu do 3 – 4 týždňov sila zväčša vydrží, ale nečakaj príliš dlho. Ulož si to! #posilnovna #trening #motivacia #zaciatocnik #fitness", "energia")
ALT["22-po-sviatkoch"] = [
    "Späť do gymu po sviatkoch: darček, šípka a jednoručka",
    "Krátku pauzu sila zväčša vydrží: v štúdiách sa sila pri pauze do 3 až 4 týždňov väčšinou udržala, v jednej štúdii 15 mladých mužov, ktorí predtým 6 týždňov cvičili, po 3 týždňoch pauzy silu ani svaly merateľne nestratili. Platí pre zdravých ľudí, ak si bol chorý alebo zranený, poraď sa s lekárom, kedy a ako začať",
    "Nečakaj príliš dlho: po 3 až 4 týždňoch pauzy začne sila klesať rýchlejšie, v štúdii s doteraz netrénovanými dospelými sila aj svaly počas pauzy 10 týždňov ubudli, ale po návrate sa rýchlo vrátili. Vo veľkej štúdii z posilňovní u 3 zo 4 ľudí platilo, že čím dlhšie nechodili, tým menšia bola šanca, že prídu ďalší deň",
    "Nedobiehaj, pokračuj: zameškané tréningy nemusíš dobiehať navyše, začiatočníkovi stačia 2 až 3 tréningy celého tela týždenne s dňom voľna medzi nimi. Týždeň s tréningom v pondelok, stredu a piatok",
    "Ulož si to na neskôr",
]
