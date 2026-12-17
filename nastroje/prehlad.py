"""PDF prehľad nasledujúcich príspevkov pre Mareka: 1 strana = 1 príspevok (termíny, snímky, popisok).

Použitie: python3 prehlad.py VYSTUP.pdf ../kontrola/PRIECINOK-popisky.py ../PRIECINOK plan.tsv
plan.tsv: na riadok  meno<TAB>nadpis<TAB>kedy na Instagrame<TAB>kedy na TikToku   (termíny slovami, napr. „piatok 18. 12. o 19:04“)
Poslať cez SendUserFile, názov súboru bez diakritiky a zvláštnych znakov.
"""
import base64, glob, html, io, os, runpy, sys, tempfile
from PIL import Image
from playwright.sync_api import sync_playwright
import gen

FF = "".join("@font-face{font-family:Archivo;src:url(file://%s/archivo-%s-wdth-normal.woff2) format('woff2');font-weight:100 900;"
             "font-stretch:62%% 125%%;unicode-range:%s}" % (gen.FONTS, a, u) for a, u in (("latin-ext", gen.LATIN_EXT), ("latin", gen.LATIN)))
CSS = FF + """@page{size:1080px 1420px;margin:0}*{box-sizing:border-box}body{margin:0;background:#0d0d0b;color:#f3efe4;font-family:Archivo,sans-serif}
.s{width:1080px;height:1420px;padding:46px 44px;page-break-after:always}.s:last-child{page-break-after:auto}
h1{font-size:50px;margin:0 0 14px;color:#f2c14e}.t{font-size:27px;line-height:1.45;color:#d9d5ca}.t b{color:#fff}
.g{display:grid;gap:14px;margin-top:26px}.g img{width:100%;border-radius:10px;display:block}
.p{margin-top:24px;font-size:24px;line-height:1.45;color:#cfcbc0;border-left:5px solid #f2c14e;padding-left:20px;white-space:pre-line}"""


def obr(f):
    b = io.BytesIO()
    Image.open(f).convert("RGB").resize((620, 775), Image.LANCZOS).save(b, "JPEG", quality=84)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


def main(out, popisky, folder, plan):
    m = runpy.run_path(popisky)
    h = "<meta charset='utf-8'><style>" + CSS + "</style>"
    for r in open(plan, encoding="utf-8").read().strip().split("\n"):
        n, meno, ig, tt = r.split("\t")
        fs = sorted(glob.glob(os.path.join(folder, n + "-*.jpg")))
        cap = m["IG"].get(n) or m["TT"][n][1]
        h += (f"<div class='s'><h1>{html.escape(meno)}</h1><div class='t'><b>Instagram:</b> {ig}<br><b>TikTok:</b> {tt}</div>"
              f"<div class='g' style='grid-template-columns:repeat({4 if len(fs) > 6 else 3},1fr)'>"
              + "".join(f"<img src='{obr(f)}'>" for f in fs) + f"</div><div class='p'>{html.escape(cap)}</div></div>")
    with sync_playwright() as p, tempfile.TemporaryDirectory() as tmp:
        f = os.path.join(tmp, "p.html")
        open(f, "w", encoding="utf-8").write(h)
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page(viewport={"width": 1080, "height": 1420})
        pg.goto("file://" + f)
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(300)
        pg.pdf(path=out, width="1080px", height="1420px", print_background=True)
        b.close()
    print(out, os.path.getsize(out) // 1024, "kB")


if __name__ == "__main__":
    main(*sys.argv[1:5])
