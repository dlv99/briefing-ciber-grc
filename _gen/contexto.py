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

# ── Transposicion espanola de NIS2 y de entidades criticas ────────────────────
# Fechas ancla verificadas y cuantias exactas viven en contador.py: aqui va solo
# el relato de antecedentes que se repite cada lunes. Las cifras de dinero NO se
# escriben aqui, se importan de alli en el propio asunto.
TR_FIN_PLAZO = "2024-10-17"          # vencimiento de las dos directivas
TR_HITOS = [
    ("2024-10-17", "vence el plazo de transposicion de NIS2 y de entidades criticas"),
    ("2024-11-27", "carta de emplazamiento de la Comision a Espana por NIS2"),
    ("2025-01-14", "el Consejo de Ministros aprueba el anteproyecto en primera vuelta"),
    ("2025-05-07", "dictamen motivado de la Comision por NIS2"),
    ("2026-06-08", "la Comision interpone el recurso de entidades criticas, asunto C-616/26"),
    ("2026-10-01", "la Comision interpone el recurso de NIS2, asunto C-1080/26"),
    ("2026-10-06", "el Real Decreto 806/2026 disuelve las Cortes y caduca el 121/000088"),
    ("2026-12-23", "se constituyen las Camaras de la XVI Legislatura"),
]
TR_HITOS_N = len(TR_HITOS)

CTX["transposicion-es"] = {
 "rev": "2026-12-28",
 "texto": (
  "<b>Plazo vencido desde 2024:</b> el <b>17 de octubre de 2024</b> venció el plazo para transponer NIS2 y "
  "la directiva de entidades críticas, y España sigue sin ley de ninguna de las dos. "
  "<b>Dos asuntos en Luxemburgo:</b> la Comisión la demandó por entidades críticas el <b>8 de junio de 2026</b> "
  "(asunto C-616/26) y por NIS2 el <b>1 de octubre de 2026</b> (asunto C-1080/26), los dos con petición de "
  "tanto alzado diario y de multa coercitiva. "
  "<b>Vía ordinaria cerrada:</b> el anteproyecto se aprobó en primera vuelta el <b>14 de enero de 2025</b> y "
  "nunca llegó a las Cortes, y el Real Decreto 806/2026 disolvió las Cámaras el <b>6 de octubre de 2026</b>."),
 "corto": (
  "<b>Plazo vencido desde 2024:</b> el <b>17 de octubre de 2024</b> venció la transposición de NIS2 y de "
  "entidades críticas, España sigue sin ley de ninguna de las dos y tiene dos asuntos abiertos en Luxemburgo."),
 "fuentes": [
  "https://publications.europa.eu/resource/celex/32022L2555",
  "https://publications.europa.eu/resource/celex/32022L2557",
  "https://publications.europa.eu/resource/celex/62026CN0616",
  "https://publications.europa.eu/resource/celex/62026CN1080",
  "https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-20742",
  "https://www.congreso.es/proyectos-de-ley",
 ],
 "nota": ("El 121/000088 es la transposicion de ENTIDADES CRITICAS, no la de NIS2: de NIS2 no hubo nunca "
          "proyecto de ley en la XV Legislatura. Las cuantias no se escriben aqui: salen de contador.py."),
}

# ── Campana contra los controladores de frio de la distribucion ───────────────
# El boletin la sigue desde la edicion 009. La ficha del registro es «refrigeracion».
FRIO_HITOS = [
    ("2026-08", "cortes de frio en economatos de siete bases militares de Estados Unidos, caso SEPARADO"),
    ("2026-10-12", "sabotaje del frio en unos 700 centros de la distribucion francesa"),
    ("2026-10-16", "ultima revision de la alerta ALE-012 de CERT-FR"),
    ("2026-11-09", "Francia atribuye los ataques a Iran y a la unidad Shahid Kaveh"),
    ("2026-12-01", "CERT-FR cierra la alerta ALE-012"),
    ("2026-12-14", "la Union sanciona a la unidad y a tres mandos"),
]

CTX["frio-controladores"] = {
 "rev": "2026-12-28",
 "texto": (
  "<b>Sabotaje de octubre:</b> la noche del <b>11 al 12 de octubre de 2026</b> alguien fijó a alta temperatura "
  "el desescarche de los controladores de frío de unos <b>700 centros</b> de la gran distribución francesa. "
  "<b>Punto débil repetido:</b> en los cuatro avisos publicados hasta hoy el problema no es una cadena de "
  "fallos encadenados, sino equipos de supervisión con la gestión abierta a internet o con credenciales previsibles. "
  "<b>Autoría por escrito:</b> el <b>14 de diciembre de 2026</b> el Consejo sancionó a la unidad iraní Shahid "
  "Kaveh y a tres mandos, con lo que la causa pasó de prensa a acto jurídico de la Unión."),
 "corto": (
  "<b>Campaña del frío:</b> desde octubre de 2026 el boletín sigue los ataques a controladores de refrigeración "
  "de la distribución alimentaria, con autoría atribuida por la Unión el <b>14 de diciembre de 2026</b>."),
 "fuentes": [
  "https://www.cert.ssi.gouv.fr/alerte/CERTFR-2026-ALE-012/",
  "https://publications.europa.eu/resource/celex/32026R2748",
  "https://cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-009.pdf",
  "https://cmslr.carel.com/documents/d/global/202673_security_advisory",
 ],
 "nota": ("NINGUNA AUTORIDAD ha vinculado el caso de los economatos militares de Estados Unidos de agosto de "
          "2026 con la campana europea: el registro los lleva SEPARADOS y asi deben seguir. Tampoco consta "
          "vinculo entre el aviso de CAREL de 21/12/2026 y la campana: lo dice el propio aviso, que declara "
          "explotacion observada en noviembre de 2026 pero no la atribuye ni la relaciona."),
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
