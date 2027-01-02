# -*- coding: utf-8 -*-
"""Vigilancia de lo pendiente (David, 29/12/2026): «cualquier transposicion pendiente deberia
entrar, cualquiera. Y cualquier actualizacion igual. Al igual que cualquier incidente».

La 019 salio diciendo que Francia no tenia ley cuatro dias despues de publicarse: se habia
cambiado la fecha de «revisada el» sin mirar nada. Este control ABORTA desde la edicion 020 si:
  - un pais que no esta en verde en NIS2, CER o DORA no tiene entrada en PENDIENTES;
  - la comprobacion no es de esta edicion (`rev` a mas de 3 dias), o no dice que se abrio;
  - hay un hito con fecha ya pasada sin resolver.
Cada entrada: (norma, pais): {"rev": fecha en que se ABRIO la fuente, "fuente": lo que se abrio,
"visto": que decia, "hito": proxima fecha conocida o None}. Cambiar `rev` sin abrir la fuente es
exactamente el fallo que esto evita. Si no se alcanza, "visto" empieza por «NO ALCANZADA» y la
nota del mapa lo dice; no se escribe «sin cambios».
"""
import datetime as _dt
DESDE = 20
MARGEN = 3

_FR = "https://www.senat.fr/dossier-legislatif/pjl24-033.html"
PENDIENTES = {
 ("nis2", "FR"): {"rev": "2026-12-29", "fuente": _FR, "visto": "Ley 2026-1234 publicada el 24/12. Faltan decretos y notificación.", "hito": None},
 ("cer", "FR"): {"rev": "2026-12-29", "fuente": _FR, "visto": "Misma ley. Entra en vigor por decreto (art. 4).", "hito": "2027-12-23"},
 ("dora", "FR"): {"rev": "2027-01-02", "fuente": "https://www.senat.fr/leg/tas26-045.html", "visto": "Título III en vigor desde el 24/12 sin régimen de multas de DORA. Falta mirar los poderes generales de sus supervisores.", "hito": None},
 ("nis2", "IE"): {"rev": "2027-01-02", "fuente": "https://www.oireachtas.ie/en/bills/bill/2026/120/", "visto": "Abre con normalidad; el 29/12 no se logró y no se anotó por qué. Primera fase terminada el 11/12; la segunda, sin terminar. Ficha actualizada el 17/12.", "hito": None},
 ("cer", "BG"): {"rev": "2026-12-29", "fuente": "https://www.gov.bg/bg/prestsentar/zasedaniya-na-ms/dneven-red-na-zasedanie-na-ministerskiya-savet-na-23-12-2026-g", "visto": "Proyecto aprobado por el Consejo de Ministros el 23/12, punto 49. Pasa a la Asamblea.", "hito": None},
 ("nis2", "ES"): {"rev": "2026-12-28", "fuente": "BOE y Congreso, comprobado en la edición 019", "visto": "Sin proyecto. Cortes constituidas el 23/12, Gobierno en funciones.", "hito": None},
 ("cer", "ES"): {"rev": "2026-12-28", "fuente": "BOE y Congreso, comprobado en la edición 019", "visto": "121/000088 caducado.", "hito": None},
 ("dora", "ES"): {"rev": "2027-01-02", "fuente": "ficha del Congreso 121/000105 y BOCG A 106-1", "visto": "Proyecto caducado el 06/10/2026. Multas de DORA vigentes: ley 6/2023 (arts. 308 y 324, CNMV) y RDL 8/2023 (art. 4, pagos). Bancos, cláusula general de la 10/2014 (art. 92.f). INFR(2026)2141 en emplazamiento.", "hito": None},
 ("dora", "LV"): {"rev": "2026-11-09", "fuente": "paquetes de infracción de la Comisión", "visto": "En fase de emplazamiento, INFR(2026)2144.", "hito": None},
}


def revisa(num, fecha_iso, mapa):
    hoy = _dt.date.fromisoformat(fecha_iso)
    mal = []
    for n in ("nis2", "cer", "dora"):
        for p, x in mapa[n].items():
            if x[0] == "completa":
                continue
            e, q = PENDIENTES.get((n, p)), "%s %s" % (n.upper(), p)
            if not e:
                mal.append("%s no está en verde y nadie lo vigila: falta su entrada." % q); continue
            if not (e.get("fuente") and e.get("visto")):
                mal.append("%s: falta qué fuente se abrió y qué decía." % q)
            if (hoy - _dt.date.fromisoformat(e["rev"])).days > MARGEN:
                mal.append("%s: última comprobación real el %s. Abre su expediente." % (q, e["rev"]))
            if e.get("hito") and _dt.date.fromisoformat(e["hito"]) <= hoy:
                mal.append("%s: el hito del %s ya ha pasado. Mira qué ocurrió y actualiza el mapa." % (q, e["hito"]))
    if mal:
        t = "VIGILANCIA: %d pendientes sin comprobar.\n  - %s\n  Se corrige vigilancia.py y mapa.py, después de abrir la fuente." % (len(mal), "\n  - ".join(mal))
        if num >= DESDE:
            raise SystemExit(t)
        print(t)
    return mal
