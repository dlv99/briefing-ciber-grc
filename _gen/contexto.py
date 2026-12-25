# -*- coding: utf-8 -*-
"""Fondo de contexto: los antecedentes verificados de los temas que se repiten.

POR QUE EXISTE (decision de David del 25/12/2026). Pidio mas contexto y mucha mas
investigacion en cada asunto. Investigar el contexto desde cero cada lunes no cabe
en la manana, y ademas se pierde: lo que se averiguo en noviembre sobre un regimen
de sanciones, un expediente o una campana hay que volver a averiguarlo en enero.
Este fichero hace con el contexto lo que banco.json hace con los incidentes: se
ACUMULA. Se investiga una vez a fondo, se guarda con sus fuentes y su fecha, y cada
lunes solo hay que comprobar que sigue siendo verdad.

COMO SE USA EN contenido.py:

    from contexto import ctx
    ("eu", "Sanciones europeas · Ciberataques", True, "Titular...", "...", "...", "...", "...",
     {"viene": ctx("sanciones-ciber-ue") + " <b>Atribución francesa:</b> ..."}),

ctx() devuelve el texto listo para pegar, con sus titulos en negrita, y ABORTA si la
clave no existe, para que un nombre mal escrito no deje un asunto sin antecedentes.
ctx(clave, corto=True) devuelve la version de una sola frase.

REGLAS DEL FONDO:
  1. Cada entrada lleva `rev`, la fecha en que se comprobo por ultima vez EN FUENTE
     PRIMARIA, y `fuentes`, las direcciones que se abrieron. Sin las dos, no entra.
  2. Antes de usar una entrada hay que releerla contra sus fuentes si `rev` tiene mas
     de DIAS_VIGENCIA dias. El generador avisa de las que se usan caducadas.
  3. Lo que cambia se CORRIGE aqui y se sube `rev`. Lo que deja de ser verdad no se
     borra sin mas: se reescribe diciendo que ha cambiado.
  4. Un texto de contexto son DOS O TRES FRASES, cada una con su titulo sustantivo.
     No es el sitio de la noticia de la semana: es lo que el lector necesita saber
     de antes para entenderla.
  5. Las cifras que dependen de una cuenta se calculan en el propio fichero, no se
     escriben a mano.
"""
import datetime as _dt

DIAS_VIGENCIA = 45
USADOS = set()

# ── Regimen europeo de sanciones por ciberataques ─────────────────────────────
# Tandas de inclusiones, contadas sobre el texto consolidado del Reglamento (UE)
# 2019/796 a 16/11/2026 (anexo I, fecha de inclusion de cada entrada) y sobre los
# dos actos del 14/12/2026. (fecha, personas, entidades)
SANCIONES_CIBER_TANDAS = [
    ("2020-07-30", 6, 3),
    ("2020-10-22", 2, 1),
    ("2024-06-24", 6, 0),
    ("2025-01-27", 3, 0),
    ("2026-03-16", 2, 3),
    ("2026-07-13", 8, 4),
    ("2026-11-16", 0, 1),
    ("2026-12-14", 3, 1),
]
SC_PERSONAS = sum(t[1] for t in SANCIONES_CIBER_TANDAS)
SC_ENTIDADES = sum(t[2] for t in SANCIONES_CIBER_TANDAS)
SC_TANDAS = len(SANCIONES_CIBER_TANDAS)
SC_TANDAS_2026 = sum(1 for t in SANCIONES_CIBER_TANDAS if t[0].startswith("2026"))
SC_PERSONAS_2026 = sum(t[1] for t in SANCIONES_CIBER_TANDAS if t[0].startswith("2026"))
SC_ENTIDADES_2026 = sum(t[2] for t in SANCIONES_CIBER_TANDAS if t[0].startswith("2026"))

CTX = {
 "sanciones-ciber-ue": {
  "rev": "2026-12-25",
  "texto": (
   "<b>Régimen europeo de sanciones por ciberataques:</b> la Unión lo creó en mayo de 2019 "
   "para congelar fondos y prohibir la entrada a quien ataque desde fuera a la Unión o a "
   "sus Estados, y lo estrenó el 30 de julio de 2020. "
   f"<b>Tamaño de la lista:</b> <b>{SC_PERSONAS} personas y {SC_ENTIDADES} entidades</b> en "
   f"{SC_TANDAS} tandas, y {SC_PERSONAS_2026} de esas personas y {SC_ENTIDADES_2026} de esas "
   "entidades han entrado en 2026. "
   "<b>Caducidad anual:</b> las medidas tienen fecha de vencimiento y el Consejo las viene "
   "prorrogando cada mayo; la prórroga vigente llega hasta el <b>18 de mayo de 2027</b>."),
  "corto": (
   "<b>Régimen europeo de sanciones por ciberataques:</b> la Unión lo creó en 2019 para "
   "congelar fondos y vetar la entrada a quien la ataque desde fuera, y lo ha usado en "
   f"{SC_TANDAS} tandas desde 2020."),
  "fuentes": [
   "https://publications.europa.eu/resource/celex/32019R0796",
   "https://publications.europa.eu/resource/celex/02019R0796-20261116",
   "https://publications.europa.eu/resource/celex/02019D0797-20261116",
   "https://publications.europa.eu/resource/celex/32026D2747",
   "https://www.consilium.europa.eu/en/press/press-releases/2026/12/14/cyber-attacks-council-lists-four-iranian-individuals-and-entity-over-recent-hacks-against-france-and-the-eu/",
   "https://www.consilium.europa.eu/en/press/press-releases/2026/05/11/cyber-attacks-council-extends-listings-until-may-2027/",
  ],
  "nota": ("Las tandas salen de contar las fechas de inclusion del anexo I consolidado a "
           "16/11/2026: 27 personas y 12 entidades, sin ninguna persona irani. El Consejo dio "
           "esas mismas cifras el 16/11/2026 y 30 y 13 el 14/12/2026. Si hay tanda nueva, se "
           "anade a SANCIONES_CIBER_TANDAS y el texto se recalcula solo."),
 },
}


def ctx(clave, corto=False):
    """Texto de contexto de un tema. Aborta si la clave no existe. Con corto=True
    devuelve la version de una sola frase, para cuando el asunto ya trae otros
    antecedentes y el bloque no debe pasar de tres frases."""
    if clave not in CTX:
        raise SystemExit("contexto.py: no existe el contexto %r. Claves: %s."
                         % (clave, ", ".join(sorted(CTX))))
    e = CTX[clave]
    for k in ("rev", "texto", "fuentes"):
        if not e.get(k):
            raise SystemExit("contexto.py: al contexto %r le falta %r." % (clave, k))
    USADOS.add(clave)
    if corto:
        if not e.get("corto"):
            raise SystemExit("contexto.py: el contexto %r no tiene versión corta." % clave)
        return e["corto"]
    return e["texto"]


def avisos(hoy_iso):
    """Contextos usados en esta edicion cuya revision ha caducado."""
    hoy = _dt.date(*(int(x) for x in hoy_iso.split("-")))
    out = []
    for k in sorted(USADOS):
        rev = _dt.date(*(int(x) for x in CTX[k]["rev"].split("-")))
        d = (hoy - rev).days
        if d > DIAS_VIGENCIA:
            out.append("CONTEXTO: «%s» se revisó por última vez hace %d días (%s). Reléelo contra "
                       "sus fuentes y sube la fecha, o corrígelo." % (k, d, CTX[k]["rev"]))
    return out


if __name__ == "__main__":
    import re as _re
    for k, e in sorted(CTX.items()):
        print("%s  (rev %s, %d fuentes)" % (k, e["rev"], len(e["fuentes"])))
        print("   " + _re.sub(r"<[^>]+>", "", e["texto"]))
