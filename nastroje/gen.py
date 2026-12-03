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
  # 1) Vzdelavaci kolotoc: 3 chyby pri drepe
  "01-drep": [
    page(f'<div><div class="tag">TECHNIKA</div><h1>3 chyby pri drepe</h1>'
         f'<div class="sub">Ktoré ti berú výsledky a zaťažujú kolená a chrbát.</div></div><div></div>', "Potiahni ➜"),
    page(f'<div><div class="num">1</div><h2>Kolená padajú dnu</h2></div>'
         f'<div class="body">Pri vstávaní sa kolená zbiehajú k sebe.<br><br><b>Oprava:</b> tlač kolená von, '
         f'nad špičky. Predstav si, že „roztrhávaš“ podlahu chodidlami.</div>', "2 / 5"),
    page(f'<div><div class="num">2</div><h2>Dvíhajú sa päty</h2></div>'
         f'<div class="body">Váha ide na špičky a stráca sa stabilita.<br><br><b>Oprava:</b> váhu drž na strede '
         f'chodidla a pätách. Pomôže aj práca na pohyblivosti členkov.</div>', "3 / 5"),
    page(f'<div><div class="num">3</div><h2>Guľatý chrbát</h2></div>'
         f'<div class="body">Dole sa chrbát zaokrúhli a panva „podsadí“.<br><br><b>Oprava:</b> spevni brucho, '
         f'hruď drž hore a choď len tak hlboko, kým udržíš rovný chrbát.</div>', "4 / 5"),
    page(f'<div><div class="tag">ULOŽ SI TO</div><h2>Skús to na ďalšom tréningu</h2>'
         f'<div class="sub">Sleduj ma pre ďalšie tipy na techniku, jedlo aj zábavu z gymu.</div></div>'
         f'<div><span class="pill">Sleduj pre viac tipov</span></div>', "Ulož si ➜"),
  ],
  # 2) Zabavny kolotoc: typy ludi v gyme
  "02-typy-ludi": [
    page(f'<div><div class="tag">ZÁBAVA</div><h1>Typy ľudí v gyme</h1>'
         f'<div class="sub">Označ kamoša, ktorý je číslo 3.</div></div><div></div>', "Potiahni ➜"),
    page(f'<div><div class="num">1</div><h2>Fotograf</h2></div>'
         f'<div class="body">Séria trvá 20 sekúnd. Fotenie po nej 10 minút. Svetlo musí sedieť.</div>', "2 / 6"),
    page(f'<div><div class="num">2</div><h2>Majiteľ stroja</h2></div>'
         f'<div class="body">Sedí na ňom 40 minút. Z toho 38 minút scrolluje mobil.</div>', "3 / 6"),
    page(f'<div><div class="num">3</div><h2>Ten, čo vynecháva nohy</h2></div>'
         f'<div class="body">„Nohy mám z futbalu.“ Hrával ho naposledy na základnej škole.</div>', "4 / 6"),
    page(f'<div><div class="num">4</div><h2>Rozprávač</h2></div>'
         f'<div class="body">Prišiel na tréning. Odchádza s 0 sériami a 15 novými kamarátmi.</div>', "5 / 6"),
    page(f'<div><div class="tag">PRIZNAJ SA</div><h1>Ktorý si ty?</h1>'
         f'<div class="sub">Napíš číslo do komentára.</div></div><div></div>', "6 / 6"),
  ],
  # 3) Mytus vs fakt
  "03-mytus-brusaky": [
    page(f'<div><div class="tag">MÝTUS VS. FAKT</div><h1>Brušáky spaľujú tuk na bruchu</h1>'
         f'<div class="myth">Stovky brušákov denne = ploché brucho</div></div>'
         f'<div class="body"><b>Fakt:</b> tuk sa nedá spáliť z jedného miesta. Ubúda z celého tela, keď si '
         f'v kalorickom deficite. Brušáky posilnia svaly, no ukáže ich až nižšie % tuku.</div>', "Ulož si ➜"),
  ],
  # 4) Recept
  "04-tvarohova-miska": [
    page(f'<div><div class="tag">RECEPT · 3 MINÚTY</div><h2>Tvarohová miska plná bielkovín</h2></div>'
         f'<div class="body"><ul><li>250 g polotučného tvarohu</li><li>1 banán</li>'
         f'<li>hrsť lesného ovocia</li><li>15 g vlašských orechov</li><li>škorica podľa chuti</li></ul></div>'
         f'<div class="body">Tvaroh rozmiešaj, pridaj nakrájaný banán, ovocie a orechy.<br>'
         f'<b>Približne 35 g bielkovín</b> · cca 500 kcal</div>', "Ulož si ➜"),
  ],
  # 5) Zabavny: pondelok vs piatok
  "05-pondelok-piatok": [
    page(f'<div><div class="tag">KTO VIE, TEN VIE</div><h2>Gym v pondelok vs.&nbsp;v&nbsp;piatok</h2></div>'
         f'<div class="cols"><div class="col"><h3 class="acc">Pondelok</h3><p>Všetky stroje obsadené. '
         f'Rad na lavičku. Každý má nový plán a novú fľašu.</p></div>'
         f'<div class="col"><h3>Piatok</h3><p>Ty, upratovačka a jeden chlapík na bicykli, ktorý tam '
         f'býva odjakživa.</p></div></div>'
         f'<div class="sub">Kedy chodíš ty?</div>', ""),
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
