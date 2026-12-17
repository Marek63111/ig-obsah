"""Kontrola zalomenia textu na hotových snímkach: predložka na konci riadka, osamotené slovo na poslednom riadku.

Použitie: python3 kontrola_riadkov.py [prefix ...]      (bez argumentov skontroluje všetky príspevky v gen.POSTS)
Meria sa skutočné vykreslenie (Chrome + písmo Archivo), nie odhad.
"""
import os, re, sys, tempfile
from playwright.sync_api import sync_playwright
import gen

JS = """() => { const out=[]; const w=document.createTreeWalker(document.querySelector('.main'),NodeFilter.SHOW_TEXT);
 const bl=new Map(); let n;
 while(n=w.nextNode()){ if(n.parentElement.closest('svg')) continue; let b=n.parentElement;
   while(b && getComputedStyle(b).display==='inline') b=b.parentElement;
   const r=document.createRange();
   for(const m of n.textContent.matchAll(/[^\\s\\u00a0]+/g)){ r.setStart(n,m.index); r.setEnd(n,m.index+m[0].length);
     const q=r.getClientRects()[0]; if(!q) continue; if(!bl.has(b)) bl.set(b,[]); bl.get(b).push([Math.round(q.bottom),m[0]]); } }
 for(const [b,a] of bl){ const L=[]; for(const [y,t] of a){ const k=L.find(l=>Math.abs(l.y-y)<12); if(k) k.t.push(t); else L.push({y:y,t:[t]}); }
   out.push(L.map(l=>l.t.join(' '))); } return out; }"""


def main(names):
    nalezy = 0
    with sync_playwright() as p, tempfile.TemporaryDirectory() as tmp:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for name in names:
            for i, s in enumerate(gen.POSTS[name]()["slides"], 1):
                f = os.path.join(tmp, "s.html")
                open(f, "w", encoding="utf-8").write(gen.page(gen.THEMES["zlata"], s["inner"], count="01 / 06"))
                pg.goto("file://" + f)
                pg.evaluate("document.fonts.ready")
                pg.wait_for_timeout(80)
                for riadky in pg.evaluate(JS):
                    if len(riadky) < 2:
                        continue
                    for l in riadky[:-1]:
                        if re.search(r"(^|\s)(v|s|k|z|o|u|a|i|na|do|za|po|od|zo|so|ku)$", l, re.I):
                            print("PREDLOŽKA", name, i, repr(l)); nalezy += 1
                        if re.search(r"\d\S*\s*–$", l):
                            print("ROZSAH", name, i, repr(l)); nalezy += 1
                    if len(riadky[-1].split()) == 1 and len(" ".join(riadky).split()) > 4:
                        print("SIROTA", name, i, riadky[-2:]); nalezy += 1
        b.close()
    print("nálezy:", nalezy)


if __name__ == "__main__":
    main(sys.argv[1:] or list(gen.POSTS))
