"""Kontrola radu v Bufferi po každej zmene.

Použitie: python3 over_rad.py VYSTUP.json ../kontrola/PRIECINOK-popisky.py
VYSTUP.json = uložená odpoveď nástroja Buffer list_posts (oba kanály, status scheduled).
Vypíše termíny v slovenskom čase a nahlási: príspevok bez pevného času (shareMode nie je customScheduled),
popisok alebo alt text, ktorý nesedí so súborom popiskov, a dva príspevky na jednom kanáli v jeden deň.
"""
import datetime, json, runpy, sys, zoneinfo


def nacitaj(cesta):
    j = json.loads(open(cesta, encoding="utf-8").read())
    if isinstance(j, list) and "edges" in j[0]:  # odpoveď uložená do súboru: [dáta, rateLimit]
        j = j[0]
    elif isinstance(j, list):                     # odpoveď MCP nástroja: [{type: text, text: "..."}]
        j = json.loads(j[0]["text"])
    return [e["node"] for e in j["edges"]]


def main(vystup, popisky):
    m = runpy.run_path(popisky)
    tz = zoneinfo.ZoneInfo("Europe/Bratislava")
    chyb, dni = 0, set()
    for n in sorted(nacitaj(vystup), key=lambda x: x["dueAt"] or ""):
        ig = n["channelService"] == "instagram"
        zdroj = m["IG"] if ig else {k: v[1] for k, v in m["TT"].items()}
        meno = next((k for k, v in zdroj.items() if v == n["text"]), None)
        t = datetime.datetime.fromisoformat(n["dueAt"].replace("Z", "+00:00")).astimezone(tz)
        zle = []
        if n["shareMode"] != "customScheduled":
            zle.append("NEMÁ PEVNÝ ČAS (" + n["shareMode"] + "), môže sa sám posunúť")
        if not meno:
            zle.append("popisok nie je v súbore popiskov: " + n["text"][:50])
        elif ig and [a["image"]["altText"] for a in n["assets"]] != m["ALT"][meno]:
            zle.append("alt texty nesedia")
        if n.get("error"):
            zle.append("chyba v Bufferi: " + str(n["error"]))
        if (n["channelService"], t.date()) in dni:
            zle.append("druhý príspevok na tomto kanáli v ten istý deň")
        dni.add((n["channelService"], t.date()))
        chyb += len(zle)
        print(t.strftime("%d.%m.%Y %H:%M"), f"{n['channelService']:9}", f"{meno or '?':26}", "OK" if not zle else " | ".join(zle))
    print("nálezy:", chyb)


if __name__ == "__main__":
    main(*sys.argv[1:3])
