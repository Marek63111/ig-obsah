"""Vlastné ilustrácie (SVG) pre príspevky – postavičky, cviky, ikony.

Všetko je nakreslené tu v kóde, takže nie sú potrebné žiadne cudzie obrázky ani licencie.
Farby sú rovnaké ako na Marekovom webe (tmavé pozadie, krémová, zlatá).
"""
import math

INK = "#f3efe4"
INK2 = "#b1aea6"         # nepriehľadné odtiene: pri priesvitných presvitali prekryté tvary a hroty šípok
INK3 = "#65635d"
DIM = "#6b675d"          # postava „zle“
GOLD = "#f2c14e"
GOLD2 = "#ffd36e"
GOLDINK = "#17130a"
BG = "#080807"
CARD = "#121210"
CARD2 = "#1f1e1a"
SIVA = INK2
VODA = "#9cc7d8"         # voda – tlmená svetlomodrá (jediná výnimka z palety, aby voda nevyzerala ako moč)


def svg(vb, inner, extra=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" {extra}>{inner}</svg>'


def ln(x1, y1, x2, y2, c=INK, w=20, dash=None, op=1):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" '
            f'stroke-width="{w}" stroke-linecap="round" opacity="{op}"{d}/>')


def pl(pts, c=INK, w=20, fill="none", close=False):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    tag = "polygon" if close else "polyline"
    return (f'<{tag} points="{p}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" '
            f'stroke-linejoin="round" fill="{fill}"/>')


def kruh_sipka(cx, cy, r, a0, a1, c=GOLD, w=8, dash=None, hrot=3.2):
    """Oblúk od uhla a0 do a1 (v stupňoch, 0 = vpravo, kladný smer = po hodinách) so šípkou na konci."""
    p = lambda a: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    sm = 1 if a1 > a0 else -1
    big = 1 if abs(a1 - a0) > 180 else 0
    da = f' stroke-dasharray="{dash}"' if dash else ""
    o = (f'<path d="M{x0:.1f},{y0:.1f} A{r},{r} 0 {big},{1 if sm > 0 else 0} {x1:.1f},{y1:.1f}" fill="none" stroke="{c}" '
         f'stroke-width="{w}" stroke-linecap="round"{da}/>')
    t = math.radians(a1 + sm * 90)                # smer pohybu na konci oblúka
    L = w * hrot
    for k in (-1, 1):
        b = t + math.pi + k * math.radians(38)
        o += ln(x1, y1, x1 + L * math.cos(b), y1 + L * math.sin(b), c, w)
    return o


def ci(cx, cy, r, fill=INK, stroke="none", w=0, op=1):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" opacity="{op}"/>'


def rr(x, y, w, h, r, fill=INK, stroke="none", sw=0, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def tx(x, y, s, size=40, c=INK, weight=800, anchor="middle", stretch=75, ls=0):
    return (f'<text x="{x}" y="{y}" font-family="Archivo" font-size="{size}" font-weight="{weight}" '
            f'fill="{c}" text-anchor="{anchor}" style="font-stretch:{stretch}%;letter-spacing:{ls}em">{s}</text>')


# ---------------------------------------------------------------- odznaky
def badge_ok(cx, cy, r=38):
    return (ci(cx, cy, r, GOLD) +
            pl([(cx - r * .42, cy + r * .02), (cx - r * .1, cy + r * .34), (cx + r * .45, cy - r * .3)], GOLDINK, r * .2))


def badge_x(cx, cy, r=38):
    k = r * .32
    return (ci(cx, cy, r, CARD2, INK3, 4) + ln(cx - k, cy - k, cx + k, cy + k, INK, r * .17) +
            ln(cx + k, cy - k, cx - k, cy + k, INK, r * .17))


# ---------------------------------------------------------------- tvár
def face(cx, cy, r, mood="smile", look=0):
    e = r * .3
    ex = cx + look * r * .25
    out = ""
    if mood == "down":       # pozerá do mobilu
        out += ln(ex - e, cy + r * .12, ex - e * .45, cy + r * .12, BG, r * .1)
        out += ln(ex + e * .45, cy + r * .12, ex + e, cy + r * .12, BG, r * .1)
        return out
    out += ci(ex - e, cy - r * .08, r * .1, BG) + ci(ex + e, cy - r * .08, r * .1, BG)
    if mood == "smile":
        out += f'<path d="M{ex - e*.8:.1f},{cy + r*.28:.1f} Q{ex:.1f},{cy + r*.58:.1f} {ex + e*.8:.1f},{cy + r*.28:.1f}" stroke="{BG}" stroke-width="{r*.1:.1f}" fill="none" stroke-linecap="round"/>'
    elif mood == "flat":
        out += ln(ex - e * .7, cy + r * .38, ex + e * .7, cy + r * .38, BG, r * .1)
    elif mood == "talk":
        out += f'<ellipse cx="{ex:.1f}" cy="{cy + r*.4:.1f}" rx="{r*.2:.1f}" ry="{r*.15:.1f}" fill="{BG}"/>'
    elif mood == "proud":
        out += f'<path d="M{ex - e*.9:.1f},{cy + r*.25:.1f} Q{ex:.1f},{cy + r*.7:.1f} {ex + e*.9:.1f},{cy + r*.25:.1f} Z" fill="{BG}"/>'
    return out


# ---------------------------------------------------------------- postavičky (spredu)
def _legs(hx, hy, spread, length, w=30, shoe=GOLD):
    out = ""
    for s in (-1, 1):
        x0 = hx + s * spread * .45
        x1 = hx + s * spread
        out += ln(x0, hy, x1, hy + length, INK, w)
        out += rr(x1 - 30 + s * 8, hy + length - 6, 60, 26, 13, shoe)
    return out


def postava_fotograf():
    """Fotí sa v zrkadle, blesk z mobilu."""
    o = rr(120, 40, 360, 520, 36, "none", INK3, 4, 'stroke-dasharray="14 12"')          # zrkadlo
    o += _legs(300, 380, 70, 140)
    o += rr(232, 222, 136, 175, 44, GOLD)                                                # tričko
    o += pl([(244, 246), (212, 318), (226, 384)], INK, 24)                              # ľavá ruka dole
    o += ci(226, 390, 15, INK)
    o += ci(300, 168, 50, INK) + face(300, 168, 50, "smile", -1)                        # hlava
    o += pl([(356, 246), (424, 238), (392, 168)], INK, 24)                              # pravá ruka hore
    o += f'<g transform="rotate(-12 384 150)">{rr(360, 104, 50, 88, 11, CARD2, INK, 5)}{ci(385, 122, 7, GOLD2)}</g>'
    for a in range(-60, 61, 30):                                                         # blesk
        r1, r2 = 64, 98
        ang = math.radians(a - 40)
        cx, cy = 388, 124
        o += ln(cx + r1 * math.cos(ang), cy + r1 * math.sin(ang), cx + r2 * math.cos(ang), cy + r2 * math.sin(ang), GOLD2, 9)
    for (sx, sy, s) in ((170, 110, 16), (445, 470, 12), (160, 470, 10)):                # iskričky
        o += f'<path d="M{sx},{sy-s} L{sx+s*.3},{sy-s*.3} L{sx+s},{sy} L{sx+s*.3},{sy+s*.3} L{sx},{sy+s} L{sx-s*.3},{sy+s*.3} L{sx-s},{sy} L{sx-s*.3},{sy-s*.3} Z" fill="{GOLD}"/>'
    return svg("0 0 600 600", o)


def postava_majitel():
    """Sedí na stroji s mobilom, hodiny 45 min."""
    o = ""
    # stroj: rám, sedadlo, operadlo, závažia
    o += rr(130, 150, 26, 390, 8, CARD2, INK3, 3)
    o += rr(130, 150, 120, 24, 8, CARD2, INK3, 3)
    for i in range(7):
        o += rr(150, 300 + i * 30, 70, 24, 6, GOLD if i < 5 else CARD2, "none")
    o += rr(232, 300, 26, 160, 10, CARD2, INK3, 3)                                        # operadlo
    o += rr(232, 430, 210, 34, 14, CARD2, INK3, 3)                                       # sedadlo
    o += rr(300, 464, 20, 76, 6, CARD2, INK3, 3)
    o += ln(120, 545, 480, 545, INK3, 4)
    # postava
    o += ln(300, 432, 400, 436, INK, 30) + ln(400, 436, 408, 528, INK, 28)              # stehno + lýtko
    o += rr(380, 520, 64, 26, 13, GOLD)
    o += rr(258, 270, 120, 170, 42, CARD2, INK, 6)                                      # tričko
    o += f'<path d="M282,272 Q318,300 354,272" stroke="{GOLD}" stroke-width="20" fill="none" stroke-linecap="round"/>'  # uterák okolo krku
    o += ln(284, 276, 290, 338, GOLD, 20) + ln(352, 276, 348, 322, GOLD, 20)
    o += pl([(368, 292), (404, 352), (352, 378)], INK, 22)
    o += pl([(270, 292), (290, 360), (340, 380)], INK, 22)
    o += f'<g transform="rotate(-18 350 372)">{rr(326, 344, 52, 34, 8, CARD, INK, 5)}</g>'  # mobil
    o += ci(318, 220, 48, INK) + face(318, 220, 48, "down", .6)
    # hodiny
    o += ci(470, 150, 62, CARD, GOLD, 8) + ln(470, 150, 470, 112, GOLD, 8) + ln(470, 150, 498, 160, GOLD, 8)
    o += tx(470, 250, "45 MIN", 40, GOLD, 900)
    return svg("0 0 600 600", o)


def postava_nohy():
    """Obrovský hrudník a ruky, tenké nôžky."""
    o = ""
    for s in (-1, 1):                                                                     # tenké nohy
        o += ln(300 + s * 22, 395, 300 + s * 30, 520, INK, 9)
        o += rr(300 + s * 30 - 20 + s * 6, 514, 40, 16, 8, GOLD)
    o += f'<path d="M150,190 L450,190 Q470,200 455,240 L348,400 L252,400 L145,240 Q130,200 150,190 Z" fill="{GOLD}"/>'
    o += ln(300, 230, 300, 300, GOLDINK, 5, op=.35)
    o += f'<path d="M232,250 Q265,270 298,250" stroke="{GOLDINK}" stroke-width="5" fill="none" opacity=".35"/>'
    o += f'<path d="M302,250 Q335,270 368,250" stroke="{GOLDINK}" stroke-width="5" fill="none" opacity=".35"/>'
    for s in (-1, 1):                                                                     # ruky v póze
        sx, sy = 300 + s * 150, 205
        ex, ey = 300 + s * 228, 245
        hx, hy = 300 + s * 222, 128
        o += ln(sx, sy, ex, ey, INK, 52) + ln(ex, ey, hx, hy, INK, 46)
        o += ci(300 + s * 205, 186, 38, INK)                                               # biceps
        o += ci(hx, hy - 6, 28, INK)
    o += rr(278, 150, 44, 40, 12, INK)                                                     # krk
    o += ci(300, 118, 44, INK) + face(300, 118, 44, "proud")
    return svg("0 0 600 600", o)


def postava_rozpravac():
    """Rozpráva, kým druhý čaká na stojan."""
    o = ""
    # bublina
    o += rr(70, 40, 300, 150, 34, CARD2, INK3, 4)
    o += f'<path d="M150,186 L140,236 L196,188 Z" fill="{CARD2}" stroke="{INK3}" stroke-width="4" stroke-linejoin="round"/>'
    o += rr(146, 186, 54, 8, 2, CARD2)
    o += tx(220, 108, "BLA BLA", 50, INK, 900) + tx(220, 160, "BLA…", 50, GOLD, 900)
    # rozprávač (vľavo)
    o += _legs(190, 420, 60, 110)
    o += rr(130, 270, 120, 160, 40, GOLD)
    o += pl([(140, 292), (100, 350), (112, 410)], INK, 22)
    o += pl([(240, 292), (300, 300), (330, 258)], INK, 22) + ci(334, 250, 14, INK)
    o += ci(190, 220, 46, INK) + face(190, 220, 46, "talk", .5)
    # čakajúci (vpravo) s jednoručkou
    o += _legs(440, 430, 56, 100, shoe=INK3)
    o += rr(384, 290, 112, 150, 38, CARD2, INK, 6)
    o += pl([(492, 312), (520, 380), (514, 430)], INK, 22)
    o += rr(486, 420, 60, 18, 6, INK) + rr(478, 408, 18, 42, 5, GOLD) + rr(536, 408, 18, 42, 5, GOLD)
    o += pl([(390, 312), (370, 380), (380, 432)], INK, 22)
    o += ci(440, 240, 44, INK) + face(440, 240, 44, "flat", -.6)
    o += tx(510, 190, "z", 34, INK3, 800) + tx(535, 160, "z", 44, INK3, 800) + tx(565, 124, "z", 54, INK3, 800)
    return svg("0 0 600 600", o)


# ---------------------------------------------------------------- kľuk zboku
def _rot(px, py, ox, oy, deg):
    a = math.radians(deg)
    dx, dy = px - ox, py - oy
    return ox + dx * math.cos(a) - dy * math.sin(a), oy + dx * math.sin(a) + dy * math.cos(a)


def kluk(sag=0, down=0.0, color=INK, guide=False, floor=True, angle=0, support=None, vb_w=800, vb_h=380,
         ox=0, oy=0, scale=1.0):
    """Postava v polohe kľuku zboku (hlava vpravo).
    sag – o koľko px prepadnú boky, down – 0 hore, 1 dole (hrudník pri zemi),
    angle – sklon celej postavy (pre kľuk o lavičku/stenu), support – 'bench'/'wall'."""
    fy = 330
    toe = (110, fy)
    ankle = (140, fy - 22)
    top_sh = (610, fy - 165)
    bot_sh = (612, fy - 58)
    sh = (top_sh[0] + (bot_sh[0] - top_sh[0]) * down, top_sh[1] + (bot_sh[1] - top_sh[1]) * down)
    # boky ležia na priamke členok–rameno, sag ich stiahne nadol
    t = 0.42
    hip = (ankle[0] + (sh[0] - ankle[0]) * t, ankle[1] + (sh[1] - ankle[1]) * t + sag)
    hand = (622, fy - 6)
    if down > .5:
        elbow = (sh[0] - 70, sh[1] - 34 * down)
    else:
        elbow = ((sh[0] + hand[0]) / 2 - 4 - 40 * down, (sh[1] + hand[1]) / 2 - 20 * down)
    d = math.hypot(sh[0] - hip[0], sh[1] - hip[1])
    ux, uy = (sh[0] - hip[0]) / d, (sh[1] - hip[1]) / d
    head = (sh[0] + ux * 62 + uy * 4, sh[1] + uy * 62 - ux * 30 * 0 - 8)

    pts = dict(toe=toe, ankle=ankle, hip=hip, sh=sh, elbow=elbow, hand=hand, head=head)
    if angle:
        pts = {k: _rot(v[0], v[1], toe[0], toe[1], angle) for k, v in pts.items()}

    def P(k):
        x, y = pts[k]
        return x * scale + ox, y * scale + oy

    o = ""
    if guide == "nad":                        # rovnobežne nad telom: telo rovné ako doska
        a, b = P("ankle"), P("sh")
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = math.hypot(dx, dy)
        px, py = dy / n * 50 * scale, -dx / n * 50 * scale
        o += ln(a[0] + px, a[1] + py, b[0] + px, b[1] + py, GOLD, 6 * scale, "4 16")
    elif guide:
        a, b = P("ankle"), P("sh")
        dx, dy = b[0] - a[0], b[1] - a[1]
        o += ln(a[0] - dx * .12, a[1] - dy * .12, b[0] + dx * .35, b[1] + dy * .35, GOLD, 6 * scale, "4 16")
    if support == "bench":
        hx, hy = P("hand")
        o += rr(hx - 70 * scale, hy + 6 * scale, 160 * scale, 24 * scale, 8 * scale, CARD2, INK3, 3)
        o += rr(hx - 50 * scale, hy + 30 * scale, 18 * scale, (fy * scale + oy) - (hy + 30 * scale), 4, CARD2, INK3, 3)
        o += rr(hx + 50 * scale, hy + 30 * scale, 18 * scale, (fy * scale + oy) - (hy + 30 * scale), 4, CARD2, INK3, 3)
    if support == "wall":
        hx, hy = P("hand")
        top = hy - 120 * scale
        o += rr(hx + 2 * scale, top, 30 * scale, (fy * scale + oy) - top + 4, 6, CARD2, INK3, 3)
    if floor:
        o += ln(ox + 40 * scale, fy * scale + oy + 4, ox + 760 * scale, fy * scale + oy + 4, INK3, 4)
    w = scale
    o += ln(*P("ankle"), *P("toe"), color, 20 * w)
    o += ln(*P("hip"), *P("ankle"), color, 34 * w)
    o += ln(*P("sh"), *P("hip"), color, 50 * w)
    o += pl([P("sh"), P("elbow"), P("hand")], color, 26 * w)
    hx, hy = P("head")
    o += ci(hx, hy, 36 * w, color)
    return o


def kluk_svg(**kw):
    return svg("0 0 800 380", kluk(**kw))


def lakte_zhora(spravne=True):
    """Pohľad zhora: lakte 90° do strán (zle) alebo ~45° (dobre)."""
    c = INK if spravne else DIM
    o = rr(140, 150, 120, 200, 40, c)                         # trup zhora
    o += ci(200, 108, 44, c)                                   # hlava
    for s in (-1, 1):
        sx, sy = 200 + s * 62, 172
        if spravne:
            ex, ey = 200 + s * 120, 252
        else:
            ex, ey = 200 + s * 150, 172
        hx, hy = 200 + s * 132, 312 if spravne else 270
        o += ln(sx, sy, ex, ey, c, 28) + ln(ex, ey, hx, hy, c, 24)
        o += ci(hx, hy, 15, c)
    # oblúk uhla (vpravo)
    if spravne:
        o += f'<path d="M262,250 A80,80 0 0 0 304,224" stroke="{GOLD}" stroke-width="7" fill="none"/>'
        o += tx(330, 300, "45°", 48, GOLD, 900, "start")
    else:
        o += f'<path d="M262,240 A68,68 0 0 0 330,172" stroke="{INK3}" stroke-width="7" fill="none"/>'
        o += tx(300, 120, "90°", 48, INK2, 900, "start")
    return svg("0 0 420 400", o)


# ---------------------------------------------------------------- brušáky a postava
def brusak():
    """Postava robí brušák na zemi."""
    fy = 420
    o = ln(40, fy + 6, 560, fy + 6, INK3, 4)
    hip = (300, fy - 30)
    knee = (400, fy - 140)
    foot = (480, fy - 16)
    sh = (165, fy - 105)
    o += ln(*hip, *knee, INK, 34) + ln(*knee, *foot, INK, 30) + rr(458, fy - 32, 60, 24, 12, GOLD)
    o += ln(*sh, *hip, INK, 50)
    o += pl([(178, fy - 120), (230, fy - 190), (178, fy - 176)], INK, 22)      # ruky za hlavou
    o += ci(140, fy - 160, 38, INK) + face(140, fy - 160, 38, "flat", .8)
    # pot
    o += f'<path d="M95,{fy-215} q-12,20 0,28 q12,-8 0,-28 Z" fill="{GOLD2}" opacity=".9"/>'
    o += tx(470, 160, "?", 230, GOLD, 900, stretch=70)
    o += tx(395, 120, "100×", 56, INK2, 900)
    return svg("0 0 600 460", o)


def telo_tuk():
    """Silueta – tuk ubúda z celého tela (vonkajšia čiarkovaná = predtým)."""
    def body(k, stroke, fill, dash=None, w=5):
        # jednoduchá silueta spredu, k = šírka
        d = (f"M300,{70} m-{40},0 a40,40 0 1,0 80,0 a40,40 0 1,0 -80,0 "
             f"M{300-70*k},150 Q300,{130} {300+70*k},150 L{300+92*k},{190} L{300+120*k},{330} L{300+96*k},{336} "
             f"L{300+76*k},{240} L{300+70*k},{330} Q{300+76*k},{380} {300+64*k},{420} L{300+56*k},{560} L{300+16*k},{560} "
             f"L300,{430} L{300-16*k},{560} L{300-56*k},{560} L{300-64*k},{420} Q{300-76*k},{380} {300-70*k},{330} "
             f"L{300-76*k},{240} L{300-96*k},{336} L{300-120*k},{330} L{300-92*k},{190} Z")
        da = f' stroke-dasharray="{dash}"' if dash else ""
        return f'<path d="{d}" stroke="{stroke}" stroke-width="{w}" fill="{fill}" stroke-linejoin="round"{da}/>'
    o = body(1.32, INK3, "none", "10 12", 5)
    o += body(1.0, INK, CARD2, None, 6)
    for (x, y, a) in ((150, 250, 0), (450, 250, 180), (180, 420, 0), (420, 420, 180), (300, 40, 90)):
        dx, dy = math.cos(math.radians(a)), math.sin(math.radians(a))
        x2, y2 = x + dx * 46, y + dy * 46
        o += ln(x, y, x2, y2, GOLD, 8)
        px, py = -dy, dx
        o += pl([(x2 - dx * 16 + px * 14, y2 - dy * 16 + py * 14), (x2, y2), (x2 - dx * 16 - px * 14, y2 - dy * 16 - py * 14)], GOLD, 8)
    return svg("0 0 600 600", o)


# ---------------------------------------------------------------- ikony
def ikona(nazov, c=GOLD, w=9):
    o = ""
    if nazov == "tanier":
        o += ci(60, 64, 40, "none", c, w) + ci(60, 64, 22, "none", c, w * .7)
        o += ln(10, 30, 10, 98, c, w * .8) + ln(110, 30, 110, 98, c, w * .8)
    elif nazov == "vajce":
        o += f'<path d="M60,14 C30,14 20,62 22,78 C24,100 42,110 60,110 C78,110 96,100 98,78 C100,62 90,14 60,14 Z" fill="none" stroke="{c}" stroke-width="{w}"/>'
    elif nazov == "cinka":
        o += ln(26, 60, 94, 60, c, w) + rr(14, 34, 16, 52, 5, c) + rr(90, 34, 16, 52, 5, c) + rr(2, 44, 12, 32, 4, c) + rr(106, 44, 12, 32, 4, c)
    elif nazov == "kroky":
        o += f'<ellipse cx="40" cy="70" rx="16" ry="26" fill="{c}"/><ellipse cx="80" cy="44" rx="16" ry="26" fill="{c}"/>'
        o += ci(40, 104, 9, c) + ci(80, 78, 9, c) + ci(40 - 10, 40, 5, c) + ci(80 + 10, 14, 5, c)
    elif nazov == "ulozit":
        o += f'<path d="M34,16 H86 V106 L60,84 L34,106 Z" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>'
    elif nazov == "poslat":
        o += f'<path d="M12,56 L108,14 L74,108 L56,66 Z M56,66 L108,14" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
    elif nazov == "sledovat":
        o += ci(48, 40, 22, "none", c, w) + f'<path d="M10,104 C10,80 26,68 48,68 C70,68 86,80 86,104" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
        o += ln(98, 30, 98, 66, c, w) + ln(80, 48, 116, 48, c, w)
    elif nazov == "komentar":
        o += f'<path d="M60,14 C30,14 12,32 12,56 C12,70 18,80 28,88 L22,108 L46,96 C50,97 55,98 60,98 C90,98 108,80 108,56 C108,32 90,14 60,14 Z" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>'
    return svg("0 0 120 120", o)


# ---------------------------------------------------------------- v2 kresby (lepšie čitateľné)
def lakte_zhora2(spravne=True):
    """Pohľad zhora na kľuk: celé telo (hlava, trup, nohy), lakte v tvare T (zle) alebo šípky (dobre)."""
    c = INK if spravne else DIM
    o = rr(60, 26, 280, 556, 34, CARD2, INK3, 3)                                  # podložka (pohľad zhora)
    for yy in range(70, 560, 60):
        o += ln(80, yy, 320, yy, INK3, 2, op=.35)
    o += ln(182, 330, 188, 548, c, 30) + ln(218, 330, 212, 548, c, 30)          # nohy
    o += rr(138, 112, 124, 236, 46, c)                                           # trup
    o += ci(200, 70, 38, c)                                                      # hlava
    for s_ in (-1, 1):
        sx, sy = 200 + s_ * 54, 142
        if spravne:                                                              # dlane o kúsok širšie ako ramená
            ex, ey = 200 + s_ * 122, 210
            hx, hy = 200 + s_ * 104, 150
        else:
            ex, ey = 200 + s_ * 160, 142
            hx, hy = 200 + s_ * 160, 176
        o += ln(sx, sy, ex, ey, c, 30) + ln(ex, ey, hx, hy, c, 24) + ci(hx, hy, 17, c)
    # uhol na pravej strane: medzi bokom trupu (zvislo nadol) a ramenom
    if spravne:
        o += f'<path d="M274,244 A90,90 0 0 0 324,226" stroke="{GOLD}" stroke-width="8" fill="none" stroke-linecap="round"/>'
        o += tx(300, 300, "45°", 46, GOLD, 900)
    else:
        o += f'<path d="M274,232 A92,92 0 0 0 342,166" stroke="{INK2}" stroke-width="8" fill="none" stroke-linecap="round"/>'
        o += tx(300, 300, "90°", 46, INK2, 900)
    return svg("20 20 360 568", o)


def kluky_stupne():
    """Štyri stupne kľuku od najľahšieho: stena, stôl, lavička, zem (vždy pevná opora)."""
    k, zem = .46, 400
    oy = zem - 330 * k
    o = ln(10, zem + 4, 1190, zem + 4, INK3, 4)
    o += kluk(angle=-60, support="wall", floor=False, scale=k, ox=0, oy=oy)
    o += kluk(angle=-40, support="bench", floor=False, scale=k, ox=235, oy=oy)
    o += kluk(angle=-19, support="bench", floor=False, scale=k, ox=520, oy=oy)
    o += kluk(scale=k, floor=False, ox=856, oy=oy)
    for x, t, c in ((110, "1. STENA", INK2), (390, "2. STÔL", INK2), (700, "3. LAVIČKA", INK2), (1035, "4. ZEM", GOLD)):
        o += tx(x, zem + 72, t, 42, c, 850)
    return svg("0 60 1200 430", o)


def rozsah_kluku(cely=True):
    """Kľuk zboku so stupnicou pohybu vpravo: celý rozsah (zlatá šípka) alebo polovica (sivá šípka + zvyšok bodkovane)."""
    x, hore, dole = 752, 128, 312
    if cely:
        o = kluk(down=1.0) + ln(x, hore, x, dole, GOLD, 7)
        o += pl([(x - 14, hore + 16), (x, hore), (x + 14, hore + 16)], GOLD, 7) + pl([(x - 14, dole - 16), (x, dole), (x + 14, dole - 16)], GOLD, 7)
    else:
        pol = (hore + dole) / 2
        o = kluk(down=.45, color=DIM) + ln(x, hore, x, pol, INK2, 7) + ln(x, pol + 22, x, dole, INK3, 6, "2 15")
        o += pl([(x - 14, hore + 16), (x, hore), (x + 14, hore + 16)], INK2, 7) + pl([(x - 14, pol - 16), (x, pol), (x + 14, pol - 16)], INK2, 7)
        o += tx(806, pol - 22, "½", 62, INK2, 900)
    return svg("30 78 820 272", o)


def kluk2(**kw):
    """Kľuk zboku s orezaným viewBoxom (postava vyplní priestor)."""
    return svg("30 78 760 272", kluk(**kw))


def plank_bok(color=INK, guide=True):
    """Plank na predlaktiach zboku."""
    fy = 330
    toe, ankle = (110, fy), (140, fy - 22)
    sh = (560, fy - 92)
    hip = (ankle[0] + (sh[0] - ankle[0]) * .42, ankle[1] + (sh[1] - ankle[1]) * .42)
    elbow, hand = (566, fy - 8), (668, fy - 8)
    head = (622, sh[1] - 20)
    o = ln(40, fy + 4, 760, fy + 4, INK3, 4)
    o += ln(*ankle, *toe, color, 20) + ln(*hip, *ankle, color, 34) + ln(*sh, *hip, color, 50)
    o += pl([sh, elbow, hand], color, 26) + ci(*head, 36, color)
    if guide:  # zlatá prerušovaná čiara NAD telom (rovnobežne): telo drž rovno ako dosku
        dx, dy = sh[0] - ankle[0], sh[1] - ankle[1]
        n = (dx * dx + dy * dy) ** .5
        ox, oy = dy / n * 52, -dx / n * 52
        o += ln(ankle[0] + ox, ankle[1] + oy, sh[0] + ox, sh[1] + oy, GOLD, 6, "4 16")
    return svg("30 140 760 210", o)


def telo_tuk2():
    """Postava spredu, okolo nej obrys „tuku“ – šípky ukazujú, že ubúda všade."""
    parts = [  # (x1, y1, x2, y2, šírka)
        (300, 175, 300, 330, 150), (300, 330, 300, 372, 142),
        (226, 180, 196, 336, 46), (374, 180, 404, 336, 46),
        (274, 390, 266, 566, 58), (326, 390, 334, 566, 58),
        (300, 120, 300, 150, 40)]
    head = (300, 84, 44)

    def layer(extra, col):
        o = ci(head[0], head[1], head[2] + extra / 2, col)
        for x1, y1, x2, y2, w in parts:
            o += ln(x1, y1, x2, y2, col, w + extra)
        return o
    o = layer(70, INK3) + layer(62, BG) + layer(0, INK)
    for (x, y, a) in ((88, 250, 0), (512, 250, 180), (150, 470, 0), (450, 470, 180), (300, -44, 90), (208, -8, 45), (392, -8, 135)):
        dx, dy = math.cos(math.radians(a)), math.sin(math.radians(a))
        x2, y2 = x + dx * 40, y + dy * 40
        o += ln(x, y, x2, y2, GOLD, 9)
        px, py = -dy, dx
        o += pl([(x2 - dx * 16 + px * 14, y2 - dy * 16 + py * 14), (x2, y2), (x2 - dx * 16 - px * 14, y2 - dy * 16 - py * 14)], GOLD, 9)
    return svg("40 -56 520 704", o)


def brusak2():
    """Brušák na zemi + veľký otáznik."""
    fy = 420
    o = ln(40, fy + 6, 760, fy + 6, INK3, 4)
    hip, knee, foot, sh = (320, fy - 30), (420, fy - 150), (510, fy - 16), (180, fy - 112)
    o += ln(*hip, *knee, INK, 36) + ln(*knee, *foot, INK, 32) + rr(488, fy - 32, 64, 26, 13, GOLD)
    o += ln(*sh, *hip, INK, 54)
    o += pl([(194, fy - 128), (250, fy - 200), (196, fy - 186)], INK, 24)
    o += ci(152, fy - 170, 40, INK) + face(152, fy - 170, 40, "flat", .8)
    o += f'<path d="M104,{fy-232} q-13,22 0,30 q13,-8 0,-30 Z" fill="{GOLD2}"/>'
    o += f'<path d="M86,{fy-190} q-9,15 0,21 q9,-6 0,-21 Z" fill="{GOLD2}" opacity=".8"/>'
    o += tx(660, 330, "?", 330, GOLD, 900, stretch=70)
    o += tx(478, 112, "100×", 64, INK2, 900)
    return svg("30 40 740 400", o)


ORez = ["110 30 380 540", "110 80 440 475", "50 60 500 480", "60 30 520 520"]


def postavy_rad(orez=False):
    """Všetky 4 typy (na obálku / záver). orez=True – tesný viewBox, postavy vyplnia bunku."""
    items = [postava_fotograf(), postava_majitel(), postava_nohy(), postava_rozpravac()]
    if orez:
        items = [x.replace('viewBox="0 0 600 600"', f'viewBox="{vb}"', 1) for x, vb in zip(items, ORez)]
    return items


# ---------------------------------------------------------------- jedlo
BANAN = "#f7dc8a"
CUC = "#7a4a78"      # lesné ovocie (tmavofialová)
CUC2 = "#4f5f9e"     # čučoriedky
ORECH = "#b58652"


def miska():
    """Tvarohová miska s banánom, lesným ovocím a orechmi."""
    o = f'<ellipse cx="300" cy="470" rx="230" ry="26" fill="#000" opacity=".35"/>'
    o += f'<path d="M80,300 Q90,470 300,470 Q510,470 520,300 Z" fill="{CARD2}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
    o += f'<ellipse cx="300" cy="300" rx="220" ry="58" fill="{INK}"/>'
    o += f'<path d="M107,386 Q300,452 493,386" stroke="{GOLD}" stroke-width="8" fill="none"/>'
    for (x, y) in ((210, 290), (262, 312), (318, 286), (372, 306), (420, 288)):          # banán
        o += f'<ellipse cx="{x}" cy="{y}" rx="30" ry="15" fill="{BANAN}" stroke="#e2c26a" stroke-width="3"/>'
        o += ci(x, y, 4, "#c9a85a")
    for (x, y, r, c) in ((176, 312, 15, CUC), (236, 272, 13, CUC2), (296, 318, 15, CUC), (346, 270, 13, CUC2),
                         (396, 322, 14, CUC), (446, 306, 13, CUC2), (150, 292, 12, CUC2), (470, 280, 12, CUC)):
        o += ci(x, y, r, c) + ci(x - r * .3, y - r * .35, r * .25, "#fff", op=.35)
    for (x, y, a) in ((285, 262, 20), (340, 330, -15), (230, 330, 40), (410, 266, -30)):  # orechy
        o += f'<g transform="rotate({a} {x} {y})"><path d="M{x-16},{y} q4,-14 16,-12 q12,-2 16,12 q-4,12 -16,10 q-12,2 -16,-10 Z" fill="{ORECH}"/>{ln(x, y-11, x, y+9, "#7f5a32", 3)}</g>'
    for (x, y) in ((200, 255), (380, 252), (300, 248)):                                   # škorica
        o += ci(x, y, 3, "#9b6a3c") + ci(x + 9, y + 6, 2.5, "#9b6a3c")
    return svg("40 180 520 320", o)


def palacinky():
    """Kôpka ovsených palaciniek so skyrom a banánom."""
    o = f'<ellipse cx="300" cy="500" rx="250" ry="30" fill="#000" opacity=".35"/>'
    o += f'<ellipse cx="300" cy="480" rx="250" ry="44" fill="{CARD2}" stroke="{INK3}" stroke-width="5"/>'       # tanier
    for i, y in enumerate((440, 400, 360, 320)):
        o += f'<ellipse cx="300" cy="{y + 12}" rx="190" ry="40" fill="#b9874a"/>'
        o += f'<ellipse cx="300" cy="{y}" rx="190" ry="40" fill="#d9a865"/>'
        o += f'<ellipse cx="300" cy="{y - 4}" rx="150" ry="26" fill="#e6bb7a" opacity=".6"/>'
    o += f'<path d="M190,300 Q200,250 260,262 Q290,232 330,256 Q390,244 404,296 Q380,320 300,318 Q220,320 190,300 Z" fill="{INK}"/>'  # skyr
    o += f'<path d="M222,312 Q214,350 226,372" stroke="{INK}" stroke-width="16" stroke-linecap="round" fill="none"/>'
    for (x, y) in ((250, 270), (318, 262), (366, 286)):
        o += f'<ellipse cx="{x}" cy="{y}" rx="26" ry="13" fill="{BANAN}" stroke="#e2c26a" stroke-width="3"/>' + ci(x, y, 4, "#c9a85a")
    for (x, y) in ((286, 290), (340, 300), (232, 296)):
        o += ci(x, y, 3, "#9b6a3c")
    return svg("30 200 540 340", o)


# ---------------------------------------------------------------- malé postavičky (scény)
def panak(cx, base, s=1.0, tricko=GOLD, mood="smile", look=0, ruky="dole", obrys=False):
    """Malá postavička spredu. base = y chodidiel."""
    o = ""
    hy = base - 300 * s
    ty, tb = base - 245 * s, base - 120 * s
    for k in (-1, 1):
        o += ln(cx + k * 18 * s, tb - 6 * s, cx + k * 28 * s, base - 12 * s, INK, 22 * s)
        o += rr(cx + k * 28 * s - 20 * s + k * 5 * s, base - 18 * s, 40 * s, 18 * s, 9 * s, GOLD if tricko != GOLD else INK)
    if ruky == "hore":
        o += ln(cx - 48 * s, ty + 20 * s, cx - 80 * s, ty - 50 * s, INK, 18 * s) + ln(cx + 48 * s, ty + 20 * s, cx + 80 * s, ty - 50 * s, INK, 18 * s)
    elif ruky == "bok":
        o += pl([(cx - 46 * s, ty + 22 * s), (cx - 74 * s, ty + 70 * s), (cx - 44 * s, ty + 100 * s)], INK, 18 * s)
        o += pl([(cx + 46 * s, ty + 22 * s), (cx + 74 * s, ty + 70 * s), (cx + 44 * s, ty + 100 * s)], INK, 18 * s)
    else:
        o += ln(cx - 48 * s, ty + 20 * s, cx - 60 * s, ty + 112 * s, INK, 18 * s) + ln(cx + 48 * s, ty + 20 * s, cx + 60 * s, ty + 112 * s, INK, 18 * s)
    if obrys:
        o += rr(cx - 52 * s, ty, 104 * s, tb - ty, 34 * s, CARD2, INK, 5 * s)
    else:
        o += rr(cx - 52 * s, ty, 104 * s, tb - ty, 34 * s, tricko)
    o += ci(cx, hy, 40 * s, INK) + face(cx, hy, 40 * s, mood, look)
    return o


def panak_sedi(cx, sedadlo, zem, s=1.0, tricko=GOLD, mood="proud", look=0):
    """Postavička sediaca spredu: trup končí na úrovni sedadla, kolená od seba, lýtka k zemi."""
    o = ""
    tb = sedadlo
    ty = tb - 125 * s
    hy = ty - 55 * s
    for k in (-1, 1):
        kx, ky = cx + k * 44 * s, tb + 6 * s
        o += ln(cx + k * 18 * s, tb - 8 * s, kx, ky, INK, 24 * s) + ln(kx, ky, kx + k * 4 * s, zem - 12 * s, INK, 22 * s)
        o += rr(kx + k * 4 * s - 20 * s + k * 5 * s, zem - 18 * s, 40 * s, 18 * s, 9 * s, INK if tricko == GOLD else GOLD)
    o += pl([(cx - 46 * s, ty + 22 * s), (cx - 70 * s, ty + 80 * s), (cx - 30 * s, ty + 112 * s)], INK, 18 * s)
    o += pl([(cx + 46 * s, ty + 22 * s), (cx + 70 * s, ty + 80 * s), (cx + 30 * s, ty + 112 * s)], INK, 18 * s)
    o += rr(cx - 52 * s, ty, 104 * s, tb - ty, 34 * s, tricko)
    o += ci(cx, hy, 40 * s, INK) + face(cx, hy, 40 * s, mood, look)
    return o


def lavicka(x, y, w=200):
    return rr(x, y, w, 22, 8, CARD2, INK3, 3) + rr(x + 16, y + 22, 14, 60, 4, CARD2, INK3, 3) + rr(x + w - 30, y + 22, 14, 60, 4, CARD2, INK3, 3)


def gym_pondelok():
    """Plný gym – rad na lavičku."""
    o = ln(20, 520, 780, 520, INK3, 4)
    o += lavicka(560, 440, 190) + rr(540, 300, 14, 220, 5, CARD2, INK3, 3) + rr(756, 300, 14, 220, 5, CARD2, INK3, 3)
    o += rr(520, 330, 270, 14, 5, INK3) + rr(526, 310, 22, 54, 6, GOLD) + rr(762, 310, 22, 54, 6, GOLD)
    cols = [GOLD, None, GOLD, None, GOLD, None, GOLD]
    xs = [470, 395, 320, 245, 170, 95]
    for i, x in enumerate(xs):
        o += panak(x, 520 - (i % 2) * 6, .78, GOLD if i % 2 == 0 else CARD2, "flat" if i < 4 else "smile", .5, obrys=(i % 2 == 1))
    o += rr(170, 150, 240, 66, 33, CARD2, GOLD, 3) + tx(290, 195, "RAD: 6 ĽUDÍ", 34, GOLD, 850)
    return svg("20 130 770 410", o)


def gym_piatok():
    """Prázdny gym – ty, upratovačka a chlapík na bicykli."""
    o = ln(20, 520, 780, 520, INK3, 4)
    # ty – pri lavičke, ruky hore od radosti
    o += lavicka(70, 440, 190) + panak(165, 520, .8, GOLD, "proud", 0, "hore")
    # upratovačka s mopom
    o += panak(420, 520, .78, CARD2, "smile", -.4, "bok", obrys=True)
    o += ln(470, 300, 500, 516, INK2, 8) + rr(470, 506, 70, 16, 6, INK2)
    o += f'<path d="M520,522 q30,-6 60,0" stroke="{INK3}" stroke-width="4" fill="none"/>'
    # chlapík na bicykli
    o += rr(640, 470, 110, 14, 6, CARD2, INK3, 3) + ln(668, 484, 650, 520, INK3, 10) + ln(730, 484, 750, 520, INK3, 10)
    o += ci(700, 470, 34, CARD2, INK3, 4) + ln(700, 436, 690, 360, INK3, 8) + rr(672, 352, 40, 12, 5, INK3)
    o += ln(744, 400, 770, 330, INK3, 8) + rr(754, 322, 36, 12, 5, INK3)
    o += panak(712, 470, .62, CARD2, "flat", .5, "dole", obrys=True)
    return svg("0 120 800 420", o)


def hodiny18():
    """Hodiny na 18:00 a tanier."""
    o = ci(300, 230, 170, CARD2, INK, 10)
    for i in range(12):
        a = math.radians(i * 30)
        o += ln(300 + 140 * math.sin(a), 230 - 140 * math.cos(a), 300 + 156 * math.sin(a), 230 - 156 * math.cos(a), INK3 if i % 3 else INK, 8)
    o += ln(300, 230, 300, 108, INK, 12) + ln(300, 230, 300, 312, GOLD, 18) + ci(300, 230, 16, GOLD)
    o += tx(300, 494, "18:00", 90, GOLD, 900)
    return svg("90 40 420 480", o)


def kalendar(vsetko=True, mesiac="DECEMBER", prvy=1, dni=31, den=None):
    """Kalendár mesiaca: 7 stĺpcov PO–NE, dni na správnych miestach.
    prvy = deň v týždni, na ktorý pripadá 1. deň (0 = PO … 6 = NE; december 2026 = 1, január 2027 = 4), dni = počet dní.
    vsetko=True – každý deň odfajknutý tréning; inak čísla dní a zlato zvýraznený deň `den`."""
    o = rr(60, 60, 480, 470, 34, CARD2, INK, 6) + rr(60, 60, 480, 88, 34, GOLD) + rr(60, 110, 480, 38, 0, GOLD)
    o += tx(300, 124, mesiac, 48, GOLDINK, 900)
    o += ci(150, 60, 14, INK) + ci(450, 60, 14, INK)
    bunka, medz = 54, 9
    x0, y0 = 300 - (7 * bunka + 6 * medz) / 2, 200
    for c, l in enumerate(("PO", "UT", "ST", "ŠT", "PI", "SO", "NE")):
        o += tx(x0 + c * (bunka + medz) + bunka / 2, 184, l, 26, INK2, 850)
    for d in range(1, dni + 1):
        r, c = divmod(prvy + d - 1, 7)
        x, y = x0 + c * (bunka + medz), y0 + r * (bunka + medz)
        zl = d == den
        o += rr(x, y, bunka, bunka, 12, GOLD if zl else BG, GOLD if zl else INK3, 2)
        if vsetko:
            o += pl([(x + 13, y + 28), (x + 24, y + 39), (x + 42, y + 15)], GOLD, 7)
        else:
            o += tx(x + bunka / 2, y + 37, str(d), 28, GOLDINK if zl else INK2, 850)
    return svg("40 30 520 520", o)


def realita():
    """Gauč, koláče a chladnička."""
    o = ln(20, 520, 780, 520, INK3, 4)
    # chladnička
    o += rr(600, 160, 150, 360, 22, CARD2, INK, 6) + ln(600, 290, 750, 290, INK, 6) + rr(616, 200, 10, 60, 4, INK) + rr(616, 310, 10, 80, 4, INK)
    # gauč
    o += rr(60, 380, 380, 110, 30, CARD2, INK3, 4) + rr(40, 340, 60, 160, 26, CARD2, INK3, 4) + rr(400, 340, 60, 160, 26, CARD2, INK3, 4)
    o += rr(90, 330, 320, 70, 26, CARD2, INK3, 4)
    # postavička sedí na gauči
    o += panak_sedi(250, 420, 520, .8, GOLD, "proud", .3)
    # tanier s koláčmi
    o += rr(462, 462, 116, 12, 5, INK2) + ln(480, 474, 474, 516, INK3, 8) + ln(560, 474, 566, 516, INK3, 8)      # stolík
    o += f'<ellipse cx="520" cy="454" rx="52" ry="9" fill="{INK}"/>'
    for (x, y) in ((498, 436), (542, 436), (520, 412)):
        o += ci(x, y, 22, "#c48a4a") + ci(x - 6, y - 4, 4, "#6b4226") + ci(x + 7, y + 3, 4, "#6b4226")
    # šípka ku chladničke
    o += f'<path d="M330,250 Q470,140 590,220" stroke="{GOLD}" stroke-width="8" fill="none" stroke-dasharray="4 16" stroke-linecap="round"/>'
    o += pl([(568, 196), (592, 222), (560, 230)], GOLD, 8)
    o += tx(450, 140, "KARDIO", 40, GOLD, 900)
    return svg("0 100 800 440", o)


# ---------------------------------------------------------------- ikony pre ankety / zoznamy
def ikona2(nazov, c=GOLD, w=10):
    o = ""
    if nazov == "slnko":
        o += ci(100, 100, 36, "none", c, w)
        for i in range(8):
            a = math.radians(i * 45)
            o += ln(100 + 54 * math.cos(a), 100 + 54 * math.sin(a), 100 + 76 * math.cos(a), 100 + 76 * math.sin(a), c, w)
    elif nazov == "mesiac":
        o += f'<path d="M126,40 A64,64 0 1,0 160,128 A50,50 0 1,1 126,40 Z" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>'
        o += ci(150, 62, 6, c) + ci(174, 92, 4.5, c)
    elif nazov == "cinka":
        o += ln(46, 100, 154, 100, c, w) + rr(30, 62, 22, 76, 6, c) + rr(148, 62, 22, 76, 6, c) + rr(12, 76, 18, 48, 5, c) + rr(170, 76, 18, 48, 5, c)
    elif nazov == "stroj":
        o += rr(40, 30, 16, 150, 4, c) + rr(40, 30, 80, 14, 4, c)
        for i in range(5):
            o += rr(64, 80 + i * 18, 46, 13, 3, c)
        o += rr(124, 120, 54, 16, 6, c) + rr(140, 60, 14, 76, 5, c) + ln(30, 182, 186, 182, c, w * .7)
    elif nazov == "nota":
        o += ci(72, 140, 24, c) + ci(144, 124, 24, c) + ln(94, 140, 94, 46, c, w) + ln(166, 124, 166, 30, c, w) + ln(94, 50, 166, 34, c, w * 1.6)
    elif nazov == "mikrofon":
        o += rr(76, 24, 48, 92, 24, "none", c, w) + f'<path d="M56,92 Q56,142 100,142 Q144,142 144,92" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
        o += ln(100, 142, 100, 176, c, w) + ln(72, 178, 128, 178, c, w)
    elif nazov == "drep":
        o += ci(110, 34, 18, c) + ln(104, 54, 92, 110, c, w * 1.4) + ln(92, 110, 140, 118, c, w * 1.2) + ln(140, 118, 132, 172, c, w * 1.1)
        o += ln(56, 64, 156, 64, c, w) + rr(40, 46, 16, 36, 4, c) + rr(156, 46, 16, 36, 4, c) + ln(104, 64, 100, 60, c, w)
    elif nazov == "beh":
        o += ci(118, 34, 18, c) + ln(110, 56, 94, 108, c, w * 1.3) + pl([(108, 66), (138, 84), (154, 70)], c, w) + pl([(104, 70), (78, 88), (66, 76)], c, w)
        o += pl([(94, 108), (124, 134), (112, 168)], c, w * 1.1) + pl([(94, 108), (72, 140), (44, 150)], c, w * 1.1)
        o += ln(20, 182, 180, 182, c, w * .7)
    elif nazov == "tv":
        o += rr(24, 40, 152, 104, 14, "none", c, w) + ln(70, 176, 130, 176, c, w) + ln(100, 146, 100, 174, c, w)
    elif nazov == "cips":
        # vrecko čipsov: zúbkovaný zvar hore aj dole, vypuklé boky, na vrecku zvlnený lupienok
        hore = " ".join(f"L{48 + 13 * i},{34 if i % 2 else 22}" for i in range(1, 9))
        dole = " ".join(f"L{152 - 13 * i},{168 if i % 2 else 180}" for i in range(1, 9))
        o += f'<path d="M48,22 {hore} Q168,100 152,180 {dole} Q32,100 48,22 Z" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>'
        o += ln(56, 56, 144, 56, c, w * .6) + ln(56, 148, 144, 148, c, w * .6)
        o += f'<path d="M66,112 Q70,80 100,90 Q128,98 136,84 Q142,116 112,124 Q84,130 66,112 Z" fill="{c}"/>'
    elif nazov == "hodiny":
        o += ci(100, 104, 70, "none", c, w) + ln(100, 104, 100, 62, c, w) + ln(100, 104, 132, 120, c, w)
    elif nazov == "tanier":
        o += ci(100, 104, 62, "none", c, w) + ci(100, 104, 36, "none", c, w * .7) + ln(18, 50, 18, 160, c, w * .8) + ln(182, 50, 182, 160, c, w * .8)
    elif nazov == "spanok":
        o += f'<path d="M126,40 A64,64 0 1,0 160,128 A50,50 0 1,1 126,40 Z" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>'
        o += tx(150, 70, "z", 40, c, 900) + tx(176, 40, "z", 30, c, 900)
    elif nazov == "prechadzka":
        o += ci(110, 34, 18, c) + ln(106, 56, 98, 116, c, w * 1.3) + pl([(98, 116), (118, 146), (116, 176)], c, w * 1.1) + pl([(98, 116), (80, 148), (70, 176)], c, w * 1.1)
        o += pl([(104, 70), (124, 96), (130, 120)], c, w) + pl([(104, 70), (86, 98), (80, 118)], c, w)
    elif nazov == "darcek":
        o += rr(36, 82, 128, 96, 10, "none", c, w) + rr(28, 56, 144, 30, 8, "none", c, w) + ln(100, 56, 100, 178, c, w)
        o += f'<path d="M100,56 Q70,16 56,40 Q50,58 100,56 Q130,16 144,40 Q150,58 100,56" fill="none" stroke="{c}" stroke-width="{w*.8}"/>'
    elif nazov == "maso":
        o += f'<path d="M66,34 C110,14 166,54 146,104 C134,134 104,144 82,130 C50,112 34,58 66,34 Z" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>'
        o += ln(108, 128, 146, 166, c, w * 1.3) + ci(140, 178, 13, c) + ci(158, 160, 13, c)
    elif nazov == "kura":                        # sliepka z boku (kuracie mäso)
        o += f'<path d="M28,64 Q40,104 84,100 Q108,96 112,62 Q114,38 134,38 Q154,40 154,64 Q156,146 98,150 Q40,150 28,64 Z" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>'
        o += f'<path d="M154,58 L178,68 L154,78" fill="none" stroke="{c}" stroke-width="{w*.9}" stroke-linejoin="round" stroke-linecap="round"/>'
        o += f'<path d="M118,36 Q116,18 128,24 Q134,12 142,24 Q154,20 150,38" fill="none" stroke="{c}" stroke-width="{w*.9}" stroke-linejoin="round" stroke-linecap="round"/>'
        o += ci(136, 60, 5.5, c) + ln(84, 152, 84, 180, c, w * .9) + ln(112, 150, 112, 180, c, w * .9) + ln(72, 182, 96, 182, c, w * .8) + ln(102, 182, 126, 182, c, w * .8)
        o += f'<path d="M72,118 Q94,134 118,112" fill="none" stroke="{c}" stroke-width="{w*.8}" stroke-linecap="round"/>'
    elif nazov == "babatko":                     # tvár bábätka s kučierkou
        o += ci(100, 112, 62, "none", c, w) + ci(78, 108, 6.5, c) + ci(122, 108, 6.5, c)
        o += f'<path d="M80,134 Q100,152 120,134" fill="none" stroke="{c}" stroke-width="{w*.9}" stroke-linecap="round"/>'
        o += f'<path d="M100,50 Q92,22 114,22 Q132,24 126,40 Q120,50 110,42" fill="none" stroke="{c}" stroke-width="{w*.9}" stroke-linecap="round"/>'
        o += f'<path d="M38,104 Q22,104 24,118 Q28,130 40,126 M162,104 Q178,104 176,118 Q172,130 160,126" fill="none" stroke="{c}" stroke-width="{w*.9}" stroke-linecap="round"/>'
    elif nazov == "tvaroh":
        o += f'<path d="M46,78 L154,78 L142,172 L58,172 Z" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>'
        o += rr(34, 52, 132, 26, 10, "none", c, w) + ln(70, 118, 130, 118, c, w * .6)
    elif nazov == "vajcia":
        for (x, y, k) in ((70, 112, .9), (134, 100, 1.0)):
            o += (f'<path d="M{x},{y-52*k} C{x-30*k},{y-52*k} {x-40*k},{y-4*k} {x-38*k},{y+14*k} C{x-36*k},{y+38*k} {x-18*k},{y+48*k} {x},{y+48*k} '
                  f'C{x+18*k},{y+48*k} {x+36*k},{y+38*k} {x+38*k},{y+14*k} C{x+40*k},{y-4*k} {x+30*k},{y-52*k} {x},{y-52*k} Z" fill="none" stroke="{c}" stroke-width="{w}"/>')
    elif nazov == "teplomer":
        o += ci(88, 150, 27, c) + rr(72, 22, 32, 118, 16, "none", c, w * .9) + ln(88, 150, 88, 84, c, w * 1.2)
        for yy in (48, 74, 100):
            o += ln(124, yy, 146, yy, c, w * .8)
    elif nazov == "hrncek":
        o += f'<path d="M42,84 L134,84 L126,164 Q125,174 114,174 L62,174 Q51,174 50,164 Z" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>'
        o += f'<path d="M132,102 Q166,100 160,128 Q154,150 128,148" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
        for x in (70, 104):
            o += f'<path d="M{x},62 q-12,-14 0,-26 q10,-12 0,-24" fill="none" stroke="{c}" stroke-width="{w*.8}" stroke-linecap="round"/>'
    elif nazov == "krigel":                      # pohár s uchom – pivo alebo sladený nápoj
        o += f'<path d="M40,56 L132,56 L126,176 L46,176 Z" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>'
        o += f'<path d="M132,82 L152,82 Q170,82 170,100 L170,126 Q170,146 150,146 L128,146" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
        o += f'<path d="M34,52 Q34,28 58,30 Q70,14 88,26 Q106,14 118,30 Q140,30 138,52 Z" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>'
        o += ln(70, 84, 72, 150, c, w * .8) + ln(102, 84, 100, 150, c, w * .8)
    elif nazov == "fazula":
        o += f'<path d="M26,100 Q32,176 100,176 Q168,176 174,100 Z" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>'
        for (x, y) in ((62, 86), (88, 78), (114, 82), (140, 88), (76, 62), (104, 58), (128, 64), (100, 38)):
            o += f'<ellipse cx="{x}" cy="{y}" rx="13" ry="9" fill="{c}"/>'
    elif nazov == "klas":                        # klas obilia (obilniny, vločky, celozrnné pečivo)
        o += ln(100, 186, 100, 40, c, w * .8)
        for i, y in enumerate((52, 80, 108, 136)):
            for k in (-1, 1):
                o += (f'<ellipse cx="{100 + k * 22}" cy="{y}" rx="13" ry="22" fill="{c}" '
                      f'transform="rotate({k * 28} {100 + k * 22} {y})"/>')
        o += f'<ellipse cx="100" cy="30" rx="11" ry="20" fill="{c}"/>'
    elif nazov == "jablko":                      # jablko so stopkou a lístkom (ovocie a zelenina)
        o += (f'<path d="M100,62 C74,40 30,52 32,102 C34,150 66,182 88,180 C96,179 100,174 100,174 '
              f'C100,174 104,179 112,180 C134,182 166,150 168,102 C170,52 126,40 100,62 Z" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>')
        o += f'<path d="M100,62 Q98,40 108,22" fill="none" stroke="{c}" stroke-width="{w*.8}" stroke-linecap="round"/>'
        o += f'<path d="M110,36 Q134,14 156,26 Q138,48 110,36 Z" fill="{c}"/>'
    elif nazov == "schody":                      # schodisko z boku a šípka hore
        o += pl([(24, 176), (24, 140), (64, 140), (64, 104), (104, 104), (104, 68), (144, 68), (144, 32), (180, 32)], c, w)
        o += ln(24, 176, 180, 176, c, w * .7)
    elif nazov == "mobil":                       # mobil s počítadlom krokov (stopa a riadky)
        o += rr(56, 18, 88, 164, 18, "none", c, w) + ln(88, 158, 112, 158, c, w * .8)
        o += f'<path d="M92,58 C84,58 82,72 84,86 C86,98 92,106 100,106 C108,106 112,98 112,86 C112,70 106,58 100,58 Z" fill="{c}"/>'
        o += ln(78, 126, 122, 126, c, w * .8)
    elif nazov == "kalendar":                    # list kalendára s krúžkami a mriežkou dní
        o += rr(28, 40, 144, 136, 16, "none", c, w) + ln(28, 80, 172, 80, c, w)
        o += ln(64, 22, 64, 54, c, w) + ln(136, 22, 136, 54, c, w)
        for x in (62, 100, 138):
            for y in (110, 146):
                o += ci(x, y, 8, c)
    elif nazov == "plamen":                      # energia, ktorú telo spáli (nielen pri cvičení)
        o += (f'<path d="M100,18 C108,58 150,80 152,126 C154,162 128,184 100,184 C72,184 46,162 48,126 C50,98 66,84 72,60 '
              f'C84,78 90,92 92,108 C104,86 106,54 100,18 Z" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>')
        o += f'<path d="M100,118 C112,136 122,148 120,162 C118,174 110,180 100,180 C90,180 82,174 80,162 C80,148 92,140 100,118 Z" fill="{c}"/>'
    return svg("0 0 200 200", o)


def vahy(sklon=7):
    """Rovnováha: príjem (tanier) vs. výdaj (plameň – celý výdaj, nielen cvičenie; 18. 12.). sklon > 0 – ťažšia je strana VYDÁŠ (chudnutie), sklon < 0 – ZJEŠ, 0 – rovnováha.
    Misky visia z ramena zvislo, ikony stoja na miske."""
    cx, cy, r = 300, 118, 205
    a = math.radians(sklon)
    o = ln(cx, cy, cx, 470, INK, 14) + rr(cx - 90, 466, 180, 24, 10, INK)
    kon = [(cx - r * math.cos(a), cy - r * math.sin(a)), (cx + r * math.cos(a), cy + r * math.sin(a))]
    o += ln(*kon[0], *kon[1], INK, 14) + ci(cx, cy, 18, GOLD)
    for (x, y), ik, lbl in zip(kon, ("tanier", "plamen"), ("ZJEŠ", "VYDÁŠ")):
        py = y + 196                                                            # okraj misky
        o += ln(x, y, x - 76, py, INK3, 4) + ln(x, y, x + 76, py, INK3, 4)
        inner = ikona2(ik); inner = inner[inner.index(">") + 1:-6]
        o += f'<svg x="{x-52}" y="{py-106}" width="104" height="104" viewBox="0 0 200 200">{inner}</svg>'
        o += f'<path d="M{x-92},{py} Q{x},{py+58} {x+92},{py} Z" fill="{CARD2}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
        o += tx(x, py + 88, lbl, 44, INK, 900)
    return svg("0 60 600 450", o)


def kalendar_dnes():
    """List z kalendára bez konkrétneho dátumu: „Začínam v pondelok“ prečiarknuté, platí DNES."""
    o = rr(60, 60, 480, 470, 34, CARD2, INK, 6) + rr(60, 60, 480, 88, 34, GOLD) + rr(60, 110, 480, 38, 0, GOLD)
    o += tx(300, 124, "ZAČÍNAM", 48, GOLDINK, 900)
    o += ci(150, 60, 14, INK) + ci(450, 60, 14, INK)
    o += tx(300, 262, "V PONDELOK", 66, INK2, 900) + ln(104, 262, 496, 216, GOLD, 8)
    o += tx(300, 430, "DNES", 168, GOLD, 900)
    return svg("40 30 520 520", o)


def vecera_spanok(label="2 – 3 h"):
    """Tanier → odstup → spánok (odstup väčšieho jedla od spánku). Od 25. 12. bez čísla (label=None)."""
    vloz = lambda n, x: f'<svg x="{x}" y="0" width="200" height="200" viewBox="0 0 200 200">{ikona2(n)[ikona2(n).index(">") + 1:-6]}</svg>'
    o = vloz("tanier", 0) + vloz("spanok", 640)
    o += ln(250, 112, 560, 112, GOLD, 8, "2 22") + pl([(566, 88), (594, 112), (566, 136)], GOLD, 10)
    if label:
        o += tx(418, 74, label, 62, INK, 900)
    return svg("0 0 860 200", o)


def ikony_rad(nazvy, gap=40):
    """Ikony (ikona2) vedľa seba v jednom SVG."""
    o = ""
    for i, n in enumerate(nazvy):
        inner = ikona2(n)
        inner = inner[inner.index(">") + 1:-6]
        o += f'<svg x="{i * (200 + gap)}" y="0" width="200" height="200" viewBox="0 0 200 200">{inner}</svg>'
    w = len(nazvy) * 200 + (len(nazvy) - 1) * gap
    return svg(f"0 0 {w} 200", o)


# ---------------------------------------------------------------- drep (7. 12. 2026)
def _norm(x, y):
    d = math.hypot(x, y)
    return x / d, y / d


def drep_bok(chyba=None, color=INK, guide=True):
    """Drep zboku v spodnej polohe, postava pozerá doprava.
    chyba=None – správne, 'pety' – dvíhajú sa päty (váha na špičkách), 'chrbat' – guľatý chrbát.
    guide=True – čiara pozdĺž chrbta, 'chodidlo' – čiara pod celým chodidlom, False – bez pomôcky."""
    fy = 540
    if chyba == "pety":
        heel, toe, ankle = (268, fy - 52), (354, fy - 4), (290, fy - 68)
        knee, hip = (398, 376), (242, 372)
    else:
        heel, toe, ankle = (236, fy - 6), (346, fy - 6), (256, fy - 28)
        knee, hip = (352, 392), (195, 388)
    tx_, ty_ = _norm(0.66, -0.75)             # smer od bokov k ramenám (predklon ~41°)
    L = 196
    sh = (hip[0] + tx_ * L, hip[1] + ty_ * L)
    nb = (ty_, -tx_)                            # kolmica na stranu chrbta (hore-vľavo)
    if nb[1] > 0:
        nb = (-nb[0], -nb[1])
    head = (sh[0] + tx_ * 60, sh[1] + ty_ * 60)
    if chyba == "chrbat":
        head = (head[0] + 12, head[1] + 14)
    elbow, hand = (sh[0] + 78, sh[1] + 10), (sh[0] + 156, sh[1] + 18)
    x0 = 176 if chyba == "pety" else 130       # ľavý okraj výrezu (postava vyplní kartu)
    o = ln(x0 + 12, fy + 4, x0 + 388, fy + 4, INK3, 4)
    if guide == "chodidlo":                     # zvýrazniť, že na zemi je celé chodidlo
        o += ln(heel[0] - 14, fy + 12, toe[0] + 14, fy + 12, GOLD, 9)
    elif guide:
        off = 46
        a = (hip[0] - tx_ * 40 + nb[0] * off, hip[1] - ty_ * 40 + nb[1] * off)
        b = (sh[0] + tx_ * 70 + nb[0] * off, sh[1] + ty_ * 70 + nb[1] * off)
        o += ln(*a, *b, GOLD, 6, "4 16")
    # nohy
    o += ln(*hip, *knee, color, 38) + ln(*knee, *ankle, color, 32)
    o += ln(*heel, *toe, color, 22) + ln(*ankle, heel[0] + 8, heel[1] - 4, color, 22)
    if chyba == "pety":                         # medzera pod pätou + šípka hore
        hx = heel[0] - 4
        o += ln(hx, fy - 6, hx, heel[1] + 18, INK2, 6)
        o += pl([(hx - 13, heel[1] + 32), (hx, heel[1] + 16), (hx + 13, heel[1] + 32)], INK2, 6)
    # trup
    if chyba == "chrbat":
        mx, my = (hip[0] + sh[0]) / 2, (hip[1] + sh[1]) / 2
        c = (mx + nb[0] * 92, my + nb[1] * 92)
        o += (f'<path d="M{hip[0]+8:.1f},{hip[1]+10:.1f} Q{c[0]:.1f},{c[1]:.1f} {sh[0]:.1f},{sh[1]:.1f}" '
              f'stroke="{color}" stroke-width="52" fill="none" stroke-linecap="round"/>')
    else:
        o += ln(*hip, *sh, color, 52)
    o += pl([sh, elbow, hand], color, 26)
    o += ci(*head, 37, color)
    return svg(f"{x0} 136 400 430", o)


def drep_predu(kolena_dnu=False, color=INK, tricko=GOLD, guide=True, mood="smile"):
    """Drep spredu v spodnej polohe. kolena_dnu=True – kolená padajú dovnútra."""
    fy, cx = 540, 300
    o = ln(80, fy + 4, 520, fy + 4, INK3, 4)
    shoe = GOLD if color == INK else color
    if kolena_dnu:
        knees = ((272, 420), (328, 420))
    else:
        knees = ((200, 410), (400, 410))
    hips = ((262, 384), (338, 384))
    ankles = ((226, fy - 30), (374, fy - 30))
    for k, (hp, kn, an) in zip((-1, 1), zip(hips, knees, ankles)):
        o += ln(*hp, *kn, color, 40) + ln(*kn, *an, color, 34)
        o += f'<g transform="rotate({k * 16} {an[0]} {fy - 10})">{rr(an[0] - 32, fy - 22, 64, 24, 12, shoe)}</g>'
    if guide and not kolena_dnu:                  # koleno v smere špičky
        for k, (kn, an) in zip((-1, 1), zip(knees, ankles)):
            o += ln(kn[0] + k * 2, kn[1] - 46, an[0] + k * 18, fy - 2, GOLD, 7, "2 14")
    if kolena_dnu and guide:                      # šípky dovnútra pri kolenách
        for k, kn in zip((-1, 1), knees):
            x0 = kn[0] + k * 64
            o += pl([(x0 + k * 14, kn[1] - 18), (x0, kn[1]), (x0 + k * 14, kn[1] + 18)], INK2, 6)
    o += rr(cx - 56, 246, 112, 150, 36, tricko)
    o += pl([(cx - 50, 270), (cx - 66, 330), (cx - 16, 340)], color, 22)
    o += pl([(cx + 50, 270), (cx + 66, 330), (cx + 16, 340)], color, 22)
    o += ci(cx, 194, 42, color) + face(cx, 194, 42, mood)
    return svg("110 130 380 430", o)


def drep_titul():
    """Obálka: drep spredu s kolenami dnu + odznak X."""
    inner = drep_predu(kolena_dnu=True, color=INK, tricko=GOLD, guide=True, mood="flat")
    inner = inner[inner.index(">") + 1:-6]
    return svg("130 125 440 440", inner + badge_x(500, 190, 46))


# ---------------------------------------------------------------- strava a rady (7. 12. 2026)
def tanier_bielkoviny():
    """Tanier zhora: kuracie mäso, vajcia, tvaroh; príbor po stranách."""
    o = ci(300, 300, 228, CARD2, INK, 8) + ci(300, 300, 170, "none", INK3, 4)
    o += (f'<path d="M168,258 C186,196 286,182 322,232 C350,272 324,336 262,346 C198,356 150,318 168,258 Z" fill="{ORECH}"/>')
    for x1, y1, x2, y2 in ((204, 228, 228, 322), (240, 216, 266, 326), (278, 220, 298, 306)):   # ryhy od grilu končia vnútri mäsa
        o += ln(x1, y1, x2, y2, "#8a5f34", 9)
    for (x, y) in ((392, 226), (440, 304)):
        o += f'<ellipse cx="{x}" cy="{y}" rx="46" ry="35" fill="{INK}"/>' + ci(x, y, 18, GOLD)
    o += (f'<path d="M262,442 C258,402 300,384 326,398 C352,382 396,398 392,436 C380,452 280,456 262,442 Z" fill="#f7f1e3"/>')
    o += f'<path d="M300,404 q14,-14 30,-4" stroke="{INK3}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    o += ln(14, 160, 14, 440, INK2, 10) + ln(0, 160, 0, 236, INK2, 6) + ln(28, 160, 28, 236, INK2, 6)
    o += f'<path d="M586,160 C610,200 610,260 590,300 L590,440" stroke="{INK2}" stroke-width="10" fill="none" stroke-linecap="round"/>'
    return svg("-20 60 640 480", o)


def tyzden(dni=(0, 2, 4)):
    """Týždeň: 3 tréningové dni (zlaté s fajkou), ostatné voľno."""
    labels = ["PO", "UT", "ST", "ŠT", "PI", "SO", "NE"]
    o = ""
    for i, l in enumerate(labels):
        x = 10 + i * 84
        on = i in dni
        o += rr(x, 40, 72, 150, 18, GOLD if on else CARD2, "none" if on else INK3, 0 if on else 3)
        o += tx(x + 36, 86, l, 32, GOLDINK if on else INK2, 900)
        if on:
            o += pl([(x + 18, 136), (x + 32, 152), (x + 56, 118)], GOLDINK, 9)
        else:
            o += ln(x + 24, 138, x + 48, 138, INK3, 6)
    return svg("0 20 600 190", o)


def graf_progres():
    """Stĺpce, ktoré postupne rastú – pridávanie po kúsku."""
    base = 440
    o = ln(40, base, 600, base, INK3, 4)
    hs = [90, 140, 195, 260]
    for i, h in enumerate(hs):
        x = 70 + i * 132
        last = i == len(hs) - 1
        o += rr(x, base - h, 92, h, 14, GOLD if last else CARD2, "none" if last else INK3, 0 if last else 3)
        o += tx(x + 46, base - h - 24, "+", 56, GOLD if last else INK2, 900)
    return svg("30 110 590 350", o)


def _list(x, y, s, side, col):
    return (f'<path d="M{x:.1f},{y:.1f} C{x + side*30*s:.1f},{y - 34*s:.1f} {x + side*70*s:.1f},{y - 30*s:.1f} {x + side*88*s:.1f},{y - 62*s:.1f} '
            f'C{x + side*52*s:.1f},{y - 74*s:.1f} {x + side*14*s:.1f},{y - 50*s:.1f} {x:.1f},{y:.1f} Z" fill="{col}"/>')


def rastlinky():
    """Tri rastlinky – od malej po veľkú (trpezlivosť)."""
    base = 450
    o = ln(40, base, 580, base, INK3, 4)
    for i, (x, h, s) in enumerate(((140, 40, .55), (310, 105, .8), (480, 190, 1.1))):
        col = GOLD if i == 2 else INK2
        top = base - 62
        o += ln(x, top, x, top - h, col, 9)
        o += _list(x, top - h + 6, s, 1, col) + _list(x, top - h + 6, s, -1, col)
        if i == 2:
            o += _list(x, top - h * .5, s * .9, 1, col) + _list(x, top - h * .45, s * .8, -1, col)
        o += f'<path d="M{x-46},{top} L{x+46},{top} L{x+36},{base} L{x-36},{base} Z" fill="{CARD2}" stroke="{INK3}" stroke-width="4" stroke-linejoin="round"/>'
    return svg("40 100 560 370", o)


def zaciatocnik():
    """Postavička s jednoručkou pri lavičke, bublina s otáznikom."""
    o = ln(40, 520, 780, 520, INK3, 4)
    o += lavicka(430, 440, 280)
    o += panak(270, 520, 1.0, GOLD, "smile", .4, "dole")
    for x, y, w_, h_ in ((292, 366, 20, 48), (360, 366, 20, 48)):      # kotúče s tmavým obrysom, aby nesplynuli s tričkom
        o += rr(x - 6, y - 6, w_ + 12, h_ + 12, 11, BG)
    o += rr(308, 383, 56, 14, 6, INK2)
    for x, y, w_, h_ in ((292, 366, 20, 48), (360, 366, 20, 48)):
        o += rr(x, y, w_, h_, 6, INK2)
    o += ci(330, 388, 11, INK)
    o += rr(350, 70, 170, 120, 34, CARD2, INK3, 4)
    o += f'<path d="M372,186 L340,228 L404,188 Z" fill="{CARD2}" stroke="{INK3}" stroke-width="4" stroke-linejoin="round"/>'
    o += rr(370, 180, 40, 10, 2, CARD2)
    o += tx(435, 162, "?", 96, GOLD, 900)
    return svg("150 55 580 475", o)


def skala_bielkoviny():
    """Škála g bielkovín na kg: 0,83 = základ pre dospelých podľa EFSA, 1,6 – 2,2 = ak cvičíš a chceš svaly."""
    x0, x1, y = 60, 900, 170
    X = lambda v: x0 + (x1 - x0) * v / 2.5
    o = rr(x0, y - 18, x1 - x0, 36, 18, CARD2, INK3, 3)
    o += rr(X(1.6), y - 18, X(2.2) - X(1.6), 36, 18, GOLD)
    for v in (0, 0.5, 1, 1.5, 2, 2.5):
        o += ln(X(v), y + 30, X(v), y + 44, INK3, 4) + tx(X(v), y + 86, f"{v:g}".replace(".", ","), 34, INK2, 800)
    o += ln(X(0.83), y - 38, X(0.83), y + 18, INK, 6) + ci(X(0.83), y - 44, 10, INK)
    o += tx(X(0.83), y - 72, "ZÁKLAD PODĽA EFSA", 30, INK2, 850)
    o += tx((X(1.6) + X(2.2)) / 2, y - 72, "AK CHCEŠ SVALY", 30, GOLD, 850)
    o += tx(x1, y + 136, "g bielkovín na kg váhy denne", 30, INK3, 700, "end")
    return svg("20 60 920 262", o)


# ---------------------------------------------------------------- výpady (11. 12. 2026)
def vypad_bok(chyba=None, color=INK, guide=True):
    """Výpad zboku v spodnej polohe, postava pozerá doprava.
    chyba=None – správne (dlhší krok, obe kolená ~90°, celé predné chodidlo na zemi),
    'kratky' – príliš krátky krok: predná päta hore, koleno ďaleko vpredu."""
    fy = 540
    o = ln(142, fy + 4, 522, fy + 4, INK3, 4)
    if chyba == "kratky":
        hip = (300, 404)
        fk = (446, 404)                                # predné koleno
        fa = (402, fy - 60)                            # predný členok (päta hore)
        fheel, ftoe = (392, fy - 48), (470, fy - 4)
        bk = (262, 500)                                # zadné koleno (nedôjde dole)
        ba, btoe = (214, fy - 30), (190, fy - 4)
    else:
        hip = (300, 388)
        fk = (424, 398)
        fa = (424, fy - 26)
        fheel, ftoe = (412, fy - 6), (510, fy - 6)
        bk = (288, 490)                                # koleno sa zeme nedotýka (medzera ~35 px)
        ba, btoe = (176, fy - 36), (150, fy - 4)
    sh = (hip[0] + 6, hip[1] - 176)
    head = (sh[0] + 6, sh[1] - 60)
    if guide and chyba is None:                        # dlhý krok – zlatá kóta medzi chodidlami
        o += ln(158, fy + 40, 498, fy + 40, GOLD, 6)
        o += pl([(176, fy + 26), (158, fy + 40), (176, fy + 54)], GOLD, 6)
        o += pl([(480, fy + 26), (498, fy + 40), (480, fy + 54)], GOLD, 6)
    # zadná noha
    o += ln(*hip, *bk, color, 38) + ln(*bk, *ba, color, 30) + ln(*ba, *btoe, color, 20)
    # predná noha
    o += ln(*hip, *fk, color, 38) + ln(*fk, *fa, color, 32)
    o += ln(*fheel, *ftoe, color, 22) + ln(*fa, fheel[0] + 6, fheel[1] - 4, color, 22)
    if chyba == "kratky":                              # medzera pod pätou + šípka hore
        hx = fheel[0] - 2
        o += ln(hx, fy - 4, hx, fheel[1] + 20, INK2, 6)
        o += pl([(hx - 13, fheel[1] + 34), (hx, fheel[1] + 18), (hx + 13, fheel[1] + 34)], INK2, 6)
    # trup, ruky v bok, hlava
    o += ln(*hip, *sh, color, 52)
    el = (sh[0] - 40, sh[1] + 90)
    o += pl([(sh[0], sh[1] + 14), el, (hip[0] + 4, hip[1] - 20)], color, 24)
    o += ci(*head, 37, color)
    return svg("128 112 408 488", o)


def vypad_predu(koleno_dnu=False, color=INK, tricko=GOLD, guide=True, mood="smile"):
    """Výpad spredu: predná noha (vľavo na obrázku) ohnutá, zadné koleno nízko pri zemi.
    koleno_dnu=True – predné koleno padá dovnútra."""
    fy, cx = 540, 300
    o = ln(80, fy + 4, 520, fy + 4, INK3, 4)
    shoe = GOLD if color == INK else color
    # zadná noha (vpravo): stehno dole ku kolenu tesne nad zemou, lýtko a chodidlo sú vzadu (skryté za kolenom)
    o += rr(338, fy - 50, 40, 20, 9, INK3)                  # špička zadnej nohy vzadu
    o += ln(336, 384, 348, fy - 34, color, 40) + ci(348, fy - 30, 22, color)
    # predná noha (vľavo)
    hipf, ankf = (262, 384), (220, fy - 30)
    kn = (268, 440) if koleno_dnu else (214, 438)
    o += ln(*hipf, *kn, color, 40) + ln(*kn, *ankf, color, 34)
    o += rr(ankf[0] - 40, fy - 20, 68, 24, 12, shoe)      # topánka celou plochou na zemi
    if guide and not koleno_dnu:                      # koleno v smere špičky
        o += ln(kn[0] - 2, kn[1] - 44, ankf[0] - 10, fy - 2, GOLD, 7, "2 14")
    if koleno_dnu and guide:                          # šípka dovnútra pri kolene
        x0 = kn[0] - 66
        o += pl([(x0 - 14, kn[1] - 18), (x0, kn[1]), (x0 - 14, kn[1] + 18)], INK2, 6)
        o += ln(x0 - 40, kn[1], x0 - 2, kn[1], INK2, 6)
    o += rr(cx - 56, 246, 112, 150, 36, tricko)
    o += pl([(cx - 50, 270), (cx - 66, 330), (cx - 30, 368)], color, 22)
    o += pl([(cx + 50, 270), (cx + 66, 330), (cx + 30, 368)], color, 22)
    o += ci(cx, 194, 42, color) + face(cx, 194, 42, mood)
    return svg("110 130 380 430", o)


def vypad_titul():
    inner = vypad_predu(koleno_dnu=True, mood="flat")
    inner = inner[inner.index(">") + 1:-6]
    return svg("110 125 440 440", inner + badge_x(480, 190, 46))


def _stopa(cx, cy, c, s=.62, strana="P"):
    """Odtlačok bosého chodidla zhora (prsty hore): 5 prstov, palec na vnútornej strane.
    strana = "P" pravá (palec vľavo), "L" ľavá (palec vpravo)."""
    k = 1 if strana == "P" else -1
    X, Y = lambda v: f"{cx + k * v * s:.1f}", lambda v: f"{cy + v * s:.1f}"
    body = ((-27, -38), (-30, -72, 36, -72, 35, -30), (33, 8, 22, 28, 22, 60), (22, 96, -22, 96, -20, 60), (-18, 34, -8, 14, -27, -38))
    d = f"M{X(body[0][0])},{Y(body[0][1])} " + " ".join(
        "C" + " ".join(f"{X(q[i])},{Y(q[i + 1])}" for i in (0, 2, 4)) for q in body[1:]) + " Z"
    o = f'<path d="{d}" fill="{c}"/>'
    for dx, dy, r in ((-19, -83, 14), (6, -91, 9.5), (23, -85, 8.5), (36, -73, 7.5), (45, -57, 6.5)):
        o += ci(cx + k * dx * s, cy + dy * s, r * s, c)
    return o


def stopy(spravne=True):
    """Pohľad zhora na chodidlá vo výpade: na jednej čiare (zle) alebo na šírku bokov (dobre)."""
    c = INK if spravne else DIM
    o = ""
    # chodidlo ~117 px (asi 26 cm): krok medzi stredmi chodidiel ~3 dĺžky chodidla, rozostup ~šírka bokov
    if spravne:
        for x in (143, 257):
            o += ln(x, 14, x, 566, GOLD, 6, "4 16")
        o += _stopa(143, 110, c, strana="L") + _stopa(257, 468, c, strana="P")
    else:
        o += ln(200, 14, 200, 566, INK3, 6, "4 16")
        o += _stopa(200, 110, c, strana="L") + _stopa(200, 468, c, strana="P")
    return svg("60 0 280 580", o)


# ---------------------------------------------------------------- mýtus rysovanie (11. 12. 2026)
def cinka_bok(cx, cy, s=1.0, c=GOLD, kotuc=1.0):
    """Jednoručka zboku; kotuc = veľkosť kotúčov (1 = ťažká)."""
    h, w = 120 * s * kotuc, 34 * s
    o = ln(cx - 120 * s, cy, cx + 120 * s, cy, INK, 16 * s)
    for k in (-1, 1):
        o += rr(cx + k * 78 * s - w / 2, cy - h / 2, w, h, 10 * s, c)
        if kotuc > .7:
            o += rr(cx + k * 112 * s - w * .35, cy - h * .35, w * .7, h * .7, 8 * s, c)
    return o


def vahy_opakovania():
    """Ľahká činka × veľa opakovaní vs. ťažká činka × málo opakovaní."""
    o = cinka_bok(170, 160, .8, SIVA, .55) + tx(170, 300, "ĽAHKÁ", 44, INK2, 900) + tx(170, 360, "veľa opakovaní", 36, INK2, 700)
    o += cinka_bok(630, 160, .8, GOLD, 1.0) + tx(630, 300, "ŤAŽKÁ", 44, GOLD, 900) + tx(630, 360, "málo opakovaní", 36, INK2, 700)
    o += tx(400, 190, "?", 130, INK, 900)
    return svg("0 40 800 340", o)


def ruka_sval(c=INK):
    """Zatnutý biceps (silueta ruky)."""
    o = (f'<path d="M60,330 L250,330 C300,330 330,300 336,250 L352,140 C356,110 340,92 316,96 '
         f'C296,100 286,118 284,140 L276,210 C250,170 200,160 160,190 C130,212 110,250 60,262 Z" fill="{c}"/>')
    o += (f'<path d="M300,96 C300,70 322,52 346,58 C372,64 384,90 376,114 C368,132 350,140 334,134 Z" fill="{c}"/>')
    o += f'<path d="M168,236 C196,214 232,214 256,236" stroke="{BG}" stroke-width="8" fill="none" stroke-linecap="round" opacity=".6"/>'
    return o


def rovnako():
    """Ľahká aj ťažká činka → rovnaký sval."""
    o = cinka_bok(110, 110, .55, INK2, .55) + cinka_bok(110, 290, .55, GOLD, 1.0)
    o += tx(300, 230, "=", 120, GOLD, 900)
    o += f'<g transform="translate(390 20) scale(.95)">{ruka_sval(INK)}</g>'
    return svg("0 0 760 360", o)


def _pruhy(nadpis, lahka, tazka, maxi):
    """Dva vodorovné pruhy s percentami (ľahšia / ťažšia váha). maxi = hodnota, ktorá vyplní celú šírku pruhu."""
    o = tx(0, 40, nadpis, 40, INK2, 850, "start", ls=.04)
    for i, (t, v, hl) in enumerate((("ĽAHŠIA VÁHA", lahka, False), ("ŤAŽŠIA VÁHA", tazka, True))):
        y = 72 + i * 106
        o += tx(0, y + 58, t, 42, GOLD if hl else INK, 900, "start")
        sirka = 440 * v / maxi
        o += rr(290, y, sirka, 84, 16, GOLD if hl else INK2)
        o += tx(290 + sirka + 22, y + 60, f"+{v} %", 54, GOLD if hl else INK, 900, "start", stretch=70)
    return o


def sila_graf():
    """Nárast maximálnej sily (1RM): ľahšia 28 %, ťažšia 35 % – metaanalýza 21 štúdií, Schoenfeld a kol. 2017."""
    return svg("0 0 912 280", _pruhy("NÁRAST MAXIMÁLNEJ SILY", 28, 35, 35))


# ---------------------------------------------------------------- voda (11. 12. 2026)
def flasa(cx, base, s=1.0, c=VODA, level=.65, vrch=GOLD):
    """Fľaša na vodu s hladinou (c = farba vody, vrch = farba uzáveru)."""
    w, h = 150 * s, 330 * s
    x, y = cx - w / 2, base - h
    o = rr(cx - 34 * s, y - 48 * s, 68 * s, 46 * s, 10 * s, vrch)
    o += rr(x, y, w, h, 40 * s, CARD2)
    lh = (h - 20 * s) * level
    o += f'<clipPath id="fl{int(cx)}"><rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{40*s:.1f}"/></clipPath>'
    o += f'<rect x="{x:.1f}" y="{base - lh:.1f}" width="{w:.1f}" height="{lh:.1f}" fill="{c}" clip-path="url(#fl{int(cx)})"/>'
    o += rr(x, y, w, h, 40 * s, "none", INK, 7 * s)
    for i in range(1, 4):
        yy = y + h * i / 4
        o += ln(x + w - 36 * s, yy, x + w - 12 * s, yy, INK if i == 1 else CARD, 5 * s)
    return o


def kvapka(cx, cy, s=1.0, c=GOLD, fill=True):
    d = (f'M{cx:.1f},{cy - 60*s:.1f} C{cx + 10*s:.1f},{cy - 30*s:.1f} {cx + 42*s:.1f},{cy - 4*s:.1f} {cx + 42*s:.1f},{cy + 22*s:.1f} '
         f'C{cx + 42*s:.1f},{cy + 46*s:.1f} {cx + 22*s:.1f},{cy + 64*s:.1f} {cx:.1f},{cy + 64*s:.1f} '
         f'C{cx - 22*s:.1f},{cy + 64*s:.1f} {cx - 42*s:.1f},{cy + 46*s:.1f} {cx - 42*s:.1f},{cy + 22*s:.1f} '
         f'C{cx - 42*s:.1f},{cy - 4*s:.1f} {cx - 10*s:.1f},{cy - 30*s:.1f} {cx:.1f},{cy - 60*s:.1f} Z')
    return f'<path d="{d}" fill="{c if fill else "none"}" stroke="{c}" stroke-width="{8*s:.1f}" stroke-linejoin="round"/>'


def voda_titul():
    """Fľaša a pohár s vodou (voda modrá, pohár hore širší, hladina až po dno)."""
    o = ln(40, 474, 760, 474, INK3, 4)
    o += flasa(290, 470, 1.15, VODA, .7)
    o += '<clipPath id="poh"><path d="M466,296 L634,296 L612,470 L488,470 Z"/></clipPath>'
    o += f'<path d="M466,296 L634,296 L612,470 L488,470 Z" fill="{CARD2}"/>'
    o += f'<rect x="450" y="352" width="200" height="130" fill="{VODA}" clip-path="url(#poh)"/>'
    o += f'<path d="M466,296 L488,470 L612,470 L634,296" fill="none" stroke="{INK}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>'
    o += kvapka(550, 160, .95, VODA) + kvapka(670, 220, .55, VODA) + kvapka(128, 230, .6, VODA)
    return svg("60 20 680 462", o)


def moc_skala():
    """Orientačná škála farby moču: svetlá = OK, tmavá = pi viac."""
    cols = ["#fbf6d6", "#f6ec9c", "#efd96a", "#e3bc3e", "#d3a024"]   # najtmavšia = tmavožltá, nie hnedá
    o = ""
    for i, c in enumerate(cols):
        o += rr(20 + i * 168, 40, 150, 150, 26, c)
    o += pl([(20 + 168 + 30, 230), (20 + 2 * 168 + 150 - 30, 230)], GOLD, 7)    # len 2. a 3. štvorec: úplne číry moč môže znamenať aj priveľa vody (18. 12.)
    o += tx(20 + 168 + (168 + 150) / 2, 290, "V PORIADKU", 36, GOLD, 900)
    o += pl([(20 + 3 * 168 + 40, 230), (20 + 4 * 168 + 110, 230)], INK2, 7)
    o += tx(20 + 3 * 168 + 159, 290, "PI VIAC", 36, INK2, 900)
    return svg("0 20 880 290", o)


# ---------------------------------------------------------------- rozcvička (11. 12. 2026)
def ikona3(nazov, c=GOLD, w=10):
    o = ""
    if nazov == "bicykel":                       # stacionárny bicykel v posilňovni
        o += ln(34, 184, 166, 184, c, w) + ln(58, 184, 58, 150, c, w)                       # podstavec
        o += ci(58, 128, 36, "none", c, w) + ci(58, 128, 8, c)                               # zotrvačník
        o += ln(140, 184, 128, 84, c, w) + ln(58, 128, 133, 128, c, w)                       # rám
        o += ln(106, 76, 148, 76, c, w * 1.5)                                                # sedadlo
        o += ln(58, 128, 48, 52, c, w) + pl([(48, 52), (78, 46)], c, w) + rr(30, 26, 26, 20, 5, c)   # riadidlá a displej
        o += ln(100, 128, 112, 154, c, w * .8) + ln(102, 157, 124, 157, c, w * .9)           # kľuka s pedálom
    elif nazov == "kruzenie":                    # upažené ruky, kruhové šípky okolo dlaní
        o += ci(100, 34, 19, c) + ln(100, 62, 100, 122, c, w * 1.7)
        o += ln(100, 124, 80, 182, c, w * 1.15) + ln(100, 124, 120, 182, c, w * 1.15)
        o += ln(100, 70, 40, 78, c, w) + ln(100, 70, 160, 78, c, w)
        o += kruh_sipka(42, 78, 31, 70, 296, c, w * .65, hrot=2.7) + kruh_sipka(158, 78, 31, 110, -116, c, w * .65, hrot=2.7)
    elif nazov == "stopky":
        o += ci(100, 112, 66, "none", c, w) + rr(84, 22, 32, 18, 5, c) + ln(100, 40, 100, 46, c, w)
        o += ln(100, 112, 100, 72, c, w) + ln(150, 56, 160, 46, c, w)
        o += tx(100, 140, "60 s", 30, c, 900)
    elif nazov == "natahovanie":
        o += ln(20, 175, 184, 175, c, w * .6)
        o += ln(46, 160, 152, 162, c, w * 1.6) + ln(156, 160, 162, 128, c, w * 1.3)          # nohy a chodidlá
        o += ln(48, 154, 84, 92, c, w * 1.8)                                                 # trup v predklone
        o += pl([(86, 96), (122, 122), (152, 128)], c, w)                                    # ruky k špičkám
        o += ci(106, 66, 19, c)
    return svg("0 0 200 200", o)


def rozcvicka_titul():
    """Postavička krúži rukami, okolo nej pohybové oblúky; vedľa bicykel."""
    o = ln(40, 520, 780, 520, INK3, 4)
    o += panak(300, 520, 1.05, GOLD, "smile", 0, "hore")
    for k in (-1, 1):                            # krúženie rukami – šípka okolo každej dlane
        hx, hy = 300 + k * 84, 206
        o += kruh_sipka(hx, hy, 54, *((95, -118) if k > 0 else (85, 298)), GOLD, 8, hrot=2.8)
    b = ikona3("bicykel", SIVA, 9)
    o += f'<svg x="480" y="208" width="330" height="330" viewBox="0 0 200 200">{b[b.index(">")+1:-6]}</svg>'
    return svg("120 70 660 470", o)


def sery_rozcvicka():
    """Rozcvičovacie série: ľahká → stredná → pracovná váha."""
    base = 430
    o = ln(40, base, 640, base, INK3, 4)
    for i, (k, lbl, hl) in enumerate(((.45, "ĽAHKO", False), (.7, "STREDNE", False), (1.0, "TRÉNING", True))):
        x = 120 + i * 210
        o += cinka_bok(x, base - 90, .62, GOLD if hl else SIVA, k)
        o += tx(x, base + 56, lbl, 34, GOLD if hl else INK2, 900)
    o += f'<path d="M150,250 Q330,150 520,230" stroke="{GOLD}" stroke-width="7" fill="none" stroke-dasharray="4 16" stroke-linecap="round"/>'
    o += pl([(500, 206), (522, 232), (490, 240)], GOLD, 7)
    return svg("20 130 640 360", o)


# ---------------------------------------------------------------- výhovorky (11. 12. 2026)
def vyhovorky_titul():
    """Postavička na gauči s bublinou „Od pondelka!“"""
    o = ln(20, 520, 780, 520, INK3, 4)
    o += rr(160, 380, 380, 110, 30, CARD2, INK3, 4) + rr(140, 340, 60, 160, 26, CARD2, INK3, 4) + rr(500, 340, 60, 160, 26, CARD2, INK3, 4)
    o += rr(190, 330, 320, 70, 26, CARD2, INK3, 4)
    o += panak_sedi(350, 420, 520, .8, GOLD, "smile", .3)
    o += rr(400, 70, 370, 120, 34, CARD2, GOLD, 4)
    o += f'<path d="M450,186 L400,232 L486,188 Z" fill="{CARD2}" stroke="{GOLD}" stroke-width="4" stroke-linejoin="round"/>'
    o += rr(446, 178, 44, 14, 2, CARD2)
    o += tx(585, 145, "OD PONDELKA!", 42, GOLD, 900)
    o += ikona_inner_cinka(668, 456)
    return svg("120 50 670 480", o)


def ikona_inner_cinka(cx, base):
    """Jednoručka odložená na zemi (nepoužívaná). Spodok kotúčov = base + 64."""
    return (rr(cx - 60, base + 27, 120, 12, 6, DIM) + rr(cx - 78, base, 28, 64, 8, DIM) + rr(cx + 50, base, 28, 64, 8, DIM))


def domov():
    """Domček – cvičenie doma."""
    c = GOLD
    o = pl([(30, 100), (100, 36), (170, 100)], c, 10) + rr(50, 94, 100, 84, 8, "none", c, 10) + rr(86, 124, 28, 54, 4, c)
    return svg("0 0 200 200", o)


def svaly_graf():
    """Nárast svalov: ľahšia 7 %, ťažšia 8 % (rozdiel nevýznamný) – metaanalýza 21 štúdií, Schoenfeld a kol. 2017."""
    return svg("0 0 912 280", _pruhy("NÁRAST SVALOV", 7, 8, 8))


# ---------------------------------------------------------------- nové príspevky 18. 12. 2026
def kroky_titul():
    """Stopy idúce šikmo hore – chôdza (pravá, ľavá, …), posledná zlatá."""
    o = ""
    pts = [(150, 520, "L"), (250, 470, "P"), (330, 380, "L"), (430, 330, "P"), (510, 240, "L"), (610, 190, "P")]
    for i, (x, y, s) in enumerate(pts):
        o += f'<g transform="rotate(38 {x} {y})">' + _stopa(x, y, GOLD if i == len(pts) - 1 else INK2, .55, s) + '</g>'
    return svg("70 100 640 500", o)


def svalovica_titul():
    """Zatnutý biceps a zlaté čiarky bolesti nad bicepsom – „svalovica“."""
    o = ruka_sval(INK)
    for x1, y1, x2, y2 in ((150, 160, 118, 128), (200, 148, 192, 100), (250, 160, 268, 116)):
        o += ln(x1, y1, x2, y2, GOLD, 12)
    return svg("40 50 370 300", o)


# ---------------------------------------------------------------- nové príspevky 25. 12. 2026
def vlaknina_titul():
    """Klas, jablko a miska fazule vedľa seba – zdroje vlákniny."""
    vloz = lambda n, x, c: f'<svg x="{x}" y="0" width="240" height="240" viewBox="0 0 200 200">{ikona2(n, c)[ikona2(n, c).index(">") + 1:-6]}</svg>'
    return svg("0 -10 800 260", vloz("klas", 0, INK2) + vloz("jablko", 280, GOLD) + vloz("fazula", 560, INK2))


def pauza_titul():
    """Darček (sviatky) → šípka → jednoručka (späť do tréningu)."""
    d = ikona2("darcek", INK2)
    o = f'<svg x="0" y="20" width="220" height="220" viewBox="0 0 200 200">{d[d.index(">") + 1:-6]}</svg>'
    o += ln(250, 130, 430, 130, GOLD, 8, "2 22") + pl([(436, 106), (464, 130), (436, 154)], GOLD, 10)
    o += cinka_bok(640, 130, 1.1, GOLD)
    return svg("0 0 800 260", o)
