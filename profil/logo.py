"""Profilovka pre trenujsrozumom (predtým marek63111): 1080x1080, dôležité je stredné kolo (Instagram orezáva do kruhu)."""
from playwright.sync_api import sync_playwright

ACC = "#b8f34a"
BG = "#0f1115"

# Varianta A: jednoručka s šípkou nahor (rast, "za lepším ja")
A = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080" width="1080" height="1080">
  <rect width="1080" height="1080" fill="{BG}"/>
  <circle cx="540" cy="540" r="430" fill="none" stroke="{ACC}" stroke-width="22"/>
  <g transform="translate(540 600) rotate(-35)">
    <rect x="-210" y="-22" width="420" height="44" rx="14" fill="#f2f2f2"/>
    <rect x="-250" y="-120" width="62" height="240" rx="20" fill="#f2f2f2"/>
    <rect x="-305" y="-88" width="50" height="176" rx="18" fill="#f2f2f2"/>
    <rect x="188" y="-120" width="62" height="240" rx="20" fill="#f2f2f2"/>
    <rect x="255" y="-88" width="50" height="176" rx="18" fill="#f2f2f2"/>
  </g>
  <path d="M700 250 L835 250 L835 385" fill="none" stroke="{ACC}" stroke-width="46" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M600 485 L825 260" stroke="{ACC}" stroke-width="46" stroke-linecap="round"/>
</svg>"""

# Varianta B: výrazná limetková šípka nahor v tmavom kruhu, pod ňou drobný nápis
B = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080" width="1080" height="1080">
  <rect width="1080" height="1080" fill="{BG}"/>
  <circle cx="540" cy="540" r="430" fill="{ACC}"/>
  <g transform="translate(540 560) rotate(-35)">
    <rect x="-230" y="-26" width="460" height="52" rx="16" fill="{BG}"/>
    <rect x="-275" y="-135" width="70" height="270" rx="22" fill="{BG}"/>
    <rect x="-338" y="-98" width="56" height="196" rx="20" fill="{BG}"/>
    <rect x="205" y="-135" width="70" height="270" rx="22" fill="{BG}"/>
    <rect x="282" y="-98" width="56" height="196" rx="20" fill="{BG}"/>
  </g>
</svg>"""

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": 1080, "height": 1080})
    for name, svg in (("A", A), ("B", B)):
        pg.set_content(f"<html><body style='margin:0'>{svg}</body></html>")
        pg.screenshot(path=f"/home/claude/profil/logo-{name}.png")
    b.close()
print("ok")
