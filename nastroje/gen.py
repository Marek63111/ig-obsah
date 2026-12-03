"""Generator grafik pre Instagram (1080x1350). Pouzitie: python3 gen.py VYSTUPNY_PRIECINOK"""
import sys, os, html
from playwright.sync_api import sync_playwright

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

ACC = "#b8f34a"   # limetkova (nie cervena)
BG = "#0f1115"
MUTED = "#9aa0aa"
FOOT = "Osobný tréner"

CSS = f"""
html,body{{margin:0;width:1080px;height:1350px}}
body{{background:{BG};color:#f2f2f2;font-family:"DM Sans","Fira Sans",sans-serif;
  display:flex;flex-direction:column;justify-content:space-between;padding:90px;box-sizing:border-box}}
.tag{{font-family:"Archivo Black";letter-spacing:4px;font-size:32px;color:{ACC}}}
h1{{font-family:"Anton";font-size:118px;line-height:1.32;margin:28px 0;text-transform:uppercase}}
h2{{font-family:"Anton";font-size:84px;line-height:1.32;margin:20px 0;text-transform:uppercase}}
.sub{{font-size:46px;line-height:1.3;color:#d6d9de}}
.body{{font-size:48px;line-height:1.35}}
.body b, .acc{{color:{ACC}}}
.num{{font-family:"Anton";font-size:230px;line-height:1;color:{ACC}}}
.foot{{display:flex;justify-content:space-between;font-size:30px;color:{MUTED}}}
.myth{{font-size:52px;color:{MUTED};text-decoration:line-through}}
ul{{margin:0;padding-left:44px}} li{{margin:10px 0}}
.cols{{display:flex;gap:40px}} .col{{flex:1;background:#1a1d23;border-radius:28px;padding:44px}}
.col h3{{font-family:"Anton";font-size:72px;margin:0 0 20px;text-transform:uppercase}}
.col p{{font-size:40px;line-height:1.35;margin:0}}
.pill{{display:inline-block;background:{ACC};color:{BG};font-weight:700;border-radius:60px;padding:18px 36px;font-size:40px}}
"""

def page(inner, foot_right=""):
    return f"""<!DOCTYPE html><html lang="sk"><head><meta charset="utf-8"><style>{CSS}</style></head>
<body>{inner}<div class="foot"><span>{FOOT}</span><span>{foot_right}</span></div></body></html>"""

e = html.escape
POSTS = {
  # 1) Vzdelavaci kolotoc: 3 chyby pri klukoch
  "01-kluky": [
    page(f'<div><div class="tag">TECHNIKA</div><h1>3 chyby pri kľukoch</h1>'
         f'<div class="sub">Najčastejšie chyby pri cviku, ktorý pozná každý.</div></div><div></div>', "Potiahni ➜"),
    page(f'<div><div class="num">1</div><h2>Padajú boky</h2></div>'
         f'<div class="body">Boky sa prehýbajú k zemi a záťaž ide do driekov.<br><br><b>Oprava:</b> spevni brucho '
         f'aj zadok. Telo drž rovno ako dosku od hlavy po päty.</div>', "2 / 5"),
    page(f'<div><div class="num">2</div><h2>Lakte do strán</h2></div>'
         f'<div class="body">Lakte trčia kolmo od tela do tvaru „T“ a trpia ramená.<br><br><b>Oprava:</b> drž lakte '
         f'približne 45° od tela, ruky na šírku o niečo väčšiu ako ramená.</div>', "3 / 5"),
    page(f'<div><div class="num">3</div><h2>Polovičný pohyb</h2></div>'
         f'<div class="body">Pár centimetrov hore a dole sa ešte nepočíta.<br><br><b>Oprava:</b> choď hrudníkom '
         f'takmer k zemi. Ak to ešte nejde, rob kľuky o lavičku alebo z kolien.</div>', "4 / 5"),
    page(f'<div><div class="tag">ULOŽ SI TO</div><h2>Menej opakovaní, ale poriadne</h2>'
         f'<div class="sub">Sleduj ma pre ďalšie tipy na techniku, jedlo aj zábavu z gymu.</div></div>'
         f'<div><span class="pill">Sleduj pre viac tipov</span></div>', "Ulož si ➜"),
  ],
  # 2) Zabavna anketa: toto alebo toto
  "02-toto-alebo-toto": [
    page(f'<div><div class="tag">ANKETA</div><h1>Toto alebo toto?</h1>'
         f'<div class="sub">Gym edícia. Vyber si A alebo B na každej strane.</div></div><div></div>', "Potiahni ➜"),
    page(f'<div><div class="tag">OTÁZKA 1</div><h2>Kedy trénuješ?</h2></div>'
         f'<div class="cols"><div class="col"><h3 class="acc">A</h3><p>Ráno pred prácou, keď je gym prázdny.</p></div>'
         f'<div class="col"><h3>B</h3><p>Večer, keď zo seba potrebuješ dostať celý deň.</p></div></div>', "2 / 6"),
    page(f'<div><div class="tag">OTÁZKA 2</div><h2>Čo uprednostníš?</h2></div>'
         f'<div class="cols"><div class="col"><h3 class="acc">A</h3><p>Voľné váhy: činky a osa.</p></div>'
         f'<div class="col"><h3>B</h3><p>Stroje: sadneš si a ideš.</p></div></div>', "3 / 6"),
    page(f'<div><div class="tag">OTÁZKA 3</div><h2>Čo máš v slúchadlách?</h2></div>'
         f'<div class="cols"><div class="col"><h3 class="acc">A</h3><p>Hudbu, čím hlasnejšie, tým lepšie.</p></div>'
         f'<div class="col"><h3>B</h3><p>Podcast. Za tréning stihneš celú epizódu.</p></div></div>', "4 / 6"),
    page(f'<div><div class="tag">OTÁZKA 4</div><h2>Čo je horšie?</h2></div>'
         f'<div class="cols"><div class="col"><h3 class="acc">A</h3><p>Deň nôh s ťažkými drepmi.</p></div>'
         f'<div class="col"><h3>B</h3><p>Hodina kardia na bežiacom páse.</p></div></div>', "5 / 6"),
    page(f'<div><div class="tag">TVOJ VÝSLEDOK</div><h1>Napíš svoje 4 písmená</h1>'
         f'<div class="sub">Napríklad A B A B do komentára. Uvidíme, kto má rovnaké.</div></div><div></div>', "6 / 6"),
  ],
  # 3) Mytus vs fakt: jedlo po 18:00
  "03-mytus-vecera": [
    page(f'<div><div class="tag">MÝTUS VS. FAKT</div><h1>Po šiestej sa nemá jesť</h1>'
         f'<div class="myth">Jedlo po 18:00 sa mení na tuk</div></div>'
         f'<div class="body"><b>Fakt:</b> na hodine nezáleží. O chudnutí rozhoduje, koľko za celý deň zješ '
         f'a koľko vydáš. Rovnaká večera o deviatej nepriberie viac než o šiestej. Problém je skôr večerné '
         f'ujedanie z nudy.</div>', "Ulož si ➜"),
  ],
  # 4) Recept
  "04-ovsene-palacinky": [
    page(f'<div><div class="tag">RECEPT · 15 MINÚT</div><h2>Ovsené palacinky plné bielkovín</h2></div>'
         f'<div class="body"><ul><li>50 g ovsených vločiek</li><li>1 vajce + 150 g bielkov</li>'
         f'<li>1 zrelý banán</li><li>150 g skyru na plnku</li><li>škorica podľa chuti</li></ul></div>'
         f'<div class="body">Vločky, vajce, bielky a banán rozmixuj, upeč na panvici bez oleja a plň skyrom.<br>'
         f'<b>Približne 45 g bielkovín</b> · cca 540 kcal</div>', "Ulož si ➜"),
  ],
  # 5) Zabavny: Vianoce plan vs realita
  "05-vianoce-plan-realita": [
    page(f'<div><div class="tag">SEZÓNA SVIATKOV</div><h2>Vianoce: plán vs.&nbsp;realita</h2></div>'
         f'<div class="cols"><div class="col"><h3 class="acc">Plán</h3><p>Tréning každý deň. Kapustnica bez chleba. '
         f'Koláče len ochutnám.</p></div>'
         f'<div class="col"><h3>Realita</h3><p>Tretia porcia šalátu, koláče na raňajky a kardio je cesta '
         f'ku chladničke.</p></div></div>'
         f'<div class="sub">Ty si plán, alebo realita?</div>', ""),
  ],
}

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1080, "height": 1350})
    for name, slides in POSTS.items():
        for i, htm in enumerate(slides, 1):
            pg.set_content(htm)
            pg.wait_for_timeout(300)
            pg.screenshot(path=f"{OUT}/{name}-{i}.png")
    b.close()
print("ok")
