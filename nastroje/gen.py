"""Generátor grafík (dizajn podľa Marekovho webu, od 5. 12. 2026): 1080x1350, Playwright + Chrome.

Použitie:  python3 gen.py VYSTUPNY_PRIECINOK [prefix ...]
Príspevky sú v slovníku POSTS nižšie – každý príspevok je zoznam snímok (HTML kúsky).
Pomocné funkcie: cover, item, compare, listok, statement, cta.
"""
import os, sys, html
from playwright.sync_api import sync_playwright
import kresby as K

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")
HANDLE = "@trenujsrozumom"
FOOT = "Osobný tréner"

THEMES = {
    "zlata": dict(bg="#080807", ink="#f3efe4", gold="#f2c14e", goldink="#17130a",
                  glow="rgba(242,193,78,.17)", goldsoft="rgba(242,193,78,.10)", goldline="rgba(242,193,78,.34)",
                  card="#121210"),
    "limetka": dict(bg="#0f1115", ink="#f2f2f2", gold="#b8f34a", goldink="#0f1115",
                    glow="rgba(184,243,74,.14)", goldsoft="rgba(184,243,74,.09)", goldline="rgba(184,243,74,.32)",
                    card="#15181d"),
}

LATIN = "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"
LATIN_EXT = "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF"


def css(t):
    return f"""
@font-face{{font-family:'Archivo';src:url('file://{FONTS}/archivo-latin-ext-wdth-normal.woff2') format('woff2');
  font-weight:100 900;font-stretch:62% 125%;unicode-range:{LATIN_EXT}}}
@font-face{{font-family:'Archivo';src:url('file://{FONTS}/archivo-latin-wdth-normal.woff2') format('woff2');
  font-weight:100 900;font-stretch:62% 125%;unicode-range:{LATIN}}}
:root{{--bg:{t['bg']};--ink:{t['ink']};--ink2:color-mix(in srgb,{t['ink']} 74%,transparent);
  --ink3:color-mix(in srgb,{t['ink']} 46%,transparent);--gold:{t['gold']};--goldink:{t['goldink']};
  --goldsoft:{t['goldsoft']};--goldline:{t['goldline']};--card:{t['card']};--line:color-mix(in srgb,{t['ink']} 11%,transparent)}}
*{{box-sizing:border-box}}
html,body{{margin:0;width:1080px;height:1350px}}
body{{background:var(--bg);color:var(--ink);font-family:'Archivo','Noto Color Emoji',sans-serif;position:relative;overflow:hidden;
  -webkit-font-smoothing:antialiased}}
.glow{{position:absolute;inset:0;background:radial-gradient(1000px 640px at 50% -12%,{t['glow']},transparent 70%)}}
.grain{{position:absolute;inset:0;opacity:.07;mix-blend-mode:screen;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='260' height='260'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 1 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")}}
.wrap{{position:absolute;inset:0;padding:72px 84px 64px;display:flex;flex-direction:column}}
.top{{display:flex;justify-content:space-between;align-items:center;min-height:62px;position:relative;z-index:2}}
.tag{{font-weight:800;font-size:25px;letter-spacing:.17em;text-transform:uppercase;color:var(--gold);
  background:var(--goldsoft);border:2px solid var(--goldline);padding:13px 24px 12px;border-radius:999px}}
.count{{font-stretch:75%;font-weight:700;font-size:30px;color:var(--ink3);letter-spacing:.08em}}
.main{{flex:1;display:flex;flex-direction:column;position:relative;z-index:2;min-height:0}}
.h{{font-stretch:66%;font-weight:850;text-transform:uppercase;line-height:1.02;letter-spacing:-.005em;margin:0}}
.g{{color:var(--gold)}}
.sub{{font-size:40px;line-height:1.32;color:var(--ink2);font-weight:450;margin:0}}
.sub b{{color:var(--ink);font-weight:700}}
.foot{{display:flex;justify-content:space-between;align-items:center;font-size:23px;letter-spacing:.16em;text-transform:uppercase;
  font-weight:700;color:var(--ink3);position:relative;z-index:2}}
.foot .handle{{letter-spacing:.02em;text-transform:none;font-weight:650;font-size:26px}}
.swipe{{display:inline-flex;gap:16px;align-items:center;background:var(--gold);color:var(--goldink);font-weight:800;
  font-size:30px;padding:19px 34px 18px;border-radius:999px}}
.ghost{{position:absolute;font-stretch:62%;font-weight:900;color:transparent;-webkit-text-stroke:3px color-mix(in srgb,var(--ink) 15%,transparent);
  text-transform:uppercase;line-height:.78;z-index:1;white-space:nowrap}}
.illus{{display:flex;align-items:center;justify-content:center;min-height:0}}
.illus svg{{width:100%;height:100%}}
.card{{background:var(--card);border:2px solid var(--line);border-radius:30px}}
.fix{{background:var(--goldsoft);border:2px solid var(--goldline);border-radius:28px;padding:30px 36px;font-size:37px;line-height:1.32}}
.fix b{{color:var(--gold);font-weight:800}}
.lbl{{font-stretch:75%;font-weight:850;letter-spacing:.1em;font-size:32px;text-transform:uppercase}}
.row{{display:flex;gap:30px;align-items:center}}
"""


def page(t, inner, count="", tag="", foot_right=None, ghost=""):
    fr = foot_right if foot_right is not None else f'<span class="handle">{HANDLE}</span>'
    return f"""<!DOCTYPE html><html lang="sk"><head><meta charset="utf-8"><style>{css(t)}</style></head><body>
<div class="glow"></div>{ghost}<div class="grain"></div>
<div class="wrap"><div class="top">{f'<span class="tag">{tag}</span>' if tag else '<span></span>'}<span class="count">{count}</span></div>
<div class="main">{inner}</div>
<div class="foot"><span>{FOOT}</span>{fr}</div></div></body></html>"""


SWIPE = '<span class="swipe">Potiahni <svg width="34" height="22" viewBox="0 0 34 22"><path d="M2 11h28M21 2l10 9-10 9" stroke="currentColor" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></span>'


# ------------------------------------------------------------------ typy snímok
def cover(title, sub, illus, title_size=150, illus_h=520, sub_size=40):
    inner = f"""<h1 class="h" style="font-size:{title_size}px;margin-top:30px">{title}</h1>
<p class="sub" style="margin-top:22px;font-size:{sub_size}px">{sub}</p>
<div style="flex:1;min-height:10px"></div>
<div class="illus" style="height:{illus_h}px">{illus}</div>
<div style="display:flex;justify-content:flex-end;margin:18px 0 22px">{SWIPE}</div>"""
    return dict(inner=inner, ghost="")


def _meter(label, val):
    dots = "".join(f'<span style="width:30px;height:30px;border-radius:50%;display:inline-block;'
                   f'{"background:var(--gold)" if i < val else "border:3px solid var(--goldline)"}"></span>' for i in range(5))
    return f"""<div class="row" style="justify-content:space-between;padding:16px 0;border-top:2px solid var(--line)">
<span class="lbl" style="font-size:28px;color:var(--ink2)">{label}</span><span class="row" style="gap:12px">{dots}</span></div>"""


def item(num, title, text, illus, hint, meters=(), title_size=124, illus_h=500):
    m = "".join(_meter(a, b) for a, b in meters)
    inner = f"""
<div class="illus" style="height:{illus_h}px;margin-top:0">{illus}</div>
<h2 class="h" style="font-size:{title_size}px;margin-top:6px">{title}</h2>
<p class="sub" style="margin-top:14px;color:var(--ink)">{text}</p>
<div style="flex:1;min-height:16px"></div>
<div style="margin-bottom:18px">{m}</div>
<div class="fix" style="font-size:32px;margin-bottom:22px;padding:24px 32px"><b>Poznáš ho podľa:</b> {hint}</div>"""
    return dict(inner=inner, ghost=f'<div class="ghost" style="font-size:520px;left:-24px;top:40px">{num}</div>')


def _box(svg, ok, txt, ill_h, pad="18px 22px"):
    badge = K.svg("0 0 80 80", K.badge_ok(40, 40, 36) if ok else K.badge_x(40, 40, 36), 'width="58" height="58"')
    col = "var(--gold)" if ok else "var(--ink3)"
    return f"""<div class="card" style="flex:1;position:relative;padding:{pad};{'border-color:var(--goldline)' if ok else ''}">
<div class="row" style="gap:14px;position:absolute;left:22px;top:20px;z-index:2">{badge}<span class="lbl" style="color:{col}">{txt}</span></div>
<div class="illus" style="height:{ill_h}px">{svg}</div></div>"""


def compare(label, title, zle, dobre, fix, zle_txt="Zle", dobre_txt="Správne", ill_h=268, title_size=112, note=""):
    n = f'<div class="lbl" style="color:var(--ink3);font-size:26px;margin-top:14px">{note}</div>' if note else ""
    inner = f"""
<div class="lbl" style="color:var(--gold);margin-top:26px">{label}</div>
<h2 class="h" style="font-size:{title_size}px;margin-top:8px">{title}</h2>{n}
<div style="display:flex;flex-direction:column;gap:20px;margin-top:30px">{_box(zle, False, zle_txt, ill_h, "64px 22px 14px")}{_box(dobre, True, dobre_txt, ill_h, "64px 22px 14px")}</div>
<div style="flex:1;min-height:20px"></div>
<div class="fix" style="margin-bottom:22px">{fix}</div>"""
    return dict(inner=inner, ghost="")


def compare_side(label, title, zle, dobre, fix, zle_txt="Zle", dobre_txt="Správne", ill_h=500, title_size=112, note=""):
    n = f'<div class="lbl" style="color:var(--ink3);font-size:26px;margin-top:14px">{note}</div>' if note else ""
    inner = f"""
<div class="lbl" style="color:var(--gold);margin-top:26px">{label}</div>
<h2 class="h" style="font-size:{title_size}px;margin-top:8px">{title}</h2>{n}
<div style="display:flex;gap:22px;margin-top:30px">{_box(zle, False, zle_txt, ill_h, "92px 14px 18px")}{_box(dobre, True, dobre_txt, ill_h, "92px 14px 18px")}</div>
<div style="flex:1;min-height:20px"></div>
<div class="fix" style="margin-bottom:22px">{fix}</div>"""
    return dict(inner=inner, ghost="")


def listok(label, title, rows, title_size=108, outro=""):
    rws = ""
    for i, (ico, head, txt) in enumerate(rows, 1):
        rws += f"""<div class="card row" style="padding:26px 30px;gap:30px">
<div style="width:96px;height:96px;flex:none;border-radius:24px;background:var(--goldsoft);border:2px solid var(--goldline);display:flex;align-items:center;justify-content:center">
{(ico if ico.startswith('<svg') else K.ikona(ico)).replace('<svg ', '<svg width="60" height="60" ', 1)}</div>
<div><div style="font-size:41px;font-weight:750;line-height:1.15">{head}</div>
<div style="font-size:32px;color:var(--ink2);line-height:1.3;margin-top:6px">{txt}</div></div></div>"""
    inner = f"""<div class="lbl" style="color:var(--gold);margin-top:30px">{label}</div>
<h2 class="h" style="font-size:{title_size}px;margin-top:10px">{title}</h2>
<div style="flex:1"></div><div style="display:flex;flex-direction:column;gap:20px">{rws}</div>
<div style="flex:1"></div>{outro}"""
    return dict(inner=inner, ghost="")


def statement(label, title, text, illus="", illus_h=470, title_size=124, ghost_word="", extra=""):
    ill = f'<div class="illus" style="height:{illus_h}px;margin-top:20px">{illus}</div>' if illus else ""
    inner = f"""<div class="lbl" style="color:var(--gold);margin-top:30px">{label}</div>
<h2 class="h" style="font-size:{title_size}px;margin-top:10px">{title}</h2>{ill}
<p class="sub" style="margin-top:26px">{text}</p><div style="flex:1"></div>{extra}"""
    return dict(inner=inner, ghost="")


def cta(title, rows, title_size=150, note="", extra=""):
    rws = ""
    for ico, txt in rows:
        rws += f"""<div class="row" style="gap:30px;padding:24px 0;border-top:2px solid var(--line)">
<div style="width:90px;height:90px;flex:none;border-radius:50%;background:var(--goldsoft);border:2px solid var(--goldline);display:flex;align-items:center;justify-content:center">
{K.ikona(ico).replace('<svg ', '<svg width="52" height="52" ')}</div>
<div style="font-size:40px;line-height:1.25;font-weight:600">{txt}</div></div>"""
    inner = f"""<div style="flex:1"></div><h2 class="h" style="font-size:{title_size}px">{title}</h2>
{f'<p class="sub" style="margin-top:20px">{note}</p>' if note else ''}
<div style="margin-top:46px;margin-bottom:30px">{rws}</div><div style="flex:1"></div>{extra}{'<div style="height:24px"></div>' if extra else ''}"""
    return dict(inner=inner, ghost=f'<div class="ghost" style="font-size:520px;left:-20px;top:30px">{HANDLE[1:3].upper()}</div>' if False else "")


def split(a_lbl, a_svg, b_lbl, b_svg, h=430):
    def c(lbl, svg, hl):
        return f"""<div class="card" style="flex:1;padding:22px 18px 18px;display:flex;flex-direction:column;{'border-color:var(--goldline)' if hl else ''}">
<div class="lbl" style="font-size:28px;color:{'var(--gold)' if hl else 'var(--ink2)'};text-align:center">{lbl}</div>
<div class="illus" style="flex:1;margin-top:10px;min-height:0">{svg}</div></div>"""
    return f'<div style="display:flex;gap:18px;height:{h}px;width:100%">{c(a_lbl, a_svg, False)}{c(b_lbl, b_svg, True)}</div>'


def chips(items):
    """Štítky s hodnotami, napr. [("≈ 35 g", "bielkovín", True), ("3 min", "príprava", False)]."""
    out = ""
    for big, small, hl in items:
        st = "background:var(--gold);color:var(--goldink);border-color:var(--gold)" if hl else ""
        out += f"""<div style="border:2px solid var(--goldline);border-radius:24px;padding:16px 26px 14px;{st}">
<div style="font-stretch:70%;font-weight:850;font-size:54px;line-height:1">{big}</div>
<div style="font-size:24px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;margin-top:6px;opacity:.85">{small}</div></div>"""
    return f'<div style="display:flex;gap:16px;flex-wrap:wrap">{out}</div>'


def recipe_cover(title, chip_items, illus, title_size=150, illus_h=470):
    inner = f"""<h1 class="h" style="font-size:{title_size}px;margin-top:30px">{title}</h1>
<div style="margin-top:30px">{chips(chip_items)}</div>
<div style="flex:1;min-height:10px"></div>
<div class="illus" style="height:{illus_h}px">{illus}</div>
<div style="display:flex;justify-content:flex-end;margin:18px 0 22px">{SWIPE}</div>"""
    return dict(inner=inner, ghost="")


def ingredients(label, title, rows, note="", title_size=118):
    rws = ""
    for q, name in rows:
        rws += f"""<div class="row" style="padding:24px 0;border-top:2px solid var(--line);gap:0">
<div style="width:250px;flex:none;font-stretch:72%;font-weight:850;font-size:46px;color:var(--gold)">{q}</div>
<div style="font-size:40px;font-weight:550;line-height:1.2">{name}</div></div>"""
    inner = f"""<div class="lbl" style="color:var(--gold);margin-top:26px">{label}</div>
<h2 class="h" style="font-size:{title_size}px;margin-top:8px">{title}</h2>
<div style="flex:1"></div><div style="border-bottom:2px solid var(--line)">{rws}</div><div style="flex:1"></div>
{f'<div class="fix" style="margin-bottom:22px">{note}</div>' if note else ''}"""
    return dict(inner=inner, ghost="")


def steps(label, title, rows, note="", title_size=118):
    rws = ""
    for i, t in enumerate(rows, 1):
        rws += f"""<div class="card row" style="padding:28px 32px;gap:30px;align-items:flex-start">
<div style="width:84px;height:84px;flex:none;border-radius:50%;background:var(--gold);color:var(--goldink);display:flex;align-items:center;justify-content:center;
font-stretch:70%;font-weight:900;font-size:50px">{i}</div>
<div style="font-size:39px;line-height:1.3;font-weight:500;padding-top:12px">{t}</div></div>"""
    inner = f"""<div class="lbl" style="color:var(--gold);margin-top:26px">{label}</div>
<h2 class="h" style="font-size:{title_size}px;margin-top:8px">{title}</h2>
<div style="flex:1"></div><div style="display:flex;flex-direction:column;gap:20px">{rws}</div><div style="flex:1"></div>
{f'<div class="fix" style="margin-bottom:22px">{note}</div>' if note else ''}"""
    return dict(inner=inner, ghost="")


def values(label, title, stats, note="", tip="", title_size=118, illus=""):
    st = ""
    for big, small in stats:
        st += f"""<div class="card" style="flex:1;padding:34px 30px;border-color:var(--goldline)">
<div style="font-stretch:66%;font-weight:900;font-size:150px;line-height:.9;color:var(--gold)">{big}</div>
<div style="font-size:30px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;margin-top:14px;color:var(--ink2)">{small}</div></div>"""
    inner = f"""<div class="lbl" style="color:var(--gold);margin-top:26px">{label}</div>
<h2 class="h" style="font-size:{title_size}px;margin-top:8px">{title}</h2>
<div style="display:flex;gap:22px;margin-top:40px">{st}</div>
<p class="sub" style="margin-top:26px;font-size:32px">{note}</p>
<div style="flex:1"></div>{f'<div class="illus" style="height:300px">{illus}</div><div style="flex:1"></div>' if illus else ''}
{f'<div class="fix" style="margin-bottom:22px">{tip}</div>' if tip else ''}"""
    return dict(inner=inner, ghost="")


def versus(label, question, a_txt, a_svg, b_txt, b_svg, title_size=120):
    def card(letter, txt, svg):
        return f"""<div class="card" style="flex:1;padding:30px 26px;display:flex;flex-direction:column;align-items:center;text-align:center">
<div style="width:86px;height:86px;border-radius:50%;background:var(--gold);color:var(--goldink);display:flex;align-items:center;justify-content:center;
font-stretch:70%;font-weight:900;font-size:56px">{letter}</div>
<div class="illus" style="height:300px;width:100%;margin-top:20px">{svg}</div>
<div style="font-size:42px;font-weight:700;line-height:1.2;margin-top:20px">{txt}</div></div>"""
    inner = f"""<div class="lbl" style="color:var(--gold);margin-top:26px">{label}</div>
<h2 class="h" style="font-size:{title_size}px;margin-top:8px">{question}</h2>
<div style="flex:1"></div>
<div style="display:flex;gap:22px;align-items:stretch">{card("A", a_txt, a_svg)}
<div style="align-self:center;font-stretch:70%;font-weight:900;font-size:44px;color:var(--ink3)">ALEBO</div>{card("B", b_txt, b_svg)}</div>
<div style="flex:1"></div><div style="height:30px"></div>"""
    return dict(inner=inner, ghost="")


def tip(num, label, title, text, illus, illus_h=470, title_size=118, extra=""):
    """Jedna rada: veľké obrysové číslo v pozadí, ilustrácia, nadpis a krátky text."""
    inner = f"""<div style="flex:1;min-height:0"></div><div class="illus" style="height:{illus_h}px;margin-top:10px">{illus}</div>
<div class="lbl" style="color:var(--gold);margin-top:22px">{label}</div>
<h2 class="h" style="font-size:{title_size}px;margin-top:8px">{title}</h2>
<p class="sub" style="margin-top:18px;color:var(--ink)">{text}</p>
<div style="flex:1;min-height:16px"></div>{extra}"""
    return dict(inner=inner, ghost="")


def vyhovorka(label, quote, title, text, illus, illus_h=300, title_size=104):
    """Výhovorka (sivá karta s úvodzovkami) → riešenie (zlatý nadpis, text, ilustrácia)."""
    inner = f"""<div class="lbl" style="color:var(--gold);margin-top:26px">{label}</div>
<div class="card" style="margin-top:20px;padding:34px 40px;display:flex;align-items:center;gap:28px">
{K.svg("0 0 80 80", K.badge_x(40, 40, 36), 'width="70" height="70" style="flex:none"')}
<div style="font-size:64px;font-weight:800;font-stretch:80%;color:var(--ink3);line-height:1.1">„{quote}“</div></div>
<div class="illus" style="height:{illus_h}px;margin-top:30px">{illus}</div>
<div class="lbl" style="color:var(--gold);margin-top:26px">Riešenie</div>
<h2 class="h" style="font-size:{title_size}px;margin-top:8px">{title}</h2>
<p class="sub" style="margin-top:18px;color:var(--ink)">{text}</p>
<div style="flex:1;min-height:16px"></div>"""
    return dict(inner=inner, ghost="")


# ------------------------------------------------------------------ príspevky
def _mriezka(h=280):
    k = K.postavy_rad(orez=True)
    cells = "".join(f'<div class="card" style="height:{h}px;padding:18px;display:flex;align-items:center;justify-content:center">{x}</div>' for x in k)
    return f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;width:100%">{cells}</div>'


def _rad(h=250):
    k = K.postavy_rad()
    cells = "".join(f'<div style="flex:1;height:{h}px">{x}</div>' for x in k)
    return f'<div style="display:flex;gap:4px;width:100%;height:{h}px">{cells}</div>'


def P_typy():
    k = K.postavy_rad()
    return dict(tag="Gym humor", slides=[
        cover('<span class="g" style="font-size:1.3em;line-height:.95">4 typy ľudí</span><br>v každom gyme',
              'Ktorý z nich si ty? 👀', _mriezka(272), title_size=132, illus_h=560),
        item("01", "Fotograf", "Viac času strávi pred zrkadlom ako pod činkou.", k[0],
             "blesk v zrkadle a 40 fotiek medzi sériami.", [("Výskyt v gyme", 5), ("Otravnosť", 2)]),
        item("02", "Majiteľ stroja", "Sedí na ňom 45 minút. Cvičí z toho päť.", k[1],
             "mobil v ruke a uterák, ktorý stroj „rezervuje“.", [("Výskyt v gyme", 4), ("Otravnosť", 5)]),
        item("03", "Vynecháva nohy", "Hore Herkules, dole plameniak.", k[2],
             "v pondelok hrudník, v stredu hrudník, v piatok… hádaj.", [("Výskyt v gyme", 5), ("Otravnosť", 1)]),
        item("04", "Rozprávač", "Prišiel na tréning. Odišiel po hodine kecania.", k[3],
             "stojí presne pri stojane, ktorý práve potrebuješ.", [("Výskyt v gyme", 3), ("Otravnosť", 4)]),
        cta('Ktorý<br>si <span class="g">ty?</span>', [
            ("poslat", "Pošli to kamošovi, ktorý je trojka 😅"),
            ("sledovat", "Sleduj ma, nech ti neujde ďalší diel")], extra=_rad(220)),
    ])


def P_brusaky():
    return dict(tag="Mýtus alebo fakt?", slides=[
        cover('Spaľujú brušáky<br><span class="g">tuk na bruchu?</span>',
              'Častý omyl – a čo na ploché brucho naozaj pomáha.', K.brusak2(), title_size=136, illus_h=470),
        statement("Odpoveď", 'Kalórie áno.<br><span class="g">Tuk len z brucha</span> nie.',
                  'Ako každý pohyb, aj brušáky spália nejaké kalórie. Tuk sa však neberie len z miesta, ktoré cvičíš – pri kalorickom deficite ubúda <b>z celého tela</b>. Kde ubudne najskôr, rozhodujú hlavne gény, pohlavie&nbsp;a&nbsp;vek.',
                  K.telo_tuk2(), illus_h=500, title_size=100),
        listok("Čo naozaj funguje", 'Ploché brucho<br>robia <span class="g">tieto 4 veci</span>', [
            ("tanier", "Mierny kalorický deficit", "Zjedz o niečo menej, ako spáliš. Bez hladovky."),
            ("vajce", "Bielkoviny v každom jedle", "Pomáhajú udržať svaly a dlhšie zasýtia."),
            ("cinka", "Silový tréning celého tela", "Pomôže ti udržať svaly, kým chudneš."),
            ("kroky", "Viac krokov počas dňa", "Každá prechádzka sa počíta.")], title_size=108),
        statement("Takže brušáky vyhodiť?", 'Nie, majú<br><span class="g">zmysel</span>',
                  'Posilňujú stred tela, ktorý ti pomáha pri držaní tela aj pri ťažších cvikoch. Len od nich nečakaj ploché brucho. Svaly na bruchu uvidíš, až keď ubudne tuk&nbsp;– a to robí najmä strava a celkový pohyb.',
                  K.plank_bok(), illus_h=280, title_size=134,
                  extra='<div class="fix" style="margin-bottom:22px"><b>Tip:</b> brucho posilňuj 2 – 3× týždenne (napr. plank, brušáky). Tuk znižuj deficitom a pohybom.</div>'),
        cta('Pošli to<br><span class="g">kamošovi,</span> ktorý<br>chce ploché brucho', [
            ("poslat", "Pošli to tomu, kto robí brušáky každý deň"),
            ("ulozit", "Ulož si, čo naozaj funguje"),
            ("sledovat", "Sleduj pre ďalšie mýty z gymu")], title_size=118,
            extra=f'<div class="illus" style="height:300px">{K.brusak2()}</div>'),
    ])


def P_kluky():
    zle_boky = K.kluk2(sag=62, color=K.DIM, guide=True)
    dobre_boky = K.kluk2(sag=0, guide=True)
    zle_rozsah = K.svg("30 78 760 272", K.kluk(down=.3, color=K.DIM) +
                       K.ln(705, 222, 705, 322, K.INK3, 6) + K.tx(738, 286, "?", 60, K.INK2, 900))
    dobre_rozsah = K.svg("30 78 760 272", K.kluk(down=1.0) +
                         K.ln(705, 170, 705, 314, K.GOLD, 7) + K.pl([(691, 186), (705, 170), (719, 186)], K.GOLD, 7) +
                         K.pl([(691, 298), (705, 314), (719, 298)], K.GOLD, 7))
    steny = K.svg("0 60 1200 470",
                  K.kluk(angle=-58, support="wall", floor=False, scale=.55, ox=60, oy=260) +
                  K.kluk(angle=-24, support="bench", floor=False, scale=.55, ox=430, oy=260) +
                  K.kluk(scale=.55, floor=False, ox=800, oy=260) +
                  K.ln(20, 445, 1180, 445, K.INK3, 4) +
                  K.tx(180, 515, "1. STENA", 42, K.INK2, 850) + K.tx(580, 515, "2. LAVIČKA", 42, K.INK2, 850) +
                  K.tx(1000, 515, "3. ZEM", 42, K.GOLD, 850))
    titul = K.svg("30 0 760 350", K.kluk(sag=62, color=K.INK, guide=True) + K.badge_x(700, 60, 48))
    return dict(tag="Technika", slides=[
        cover('Robíš kľuky<br><span class="g">takto?</span>', '3 chyby, ktoré vidím najčastejšie – a ako ich hneď opraviť.',
              titul, title_size=176, illus_h=430),
        compare("Chyba 1", "Padajú boky", zle_boky, dobre_boky,
                '<b>Oprava:</b> spevni brucho aj zadok. Telo drž rovno ako dosku od hlavy po päty.'),
        compare_side("Chyba 2", "Lakte do strán", K.lakte_zhora2(False), K.lakte_zhora2(True),
                     '<b>Oprava:</b> dlane polož o kúsok širšie ako ramená a lakte drž asi 45° od tela. Ramená tak budú v bezpečnejšej polohe.',
                     note="Pohľad zhora", ill_h=500),
        compare("Chyba 3", "Polovičný pohyb", zle_rozsah, dobre_rozsah,
                '<b>Oprava:</b> choď hrudníkom takmer k zemi. Radšej menej opakovaní, ale celých.'),
        statement("Nezvládaš celé kľuky?", 'Začni vyššie<br>a <span class="g">postupne klesaj</span>',
                  'Každý týždeň skús o kúsok nižšie. Postupne sa dostaneš k poriadnym kľukom zo zeme.',
                  steny, illus_h=420, title_size=118),
        cta('Ulož si to<br><span class="g">na tréning</span>', [
            ("ulozit", "Ulož si, nech to máš po ruke"),
            ("poslat", "Pošli kamošovi, s ktorým cvičíš"),
            ("sledovat", "Sleduj pre ďalšie tipy na techniku")],
            extra=f'<div class="illus" style="height:260px">{K.kluk2(guide=True)}</div>'),
    ])


def P_miska():
    return dict(tag="Recept · 3 minúty", slides=[
        recipe_cover('Tvarohová<br><span class="g">miska</span>',
                     [("≈ 30 g", "bielkovín", True), ("≈ 460", "kcal", False), ("3 min", "príprava", False)], K.miska(), title_size=170),
        ingredients("Čo potrebuješ", 'Stačí <span class="g">5 surovín</span>', [
            ("250 g", "polotučný tvaroh"), ("1 ks", "banán"), ("1 hrsť", "lesné ovocie (aj mrazené)"),
            ("15 g", "vlašské orechy"), ("štipka", "škorica")]),
        steps("Postup", 'Hotovo<br><span class="g">za 3 minúty</span>', [
            "Tvaroh v miske rozmiešaj dohladka.",
            "Pridaj nakrájaný banán a lesné ovocie.",
            "Posyp nasekanými orechmi a škoricou. Dobrú chuť!"]),
        values("Výživové hodnoty", 'Celá miska<br><span class="g">približne</span>', [("30 g", "bielkovín"), ("460", "kcal")],
               note="Hodnoty sú orientačné, závisia od konkrétnych surovín.",
               tip="<b>Chceš menej kalórií?</b> Daj nízkotučný tvaroh a polovicu banánu.", illus=K.miska()),
        cta('Ulož si<br><span class="g">recept</span>', [
            ("ulozit", "Ulož si ho na dni, keď nemáš čas"),
            ("poslat", "Pošli kamošovi, ktorý vraví, že nemá čas variť"),
            ("sledovat", "Sleduj pre ďalšie rýchle recepty")],
            extra=f'<div class="illus" style="height:300px">{K.miska()}</div>'),
    ])


def P_pondelok():
    return dict(tag="Gym humor", slides=[
        cover('Gym<br>v pondelok<br><span class="g">vs. v piatok</span>', 'Každý týždeň to isté 😅',
              split("Pondelok", K.gym_pondelok(), "Piatok", K.gym_piatok(), 430), title_size=150, illus_h=430),
        statement("Pondelok", 'Všetci sú<br><span class="g">motivovaní</span>',
                  'Na lavičku sa čaká ako na úrade a o činky sa skoro bojuje.', K.gym_pondelok(), illus_h=470, title_size=140),
        statement("Piatok", 'Celé fitko<br><span class="g">je tvoje</span>',
                  'Ty, upratovačka a jeden chlapík na bicykli. Najlepší tréning týždňa.', K.gym_piatok(), illus_h=420, title_size=140),
        cta('Pošli to<br><span class="g">kamošovi,</span><br>ktorý chodí<br>len v pondelok', [
            ("poslat", "Pošli mu to, nech vie, o čo prichádza"),
            ("sledovat", "Sleduj ma pre ďalší gym humor")], title_size=128),
    ])


def P_anketa():
    I = K.ikona2
    return dict(tag="Anketa", slides=[
        cover('Toto<br><span class="g">alebo</span> toto?', 'Gym edícia. Na každej snímke si vyber A alebo B.',
              K.svg("0 0 900 360", f'<g transform="translate(60 40) scale(1.4)">{I("slnko").replace("<svg", "<svg width=200 height=200")}</g>'
                    f'<g transform="translate(560 40) scale(1.4)">{I("mesiac").replace("<svg", "<svg width=200 height=200")}</g>'
                    + K.tx(450, 210, "VS.", 90, K.INK3, 900)), title_size=170, illus_h=380),
        versus("Otázka 1", "Kedy trénuješ?", "Ráno pred prácou", I("slnko"), "Večer po práci", I("mesiac")),
        versus("Otázka 2", "Čo uprednostníš?", "Voľné váhy", I("cinka"), "Stroje", I("stroj")),
        versus("Otázka 3", "Čo máš v slúchadlách?", "Hudbu", I("nota"), "Podcast", I("mikrofon"), title_size=110),
        versus("Otázka 4", "Čo je horšie?", "Deň nôh", I("drep"), "Hodina kardia", I("beh")),
        cta('Aká je<br><span class="g">tvoja kombinácia?</span>', [
            ("poslat", "Pošli to kamošovi a porovnajte sa 😄"),
            ("sledovat", "Sleduj ma pre ďalšie ankety")], title_size=140),
    ])


def P_vecera():
    I = K.ikona2
    return dict(tag="Mýtus alebo fakt?", slides=[
        cover('Jedlo po 18:00<br><span class="g">sa mení na tuk?</span>', 'Mýtus, kvôli ktorému veľa ľudí večer zbytočne hladuje.',
              K.hodiny18(), title_size=132, illus_h=470),
        statement("Odpoveď", 'Telo nepozerá<br><span class="g">na hodinky</span>',
                  'O chudnutí rozhoduje hlavne to, koľko za celý deň zješ a koľko vydáš. Hodina, kedy si dáš večeru, je až druhoradá.',
                  K.vahy(), illus_h=430, title_size=130),
        listok("Kde je skutočný problém", 'Večer ťa<br><span class="g">zradí skôr toto</span>', [
            (I("tv"), "Ujedanie pri telke", "Jedlo z nudy, nie z hladu."),
            (I("cips"), "Sladkosti a chipsy", "Pár hrstí a máš kalórie ako za celú večeru."),
            (I("hodiny"), "Hladovka cez deň", "Večer ťa potom hlad ľahko prevalcuje.")], title_size=112),
        statement("Čo s tým", 'Večer pokojne<br><span class="g">jedz</span>',
                  'Daj si normálnu porciu s bielkovinami a zeleninou. Ak ti neskoré jedlo zhoršuje spánok, posuň večeru&nbsp;skôr.',
                  "", title_size=150,
                  extra=f'<div class="illus" style="height:250px">{K.ikony_rad(["tanier", "spanok", "hodiny"], 90)}</div><div style="height:60px"></div>'),
        cta('Pošli to<br><span class="g">tomu, kto</span><br>večer hladuje', [
            ("poslat", "Pošli mu to, nech sa nemusí trápiť"),
            ("ulozit", "Ulož si to na neskôr"),
            ("sledovat", "Sleduj pre ďalšie mýty o jedle")], title_size=140),
    ])


def P_palacinky():
    return dict(tag="Recept · 15 minút", slides=[
        recipe_cover('Ovsené<br><span class="g">palacinky</span>',
                     [("≈ 45 g", "bielkovín", True), ("≈ 540", "kcal", False), ("15 min", "príprava", False)], K.palacinky(), title_size=170),
        ingredients("Čo potrebuješ", 'Na jednu <span class="g">porciu</span>', [
            ("50 g", "ovsené vločky"), ("1 ks", "vajce"), ("150 g", "vaječné bielky"),
            ("1 ks", "zrelý banán"), ("150 g", "skyr na plnku"), ("štipka", "škorica")]),
        steps("Postup", 'Hotovo<br><span class="g">za 15 minút</span>', [
            "Vločky, vajce, bielky a banán rozmixuj na cesto.",
            "Peč na nepriľnavej panvici bez oleja z oboch strán do zlatista.",
            "Naplň skyrom a posyp škoricou."],
            note="<b>Tip:</b> cesto nechaj 5 minút postáť – zhustne a palacinky sa ti budú ľahšie obracať."),
        values("Výživové hodnoty", 'Celá porcia<br><span class="g">približne</span>', [("45 g", "bielkovín"), ("540", "kcal")],
               note="Hodnoty sú orientačné, závisia od konkrétnych surovín.",
               tip="<b>Na raňajky aj po tréningu.</b> Plnku môžeš vymeniť za tvaroh alebo grécky jogurt.", illus=K.palacinky()),
        cta('Ulož si<br><span class="g">recept</span>', [
            ("ulozit", "Ulož si ho na víkendové raňajky"),
            ("poslat", "Pošli kamošovi, ktorý má rád palacinky"),
            ("sledovat", "Sleduj pre ďalšie recepty")],
            extra=f'<div class="illus" style="height:300px">{K.palacinky()}</div>'),
    ])


def P_vianoce():
    I = K.ikona2
    return dict(tag="Sviatky", slides=[
        cover('Vianoce:<br><span class="g">plán</span> vs. realita', 'Každý rok ten istý scenár 🎄',
              split("Plán", K.kalendar(), "Realita", K.realita(), 430), title_size=150, illus_h=430),
        statement("Plán", 'Tréning<br><span class="g">každý deň</span>',
                  'Žiadne sladkosti, šalát na Štedrý večer a nový osobný rekord do Silvestra.', K.kalendar(), illus_h=470, title_size=150),
        statement("Realita", 'Koláče<br><span class="g">na raňajky</span>',
                  'A jediné kardio je cesta ku chladničke. Opakovane.', K.realita(), illus_h=430, title_size=150),
        listok("Bez výčitiek", 'Ako prežiť sviatky<br><span class="g">v pohode</span>', [
            (I("tanier"), "Nehladuj pred večerou", "Keď prídeš hladný, ľahšie sa prejedáš."),
            (I("prechadzka"), "Choď na prechádzku", "Aj krátka vianočná prechádzka sa počíta."),
            (I("darcek"), "Užívaj si", "Pár dní sviatkov ti výsledky nezničí. Rozhoduje celý&nbsp;rok.")], title_size=104),
        cta('Pošli to<br><span class="g">kamošovi,</span> ktorý<br>už plánuje tréning<br>na Vianoce', [
            ("poslat", "Pošli mu to, nech vie, čo ho čaká 😅"),
            ("ulozit", "Ulož si tipy na sviatky"),
            ("sledovat", "Sleduj pre ďalšie tipy, ako to zvládnuť")], title_size=118),
    ])


def P_drep():
    zle1 = K.drep_predu(kolena_dnu=True, color=K.DIM, tricko=K.DIM, mood="flat")
    dobre1 = K.drep_predu()
    return dict(tag="Technika", slides=[
        cover('Robíš drep<br><span class="g">takto?</span>', '3 chyby, ktoré vidím najčastejšie – a ako ich hneď opraviť.',
              K.drep_titul(), title_size=176, illus_h=480),
        compare_side("Chyba 1", "Kolená padajú dnu", zle1, dobre1,
                     '<b>Oprava:</b> kolená drž v smere špičiek. Nenechaj ich padať dovnútra, hlavne pri vstávaní.',
                     note="Pohľad spredu", ill_h=470),
        compare_side("Chyba 2", "Dvíhajú sa päty", K.drep_bok(chyba="pety", color=K.DIM), K.drep_bok(),
                     '<b>Oprava:</b> celé chodidlo drž na zemi, váhu na strede chodidla. Ak to nejde, choď zatiaľ menej hlboko.',
                     note="Pohľad zboku", ill_h=470),
        compare_side("Chyba 3", "Guľatý chrbát", K.drep_bok(chyba="chrbat", color=K.DIM), K.drep_bok(),
                     '<b>Oprava:</b> pred drepom sa nadýchni a spevni brucho. Choď len tak hlboko, kým udržíš chrbát rovný.',
                     note="Pohľad zboku", ill_h=470),
        steps("Zhrnutie", 'Správny drep<br><span class="g">v 3 bodoch</span>', [
            "Chodidlá približne na šírku ramien, špičky mierne von.",
            "Zadok dozadu a dole, kolená v smere špičiek.",
            "Hrudník hore, chrbát rovný, celé chodidlo na zemi."]),
        cta('Ulož si to<br><span class="g">na tréning</span>', [
            ("ulozit", "Ulož si, nech to máš po ruke"),
            ("poslat", "Pošli kamošovi, s ktorým cvičíš"),
            ("sledovat", "Sleduj pre ďalšie tipy na techniku")],
            extra=f'<div class="illus" style="height:300px">{K.drep_bok()}</div>'),
    ])


def P_bielkoviny():
    I = K.ikona2
    return dict(tag="Strava", slides=[
        cover('Koľko bielkovín<br><span class="g">potrebuješ?</span>', 'Jednoduchý výpočet pre každého, kto cvičí.',
              K.tanier_bielkoviny(), title_size=140, illus_h=500),
        statement("Ak cvičíš a chceš svaly", 'Približne<br><span class="g">1,6 – 2,2 g na kg</span>',
                  'telesnej hmotnosti denne – pri naberaní svalov aj pri chudnutí. Platí pre mužov aj ženy. Bežné odporúčanie pre dospelých je 0,8 g na kg – toľko stačí, aby telu bielkoviny nechýbali.',
                  "", title_size=150,
                  extra=f'<div class="illus" style="height:280px;margin-bottom:26px">{K.skala_bielkoviny()}</div>'
                        '<div class="fix" style="margin-bottom:22px"><b>Pozor:</b> ak máš ochorenie obličiek alebo iný zdravotný problém, '
                        'poraď sa s&nbsp;lekárom, koľko bielkovín jesť.</div>'),
        values("Príklad", 'Vážiš <span class="g">70 kg?</span>', [("112 g", "pri 1,6 g na kg"), ("154 g", "pri 2,2 g na kg")],
               note="70 kg × 1,6 až 2,2 g = približne 112 až 154 g bielkovín denne.",
               tip="<b>Tip:</b> ak máš výraznú nadváhu, rátaj radšej so svojou cieľovou váhou.",
               illus=K.ikony_rad(["maso", "vajcia", "tvaroh", "fazula"], 60)),
        statement("Ako na to", 'Rozdeľ ich<br><span class="g">do 3 – 5 jedál</span>',
                  'Rovnomerne počas dňa. Napríklad pri 70&nbsp;kg a&nbsp;4&nbsp;jedlách je to približne 30&nbsp;–&nbsp;40&nbsp;g v&nbsp;každom jedle.',
                  K.ikony_rad(["slnko", "tanier", "mesiac"], 70), illus_h=300, title_size=134),
        listok("Kde ich nájdeš", 'Bielkoviny<br><span class="g">v bežnom jedle</span>', [
            (I("maso"), "Kuracie prsia, 100 g", "približne 23 g (surové mäso)"),
            (I("tvaroh"), "Polotučný tvaroh, 250 g", "približne 25 g"),
            (I("vajcia"), "Vajcia, 2 kusy", "približne 13 g"),
            (I("fazula"), "Šošovica, 200 g uvarená", "približne 18 g")], title_size=104,
            outro='<div class="lbl" style="color:var(--ink3);font-size:24px;margin:8px 0 22px">Hodnoty sú orientačné, líšia sa podľa výrobku.</div>'),
        cta('Ulož si to<br><span class="g">na neskôr</span>', [
            ("ulozit", "Ulož si výpočet aj zoznam jedál"),
            ("poslat", "Pošli kamošovi, ktorý začína cvičiť"),
            ("sledovat", "Sleduj pre ďalšie tipy o strave")],
            extra=f'<div class="illus" style="height:300px">{K.tanier_bielkoviny()}</div>'),
    ])


def P_zaciatok():
    return dict(tag="Pre začiatočníkov", slides=[
        cover('Začínaš<br><span class="g">v gyme?</span>', '5 rád, ktoré by som dal každému začiatočníkovi.',
              K.zaciatocnik(), title_size=176, illus_h=540),
        tip("1", "Rada 1", 'Stačia 2 – 3<br><span class="g">tréningy týždenne</span>',
            'Precvič vždy celé telo. Medzi tréningami si nechaj aspoň deň voľna, nech sa svaly zregenerujú.', K.tyzden(),
            illus_h=420, title_size=104),
        tip("2", "Rada 2", 'Najprv technika,<br><span class="g">potom váha</span>',
            'Začni s ľahkou váhou a nauč sa pohyb. Pomôže zrkadlo alebo video z mobilu.', K.drep_bok(), illus_h=520),
        tip("3", "Rada 3", 'Pridávaj<br><span class="g">postupne</span>',
            'Keď zvládneš všetky série s dobrou technikou, pridaj trochu váhy alebo opakovanie. Tak budeš robiť pokroky.',
            K.graf_progres(), illus_h=500),
        tip("4", "Rada 4", 'Spánok a strava<br><span class="g">sú súčasť tréningu</span>',
            'Spi aspoň 7 hodín a v každom jedle si daj bielkoviny.', K.ikony_rad(["spanok", "tanier"], 120),
            illus_h=440, title_size=104),
        tip("5", "Rada 5", 'Buď<br><span class="g">trpezlivý</span>',
            'Viditeľné zmeny chcú čas – týždne až mesiace. Rozhoduje pravidelnosť, nie dokonalý plán.', K.rastlinky(),
            illus_h=520),
        cta('Ulož si to<br><span class="g">na začiatok</span>', [
            ("ulozit", "Ulož si to, nech na nič nezabudneš"),
            ("poslat", "Pošli kamošovi, ktorý chce začať cvičiť"),
            ("sledovat", "Sleduj pre ďalšie tipy pre začiatočníkov")],
            extra=f'<div class="illus" style="height:300px">{K.zaciatocnik()}</div>'),
    ])


def tabulka(label, title, head, rows, unit="", note="", foot="", title_size=118, extra=""):
    """Tabuľka hodnôt: head = (prázdne, stĺpec1, stĺpec2), rows = [(názov, hodnota1, hodnota2, zvýrazniť)]."""
    th = "".join(f'<div style="flex:1;text-align:center" class="lbl">{h}</div>' for h in head[1:])
    rws = ""
    for name, a, b, hl in rows:
        col = "var(--gold)" if hl else "var(--ink)"
        rws += f"""<div class="row" style="padding:26px 30px;border-top:2px solid var(--line);gap:0">
<div style="width:330px;flex:none;font-size:38px;font-weight:750;line-height:1.15">{name}</div>
<div style="flex:1;text-align:center;font-stretch:66%;font-weight:900;font-size:120px;line-height:.9;color:{col}">{a}</div>
<div style="flex:1;text-align:center;font-stretch:66%;font-weight:900;font-size:120px;line-height:.9;color:{col}">{b}</div></div>"""
    inner = f"""<div class="lbl" style="color:var(--gold);margin-top:26px">{label}</div>
<h2 class="h" style="font-size:{title_size}px;margin-top:8px">{title}</h2>
<div class="card" style="margin-top:34px;padding:10px 0 4px">
<div class="row" style="padding:16px 30px;gap:0;color:var(--ink2)"><div style="width:330px;flex:none" class="lbl">{unit}</div>{th}</div>{rws}</div>
<p class="sub" style="margin-top:26px;font-size:33px">{note}</p>
<div style="flex:1"></div>{extra}
{f'<div class="lbl" style="color:var(--ink3);font-size:22px;margin:6px 0 20px;letter-spacing:.06em">{foot}</div>' if foot else ''}"""
    return dict(inner=inner, ghost="")


def P_vypady():
    zle1 = K.vypad_predu(koleno_dnu=True, color=K.DIM, tricko=K.DIM, mood="flat")
    return dict(tag="Technika", slides=[
        cover('Robíš výpady<br><span class="g">takto?</span>', '3 časté chyby – a ako ich hneď&nbsp;opraviť.',
              K.vypad_titul(), title_size=164, illus_h=560),
        compare_side("Chyba 1", "Koleno padá dnu", zle1, K.vypad_predu(),
                     '<b>Oprava:</b> koleno prednej nohy drž v smere špičky. Nenechaj ho padať dovnútra, ani keď sa odrážaš&nbsp;hore.',
                     note="Pohľad spredu", ill_h=470),
        compare_side("Chyba 2", "Príliš krátky krok", K.vypad_bok("kratky", K.DIM), K.vypad_bok(),
                     '<b>Oprava:</b> urob väčší krok a celé chodidlo prednej nohy nechaj na zemi. Dole by malo byť predné stehno približne rovnobežné so&nbsp;zemou.',
                     note="Pohľad zboku", ill_h=440),
        compare_side("Chyba 3", "Nohy na jednej čiare", K.stopy(False), K.stopy(True),
                     '<b>Oprava:</b> chodidlá drž na šírku bokov, akoby si stál na dvoch koľajniciach. Budeš&nbsp;stabilnejší.',
                     note="Pohľad zhora na chodidlá", ill_h=450),
        steps("Zhrnutie", 'Správny výpad<br><span class="g">v 3 bodoch</span>', [
            "Chodidlá na šírku bokov, krok dostatočne&nbsp;dlhý.",
            "Klesni rovno dole, zadné koleno smeruje k&nbsp;zemi.",
            "Chrbát rovno, brucho spevnené, koleno v&nbsp;smere špičky."],
            note="<b>Tip:</b> ak ťa to hádže do strán, začni výpadom na mieste a pridrž sa steny alebo stoličky."),
        cta('Ulož si to<br><span class="g">na tréning</span>', [
            ("ulozit", "Ulož si, nech to máš po ruke"),
            ("poslat", "Pošli kamošovi, s ktorým cvičíš nohy"),
            ("sledovat", "Sleduj pre ďalšie tipy na techniku")],
            extra=f'<div class="illus" style="height:300px">{K.vypad_bok(guide=False)}</div>'),
    ])


def P_rysovanie():
    return dict(tag="Mýtus alebo fakt?", slides=[
        cover('Ľahké váhy<br><span class="g">na rysovanie?</span>', '„Ťažké váhy na objem, ľahké s veľa opakovaniami na rysovanie.“ Platí to?',
              K.vahy_opakovania(), title_size=150, illus_h=400),
        statement("Odpoveď", 'Svaly rastú<br><span class="g">pri oboch</span>',
                  'Štúdie ukazujú, že svaly rastú podobne s ťažšou váhou aj s ľahšou váhou a viac opakovaniami (zhruba do 30). Podmienka: séria musí byť veľmi náročná – pri ľahšej váhe až do&nbsp;vyčerpania.',
                  K.svaly_graf(), illus_h=380, title_size=140),
        statement("A čo je teda rysovanie?", 'Svaly<br><span class="g">a menej tuku</span>',
                  'Aby boli svaly viditeľné, potrebuješ dve veci: dosť svalov a málo tuku nad nimi. Tuk ubúda vďaka kalorickému deficitu – keď z jedla a nápojov prijmeš menej energie, ako&nbsp;vydáš.',
                  K.telo_tuk2(), illus_h=420, title_size=134),
        statement("Kde je rozdiel", 'Na silu<br><span class="g">ťažšie váhy</span>',
                  'Silu zvyšujú aj ľahšie váhy. Ak však chceš zdvihnúť čo najviac, podľa väčšiny štúdií pomôžu viac ťažšie&nbsp;váhy.',
                  K.sila_graf(), illus_h=270, title_size=150,
                  extra='<div class="fix" style="margin-bottom:22px"><b>Tip na začiatok:</b> vyber váhu, s ktorou zvládneš približne 8&nbsp;–&nbsp;12 opakovaní s&nbsp;dobrou technikou. Posledné opakovania nech sú naozaj ťažké.</div>'),
        cta('Pošli to<br><span class="g">kamošovi,</span> ktorý<br>cvičí „na&nbsp;rysovanie“', [
            ("poslat", "Pošli mu to, nech vie, čo naozaj funguje"),
            ("ulozit", "Ulož si tip na výber váhy"),
            ("sledovat", "Sleduj pre ďalšie mýty z gymu")], title_size=112),
    ])


def P_voda():
    I = K.ikona2
    return dict(tag="Strava", slides=[
        cover('Koľko vody<br><span class="g">denne?</span>', 'Stačia 2 litre? Čo hovoria odporúčania a kedy treba&nbsp;viac.',
              K.voda_titul(), title_size=170, illus_h=520),
        tabulka("Celková voda za deň · dospelí", 'Odporúčania<br><span class="g">sa líšia</span>',
                ("", "Ženy", "Muži"),
                [("EFSA<br><span style='font-size:28px;color:var(--ink2);font-weight:500'>Európa</span>", "2,0", "2,5", True),
                 ("USA<br><span style='font-size:28px;color:var(--ink2);font-weight:500'>Národné akadémie</span>", "2,7", "3,7", False)],
                unit="litre za deň",
                note="Počíta sa voda z nápojov aj z jedla – zhruba pätinu prijmeš z&nbsp;jedla (ovocie, zelenina, polievky). Platí pre bežný deň bez veľkej námahy a&nbsp;horúčav.",
                foot="Zdroje: EFSA 2010 · Národné akadémie USA 2004", title_size=134),
        listok("Jedno číslo pre všetkých neexistuje", 'Viac potrebuješ,<br><span class="g">keď</span>', [
            (I("beh"), "Cvičíš a potíš sa", "Pi pred tréningom, počas neho aj po ňom."),
            (I("slnko"), "Je teplo", "V teple sa potíš viac, aj keď necvičíš."),
            (K.svg("0 0 200 200", K.kvapka(100, 100, 1.1)), "Si chorý", "Pri horúčke, hnačke či vracaní telo stráca viac vody.")], title_size=112,
            outro='<div class="fix" style="margin-bottom:22px;font-size:32px;padding:24px 32px"><b>Pozor:</b> ak máš ochorenie srdca, obličiek alebo pečene, poraď sa s&nbsp;lekárom, koľko tekutín piť.</div>'),
        statement("Ako to spoznáš", 'Pozri sa<br><span class="g">na farbu moču</span>',
                  'Svetložltý moč je dobrý znak. Tmavý moč často znamená, že piješ málo. Farbu môžu zmeniť aj niektoré vitamíny alebo&nbsp;lieky.',
                  K.moc_skala(), illus_h=300, title_size=134),
        listok("Ako piť viac bez námahy", '3 jednoduché<br><span class="g">triky</span>', [
            (K.svg("0 0 200 200", K.flasa(100, 190, .5, K.GOLD, .7)), "Fľaša na očiach", "Na stole, v taške aj v aute."),
            (I("tanier"), "Pohár vody ku každému jedlu", "Pri 3 jedlách sú to 3 poháre bez rozmýšľania."),
            (K.svg("0 0 200 200", K.kvapka(100, 100, 1.1, fill=False)), "Nemusí to byť len voda", "Rátajú sa aj iné nápoje, napríklad mlieko alebo bylinkový čaj.")], title_size=112),
        cta('Ulož si to<br><span class="g">na neskôr</span>', [
            ("ulozit", "Ulož si odporúčania aj triky"),
            ("poslat", "Pošli kamošovi, ktorý celý deň nepije"),
            ("sledovat", "Sleduj pre ďalšie tipy o strave")],
            extra=f'<div class="illus" style="height:300px">{K.voda_titul()}</div>'),
    ])


def P_rozcvicka():
    I3 = K.ikona3
    return dict(tag="Tréning", slides=[
        cover('Ako sa<br><span class="g">rozcvičiť?</span>', 'Jednoduchý postup pred tréningom v posilňovni.',
              K.rozcvicka_titul(), title_size=176, illus_h=520),
        tip("1", "Krok 1", 'Ľahký pohyb<br><span class="g">5 – 10 minút</span>',
            'Bicykel, rýchla chôdza alebo eliptický trenažér. Len do zahriatia, nie do únavy.',
            K.svg("0 0 200 200", I3("bicykel")[I3("bicykel").index(">") + 1:-6]), illus_h=420),
        tip("2", "Krok 2", 'Pár dynamických<br><span class="g">cvikov</span>',
            'Krúženie ramenami, drepy a výpady bez záťaže. Z&nbsp;každého urob pár opakovaní.',
            K.svg("0 0 200 200", I3("kruzenie")[I3("kruzenie").index(">") + 1:-6]), illus_h=420),
        tip("3", "Krok 3", 'Rozcvičovacie série<br><span class="g">s ľahšou váhou</span>',
            'Prvý cvik začni 1 – 2 sériami po pár opakovaní s&nbsp;ľahšou váhou, napríklad s&nbsp;polovicou tej, s ktorou budeš cvičiť. Potom prejdi na svoju tréningovú&nbsp;váhu.',
            K.sery_rozcvicka(), illus_h=300, title_size=104,
            extra='<div class="fix" style="margin-bottom:22px"><b>Málo času?</b> Aspoň tento krok nevynechaj.</div>'),
        statement("A čo strečing?", 'Dlhé naťahovanie<br><span class="g">nechaj na koniec</span>',
                  'Statické naťahovanie dlhšie ako asi 60 sekúnd na jeden sval môže krátko po ňom znížiť silu o pár percent. Kratšie naťahovanie výkon takmer&nbsp;neovplyvní.',
                  K.svg("0 0 440 200", I3("stopky")[I3("stopky").index(">") + 1:-6] +
                        f'<g transform="translate(240 0)">{I3("natahovanie")[I3("natahovanie").index(">") + 1:-6]}</g>'),
                  illus_h=300, title_size=118),
        cta('Ulož si to<br><span class="g">pred tréning</span>', [
            ("ulozit", "Ulož si postup, nech ho máš po ruke"),
            ("poslat", "Pošli kamošovi, ktorý sa nerozcvičuje"),
            ("sledovat", "Sleduj pre ďalšie tipy na tréning")],
            extra=f'<div class="illus" style="height:280px">{K.sery_rozcvicka()}</div>'),
    ])


def P_vyhovorky():
    return dict(tag="S humorom", slides=[
        cover('Výhovorky,<br><span class="g">ktoré poznáme</span>', 'Všetci sme ich už použili 😅 A čo s nimi spraviť.',
              K.vyhovorky_titul(), title_size=140, illus_h=580),
        vyhovorka("Výhovorka 1", "Nemám čas.", 'Stačí aj<br><span class="g">kratší tréning</span>',
                  'Aj 30 minút 2&nbsp;–&nbsp;3× týždenne je dobrý začiatok. Precvič celé telo základnými cvikmi.',
                  K.tyzden(), illus_h=280),
        vyhovorka("Výhovorka 2", "Je zima a tma.", 'Cvič<br><span class="g">doma</span>',
                  'Drepy, kľuky (aj o stenu), výpady a plank. Netreba žiadne náradie, len kúsok miesta.',
                  K.domov(), illus_h=320),
        vyhovorka("Výhovorka 3", "Začnem od pondelka.", 'Začni<br><span class="g">dnes</span>',
                  'Stačí krátka prechádzka alebo pár drepov. Aj trochu pohybu je lepšie ako&nbsp;nič.',
                  K.kalendar(False), illus_h=320),
        vyhovorka("Výhovorka 4", "Nevidím výsledky.", 'Daj tomu<br><span class="g">čas</span>',
                  'Sila rastie skôr, na viditeľné zmeny treba zvyčajne týždne až mesiace. Sleduj, či pridávaš váhu alebo opakovania&nbsp;– to je tvoj pokrok.',
                  K.graf_progres(), illus_h=320),
        cta('Pošli to<br><span class="g">kamošovi,</span> ktorý<br>začína od pondelka', [
            ("poslat", "Pošli mu to, nech nečaká na pondelok 😄"),
            ("ulozit", "Ulož si to na dni, keď sa ti nechce"),
            ("sledovat", "Sleduj pre ďalšie tipy, ako začať")], title_size=118),
    ])

POSTS = {
    "01-typy-ludi": P_typy,
    "02-mytus-brusaky": P_brusaky,
    "03-tvarohova-miska": P_miska,
    "04-pondelok-piatok": P_pondelok,
    "05-kluky": P_kluky,
    "06-toto-alebo-toto": P_anketa,
    "07-mytus-vecera": P_vecera,
    "08-ovsene-palacinky": P_palacinky,
    "09-vianoce-plan-realita": P_vianoce,
    "10-drep": P_drep,
    "11-bielkoviny": P_bielkoviny,
    "12-ako-zacat": P_zaciatok,
    "13-vypady": P_vypady,
    "14-mytus-rysovanie": P_rysovanie,
    "15-voda": P_voda,
    "16-rozcvicka": P_rozcvicka,
    "17-vyhovorky": P_vyhovorky,
}


def render(out, names=None, theme="zlata", only_first=False, suffix="", swipe=True):
    """swipe=False – obálka bez „Potiahni →“ (pre TikTok video, kde sa snímky posúvajú samy)."""
    global SWIPE
    _sw = SWIPE
    if not swipe:
        SWIPE = '<span style="height:76px;display:inline-block"></span>'
    try:
        _render(out, names, theme, only_first, suffix)
    finally:
        SWIPE = _sw


def _render(out, names=None, theme="zlata", only_first=False, suffix=""):
    os.makedirs(out, exist_ok=True)
    t = THEMES[theme]
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for name, fn in POSTS.items():
            if names and name not in names:
                continue
            post = fn()
            slides = post["slides"][:1] if only_first else post["slides"]
            n = len(post["slides"])
            for i, s in enumerate(slides, 1):
                doc = page(t, s["inner"], count=f"{i:02d} / {n:02d}", tag=post["tag"] if i == 1 else "",
                           ghost=s.get("ghost", ""))
                if theme == "limetka":   # ilustrácie majú zlatú natvrdo – prefarbiť
                    doc = doc.replace("#f2c14e", "#b8f34a").replace("#ffd36e", "#d4ff7a").replace("#17130a", "#0f1115")
                f = os.path.join(out, f"{name}-{i}{suffix}.html")
                open(f, "w", encoding="utf-8").write(doc)
                pg.goto("file://" + f)
                pg.evaluate("document.fonts.ready")
                pg.wait_for_timeout(150)
                over = pg.evaluate("""() => { const m=document.querySelector('.main'); const w=document.querySelector('.wrap');
                    return [m.scrollHeight - m.clientHeight, w.scrollHeight - w.clientHeight]; }""")
                if max(over) > 1:
                    print(f"!! PRETEKÁ {name}-{i}: {over}")
                pg.screenshot(path=os.path.join(out, f"{name}-{i}{suffix}.png"))
                os.remove(f)
        b.close()


if __name__ == "__main__":
    out = sys.argv[1]
    names = sys.argv[2:] or None
    render(out, names)
