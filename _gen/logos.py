"""Logos de las entidades del registro (David, 02/01/2027).

Uso:  python3 _gen/logos.py id=dominio.oficial [id=dominio ...]
Descarga el icono de la web OFICIAL de la entidad y lo guarda en logos.json. Se sirve desde el propio sitio
para que nadie de fuera sepa quien lee. Solo cuando la entidad y el dominio son inequivocos: un logo ajeno en la
ficha de un incidente acusa a quien no es. Casos sin nombre, campanas y fichas de varias entidades van sin logo
y la pagina pone la inicial. Despues hay que MIRAR cada icono que se anada (queda una copia en /tmp/logo-ID.png).
"""
import base64, io, json, os, subprocess, sys
from PIL import Image

RUTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "logos.json")


def icono(dom):
    mejor = None
    for h in (dom, "www." + dom):
        for u in ("https://t1.gstatic.com/faviconV2?client=SOCIAL&type=FAVICON&fallback_opts=TYPE,SIZE,URL&size=128&url=https://" + h,
                  "https://icons.duckduckgo.com/ip3/%s.ico" % h):
            r = subprocess.run(["curl", "-sL", "-m", "20", "-w", "\n%{http_code}", u], capture_output=True).stdout
            b, _, c = r.rpartition(b"\n")
            if c != b"200":
                continue
            try:
                im = Image.open(io.BytesIO(b)).convert("RGBA")
            except Exception:
                continue
            if mejor is None or im.width > mejor.width:
                mejor = im
        if mejor and mejor.width >= 48:
            break
    return mejor


if __name__ == "__main__":
    d = json.load(open(RUTA, encoding="utf-8"))
    for a in sys.argv[1:]:
        k, dom = a.split("=", 1)
        im = icono(dom) if dom not in d["l"] else None
        if dom not in d["l"] and im is None:
            print(k, dom, "SIN ICONO")
            continue
        if im:
            bb = im.getbbox()
            im = im.crop(bb) if bb else im
            im.thumbnail((72, 72), Image.LANCZOS)
            im.save("/tmp/logo-%s.png" % k)
            b = io.BytesIO()
            im.save(b, "WEBP", quality=82, method=6)
            d["l"][dom] = "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()
        d["i"][k] = dom
        print(k, dom, "ok")
    json.dump(d, open(RUTA, "w", encoding="utf-8"), separators=(",", ":"), ensure_ascii=False)
