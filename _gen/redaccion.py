# -*- coding: utf-8 -*-
"""Reglas de redaccion del boletin, comprobadas a maquina.

DECISION DE DAVID DEL 25/12/2026, que rige desde la edicion 019. La pidio al
leer la edicion 018 en el movil: mas sustantivos, las preguntas siempre con sus
dos signos, mas contexto y mejor explicado. Lo que se comprueba aqui:

  ABORTA (se parchea la entrada, no la salida):
   1. Titulo-pregunta sin signos. El titulo en negrita que abre cada frase es
      un GRUPO NOMINAL («Personas sancionadas:») o una PREGUNTA COMPLETA con
      sus dos signos («¿Desde cuando se aplica?»). «Que se publico y cuando:»
      ya no vale.
   2. Titulo con un signo de interrogacion sin su pareja.
   3. Asunto prioritario sin el bloque «¿De donde viene?».

  AVISA (no aborta, pero sale impreso al generar y hay que leerlo):
   4. Titulos de mas de seis palabras.
   5. Frases de mas de cuarenta y cinco palabras.
   6. Frases que no empiezan por un titulo en negrita.
   7. Siglas que no estan en siglas.py ni explicadas en el propio texto.

Las reglas no se aplican hacia atras: una edicion anterior a DESDE se puede
regenerar sin tocarla, y en el registro de incidentes solo se miran las
entradas y las actualizaciones de la edicion DESDE en adelante.

Uso suelto, para revisar contenido.py sin generar la web:
    cd _gen && python3 redaccion.py
"""
import html as _html
import re as _re

DESDE = 19          # primera edicion a la que obligan las reglas
MAX_TITULO = 6      # palabras
MAX_FRASE = 45      # palabras

# Interrogativos con tilde: en un titulo solo caben dentro de «¿...?».
_CON_TILDE = _re.compile(
    r"\b(qué|quién|quiénes|cómo|cuándo|cuánto|cuánta|cuántos|cuántas|dónde|adónde|"
    r"cuál|cuáles)\b", _re.I)
_FIN_FRASE = _re.compile(r"[.!?…][»”\")]*\s*$")
_ABREV = _re.compile(
    r"(?:\b(?:art|arts|núm|n\.º|pág|págs|aprox|apdo|Sr|Sra|Dr|Dña|vid|cf|ss|EE|UU|S\.A|p\.ej))\.$",
    _re.I)
# Siglas que no hace falta registrar: se entienden solas o son nombres propios.
_SIGLAS_OK = {
    "UE", "EE", "UU", "II", "III", "IV", "VI", "VII", "VIII", "IX", "XI", "XII",
    "ES", "IT", "TV", "OK", "PDF", "URL", "WEB", "SMS", "PC", "USB", "CEO",
    "CVE", "CWE", "TLP", "CLEAR", "API", "HTML", "JSON", "XML", "HTTP", "HTTPS",
}


def texto(h):
    """Texto plano de un fragmento HTML."""
    return _html.unescape(_re.sub(r"<[^>]+>", "", h or ""))


def negritas(h):
    """Cada <b>...</b> con lo que lleva delante: (texto, en_cabeza_de_frase)."""
    out = []
    for m in _re.finditer(r"<b>(.*?)</b>", h or "", _re.S):
        antes = texto(h[:m.start()]).rstrip()
        cabeza = (not antes) or bool(_FIN_FRASE.search(antes))
        out.append((texto(m.group(1)).strip(), cabeza))
    return out


def titulos(h):
    """Los titulos: negritas en cabeza de frase que acaban en dos puntos o en
    interrogacion. Una negrita de enfasis no es un titulo."""
    return [t for t, cab in negritas(h) if cab and t and t[-1] in ":?"]


def frases(h):
    """Corta en frases igual que el troceado en puntos del movil (pwa.py):
    solo fuera de etiquetas y nunca tras una abreviatura."""
    out, cur, prof = [], "", 0
    for m in _re.finditer(r"(<\/?[a-zA-Z][^>]*>)|([^<]+)", h or ""):
        tag, txt = m.group(1), m.group(2)
        if tag:
            if tag.startswith("</"):
                prof = max(0, prof - 1)
            elif not tag.endswith("/>") and not _re.match(r"<(br|wbr|img)\b", tag, _re.I):
                prof += 1
            cur += tag
            continue
        ini = 0
        for k in _re.finditer(r"([.!?](?:»|”|\))?)(\s+)", txt):
            fin = k.start() + len(k.group(1))
            resto = texto(txt[k.end():] + (h[m.end():]))
            sig = resto.lstrip()[:1]
            if (prof == 0 and sig and _re.match(r"[A-ZÁÉÍÓÚÑ¿¡«“0-9]", sig)
                    and not _ABREV.search(txt[max(0, ini):fin])
                    and not _re.search(r"\b[A-Z]\.$", txt[:fin])):
                out.append((cur + txt[ini:fin]).strip())
                cur, ini = "", k.end()
        cur += txt[ini:]
    if cur.strip():
        out.append(cur.strip())
    return out


def _palabras(t):
    return len(_re.findall(r"[0-9A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+(?:[.,/º-][0-9A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+)*", t))


def revisa_texto(h, donde, err, avi, siglas=None, vistas=None, exige_titulo=True):
    """Aplica las reglas a un fragmento. `donde` es la etiqueta que sale en el
    mensaje, para que quien lo lea sepa que frase tiene que tocar."""
    if not (h or "").strip():
        return
    for t in titulos(h):
        cuerpo = t.rstrip(":").strip()
        if t.count("¿") != t.count("?"):
            err.append("%s: el título «%s» lleva un signo de interrogación sin su pareja." % (donde, t))
        elif _CON_TILDE.search(cuerpo) and "¿" not in cuerpo:
            err.append("%s: «%s» es una pregunta sin signos. O se escribe como pregunta "
                       "entera, «¿...?», o se cambia por un sustantivo." % (donde, t))
        n = _palabras(cuerpo)
        if n > MAX_TITULO:
            avi.append("%s: título de %d palabras, «%s»." % (donde, n, t))
    for f in frases(h):
        plano = texto(f)
        n = _palabras(plano)
        if n > MAX_FRASE:
            avi.append("%s: frase de %d palabras, «%s...»." % (donde, n, plano[:70]))
        if exige_titulo and n >= 6 and not _re.match(r"\s*<b>", f):
            avi.append("%s: frase sin título en negrita, «%s...»." % (donde, plano[:70]))
    if siglas is not None:
        plano = texto(h)
        for s in _re.findall(r"\b[A-ZÁÉÍÓÚÑ]{2,}[0-9]*\b", plano):
            if s in siglas or s in _SIGLAS_OK or s in vistas:
                continue
            vistas.add(s)
            avi.append("%s: la sigla %s no está en siglas.py. Explícala en el texto o regístrala." % (donde, s))


def partes(it):
    """Un asunto son ocho campos y, opcionalmente, un noveno con los bloques
    nuevos: {"viene": ..., "hacer": ..., "grafico": ...}. Devuelve siempre nueve."""
    if len(it) not in (8, 9):
        raise SystemExit("contenido.py: un asunto tiene %d campos y deben ser 8 o 9: %r"
                         % (len(it), (it[3] if len(it) > 3 else it)))
    extra = it[8] if len(it) == 9 else {}
    if not isinstance(extra, dict):
        raise SystemExit("contenido.py: el noveno campo de «%s...» tiene que ser un diccionario "
                         "con las claves «viene» y «hacer»." % texto(it[3])[:60])
    raras = set(extra) - {"viene", "hacer", "grafico", "cli", "entrada", "breve", "impacto", "analisis"}
    if raras:
        raise SystemExit("contenido.py: el asunto «%s...» trae claves que no existen: %s. "
                         "Solo valen «viene», «hacer», «grafico», «cli», «entrada», «breve», «impacto» y «analisis»." % (texto(it[3])[:60], ", ".join(sorted(raras))))
    return tuple(it[:8]) + (extra,)


# «¿Qué se sabe?» de una ficha nueva. Si un dato no consta, se escribe que no consta.
FICHA_SABE = ("Hecho", "Vía de entrada", "Datos afectados", "Alcance", "Descartado", "Sin aclarar")


# ── Libro de estilo, desde la 020 (David, 02/01/2027: «un periódico serio»). Ver ESTILO.md ──
_NOSOTROS = _re.compile(r"edici[oó]n 0?\d{2,3}\b|este bolet[ií]n|esta casa|esta misma edici[oó]n|\blagunas?\b|"
                        r"no (?:se ha|se han|hemos) podido|(?:lecci[oó]n|dato|m[eé]todo) de (?:m[eé]todo|detecci[oó]n)|prueba de control", _re.I)
_CHILLON = _re.compile(r"\b(?:brutal|bombazo|impactantes?|escándalo|pánico|caos|apocal[ií]ptico|demoledor)\b", _re.I)
_IMPACTOS = ("Personas:", "Dinero:", "Servicio:", "Plazo:", "Sanción:", "Primera vez:")


def periodico(num, items, bulos, entrada, clave_1, clave_2, err, avi):
    largas = 0
    for it in items:
        sec, marcas, urg, tit, cambio, porque, leer, aviso, x = partes(it)
        nom = "Asunto «%s...»" % texto(tit)[:48]
        breve = bool(x.get("breve"))
        n = _palabras(texto(tit))
        if n > 14:
            err.append("%s: titular de %d palabras. Como mucho 14: quién y qué." % (nom, n))
        ent = texto(x.get("entrada") or "")
        tope = 60 if breve else 45
        if not ent:
            err.append("%s: falta la entradilla («entrada»), una o dos frases." % nom)
        elif _palabras(ent) > tope:
            err.append("%s: entradilla de %d palabras. Como mucho %d." % (nom, _palabras(ent), tope))
        if breve:
            if urg:
                err.append("%s: un breve no puede ser prioritario." % nom)
            if texto(cambio) or texto(porque):
                err.append("%s: un breve solo lleva titular, entradilla y fuente. Deja vacíos los demás campos." % nom)
        else:
            largas += 1
            tot = sum(_palabras(texto(h or "")) for h in (x.get("viene"), cambio, porque, x.get("hacer"), x.get("analisis"), aviso))
            if tot > 600:
                err.append("%s: %d palabras. Como mucho 600; el objetivo es 450." % (nom, tot))
            elif tot > 450:
                avi.append("%s: %d palabras. El objetivo es 450." % (nom, tot))
        if urg and not (x.get("impacto") or "").startswith(_IMPACTOS):
            err.append("%s: es prioritario y no dice su impacto. Campo «impacto», que empiece por %s y lleve el dato." % (nom, ", ".join(_IMPACTOS)))
        for h in (tit, x.get("entrada"), x.get("viene"), cambio, porque, x.get("hacer"), x.get("analisis"), aviso):
            p = texto(h or "")
            for rx, q in ((_NOSOTROS, "habla de nosotros, no de la noticia"), (_CHILLON, "es sensacionalista")):
                m = rx.search(p)
                if m:
                    err.append("%s: «%s» %s. Ver ESTILO.md." % (nom, m.group(0), q))
    if largas > 10:
        err.append("Hay %d noticias desarrolladas. Como mucho 10: pasa las demás a breves." % largas)
    try:
        from contenido import TITS as _t, TITULAR as _tt
    except ImportError:
        _t, _tt = {}, []
    for nombre, h, tope in ([("ENTRADA", entrada, 70), ("CLAVE_1", clave_1, 90), ("CLAVE_2", clave_2, 90)]
                            + [("TITS[%s]" % k, v, 30) for k, v in _t.items()] + [("TITULAR", t[0], 14) for t in _tt]):
        n = _palabras(texto(h or ""))
        if n > tope:
            err.append("%s: %d palabras. Como mucho %d. «%s...»" % (nombre, n, tope, texto(h)[:40]))
        m = _NOSOTROS.search(texto(h or "")) or _re.search(r"[Cc]orrección|corregirnos|[Nn]os equivocamos", texto(h or ""))
        if m:
            err.append("%s: «%s». Las correcciones van en ERRATAS, no en portada." % (nombre, m.group(0)))
    for b in bulos:
        if _re.search(r"este bolet[ií]n|Nos equivocamos", texto(b[0]) + " " + texto(b[1])):
            err.append("Bulo «%s...»: es un error nuestro. Va en ERRATAS." % texto(b[0])[:48])


def revisa(num, items, incidentes=(), bulos=(), lagunas="", entrada="", clave_1="", clave_2=""):
    """Devuelve (errores, avisos). Quien llama decide si aborta: web.py lo hace
    cuando num >= DESDE."""
    try:
        from siglas import TODAS as _sig
    except Exception:
        _sig = {}
    err, avi = [], []
    for it in items:
        sec, marcas, urg, tit, cambio, porque, leer, aviso, extra = partes(it)
        nom = "Asunto «%s...»" % texto(tit)[:48]
        if urg and not (extra.get("viene") or "").strip():
            err.append("%s: es prioritario y no lleva «¿De dónde viene?». Va en el noveno "
                       "campo, {\"viene\": ...}, con dos o tres frases de antecedentes." % nom)
        if urg and not extra.get("grafico"):
            avi.append("%s: es prioritario y no lleva gráfico. Los tres primeros de la portada "
                       "deben llevarlo; el resto, cuando el asunto se deje dibujar." % nom)
        if num >= DESDE and "cli" not in extra and not extra.get("breve"):
            avi.append("%s: no declara a qué clientes afecta. Añade \"cli\": [...] o \"cli\": \"todos\"." % nom)
        vistas = set()
        for campo, h in (("¿De dónde viene?", extra.get("viene", "")),
                         ("¿Qué ha cambiado?", cambio), ("¿Por qué te importa?", porque),
                         ("¿Qué hago con esto?", extra.get("hacer", "")), ("nota", aviso or "")):
            revisa_texto(h, "%s, %s" % (nom, campo), err, avi, _sig, vistas)
    if num >= 20:
        periodico(num, items, bulos, entrada, clave_1, clave_2, err, avi)
    if num >= 20:   # David, 02/01/2027: lo que el lector no entiende o no le sirve
        def _vet(nombre, h):
            pl = texto(h or "")
            if "de esta casa" in pl:
                err.append("%s: «de esta casa» no se entiende. Escribe «nuestro» o «Nos equivocamos»." % nombre)
            m = _re.search(r"error de servidor|código 200|\bHTTP \d|guion de navegador|(?:dos|tres|cuatro|cinco|\w+ce) intentos", pl)
            if m:
                err.append("%s: cuenta un fallo técnico nuestro («%s»). Busca el dato por otra vía oficial; si no "
                           "aparece, di solo qué dato falta." % (nombre, m.group(0)))
        for it in items:
            q = partes(it)
            for h in (q[3], q[4], q[5], q[7], q[8].get("viene", ""), q[8].get("hacer", "")):
                _vet("Asunto «%s...»" % texto(q[3])[:48], h)
        for b in bulos:
            for h in b:
                if isinstance(h, str):
                    _vet("Bulo «%s...»" % texto(b[0])[:48], h)
    for nombre, h in (("Entradilla", entrada), ("Clave 1", clave_1), ("Clave 2", clave_2),
                      ("Lagunas del registro", lagunas)):
        revisa_texto(h, nombre, err, avi, exige_titulo=False)
    if num >= DESDE:
        try:
            from contenido import PLAZOS as _pl
        except ImportError:
            _pl = []
        for p in _pl:
            if _re.search(r"\b(hoy|mañana|ayer|esta semana|este (lunes|martes|miércoles|jueves|viernes))\b", texto(p[2]), _re.I):
                avi.append("Plazo del %s: fecha relativa. Ese texto acaba en el calendario del lector, "
                           "donde «mañana» no significa nada: pon la fecha." % p[0])
    # Estructuras fijas desde la 020 (David, 31/12/2026): todas las fichas y todos los bulos se cuentan igual
    if num >= 20:
        try:
            from contenido import PLAZOS as _pz
        except ImportError:
            _pz = []
        for q in _pz:
            if len(q) < 7 or not q[6]:
                err.append("Plazo «%s»: faltan al final el código de país («» si es mundial) y la explicación en claro." % texto(q[2])[:50])
        try:
            from incidentes import BULOS_TIT as _bt
        except ImportError:
            _bt = []
        if len(_bt) != len(bulos):
            err.append("BULOS_TIT lleva %d titulares y hay %d bulos: uno por bulo, en el mismo orden." % (len(_bt), len(bulos)))
        for b in bulos:
            if not _re.match(r"\s*<b>[^<]+</b>", b[1]) or "<b>Lo que circula:</b>" not in b[1]:
                err.append("Bulo «%s»: empieza por el veredicto en negrita y lleva «<b>Lo que circula:</b>» y luego "
                           "sus puntos con título." % texto(b[0])[:48])
        for r in incidentes:
            if r.get("ed") == num and r.get("detalle") == "ficha":
                pos = [r.get("sabe", "").find("<b>%s:</b>" % k) for k in FICHA_SABE]
                if min(pos) < 0 or pos != sorted(pos):
                    err.append("Incidente %s, campo sabe: faltan títulos o van desordenados. Son, por este orden: %s."
                               % (r.get("id"), ", ".join("«%s»" % k for k in FICHA_SABE)))
    for b in bulos:
        revisa_texto(b[1], "Bulo %s" % texto(b[0])[:48], err, avi, exige_titulo=False)
    for r in incidentes:
        nom = "Incidente %s" % r.get("id")
        if isinstance(r.get("ed"), int) and r["ed"] >= DESDE:
            for k in ("estado", "fecha", "sabe", "quien", "obl", "lec"):
                revisa_texto(r.get(k, ""), "%s, campo %s" % (nom, k), err, avi, exige_titulo=False)
        # «hoy» se reescribe cada vez que el caso se mueve, asi que se revisa siempre
        revisa_texto(r.get("hoy", ""), "%s, campo hoy" % nom, err, avi, exige_titulo=False)
        for u in r.get("act", []):
            if isinstance(u.get("ed"), int) and u["ed"] >= DESDE:
                revisa_texto(u.get("nota", ""), "%s, actualización de la edición %d" % (nom, u["ed"]),
                             err, avi, exige_titulo=False)
    return err, avi


COMO_SE_ARREGLA = """

CÓMO SE ARREGLA (se corrige contenido.py o banco.json, nunca el HTML):
  - Pregunta sin signos: «<b>Qué se publicó y cuándo:</b>» pasa a «<b>Publicación:</b>»
    o a «<b>¿Cuándo se publicó?</b>». Mejor el sustantivo.
  - Prioritario sin «¿De dónde viene?»: añade al asunto un noveno campo,
    {"viene": "<b>Antecedente:</b> ..."}, con dos o tres frases de antecedentes fechados.
  - El asunto modelo está en modelo_asunto.py y las reglas, en el LEEME, sección
    «Reglas de redacción y de gráficos (25/12/2026)».
  - `python3 redaccion.py` lista todos los errores sin generar la web."""

_CLASES = (("pregunta sin signos", "títulos que son preguntas sin signos"),
           ("sin su pareja", "signos de interrogación sin pareja"),
           ("no lleva «¿De dónde viene?»", "prioritarios sin «¿De dónde viene?»"),
           ("no lleva gráfico", "prioritarios sin gráfico"),
           ("no declara a qué clientes", "asuntos sin perfil de cliente"),
           ("fecha relativa", "plazos con fecha relativa"),
           ("título de", "títulos de más de %d palabras" % MAX_TITULO),
           ("frase de", "frases de más de %d palabras" % MAX_FRASE),
           ("frase sin título", "frases sin título en negrita"),
           ("la sigla", "siglas sin registrar"))


def _recuento(lista):
    out = []
    for clave, nombre in _CLASES:
        n = sum(1 for x in lista if clave in x)
        if n:
            out.append("%d %s" % (n, nombre))
    return "; ".join(out)


def informe(num, err, avi, tope=25):
    """Texto listo para imprimir: primero el recuento por clase, despues el detalle."""
    L = []
    if err:
        L.append("REDACCIÓN: %d errores que %s. %s." % (
            len(err), "ABORTAN" if num >= DESDE else "abortarían desde la edición %03d" % DESDE,
            _recuento(err)))
        if num >= DESDE:
            L += ["  - " + e for e in err[:tope]]
            if len(err) > tope:
                L.append("  ... y %d más. Corrige y vuelve a ejecutar: `python3 redaccion.py` "
                         "los lista sin generar la web." % (len(err) - tope))
    if avi:
        L.append("REDACCIÓN: %d avisos (no abortan). %s." % (len(avi), _recuento(avi)))
        if num >= DESDE:
            L += ["  - " + a for a in avi[:tope]]
            if len(avi) > tope:
                L.append("  ... y %d más." % (len(avi) - tope))
    if not err and not avi:
        L.append("REDACCIÓN: sin errores ni avisos.")
    return "\n".join(L)


if __name__ == "__main__":
    import contenido as _c
    try:
        from incidentes import INCIDENTES as _inc, BULOS as _bul, LAGUNAS as _lag
    except SystemExit as e:
        raise
    _e, _a = revisa(_c.NUM, _c.ITEMS, _inc, _bul, _lag, _c.ENTRADA, _c.CLAVE_1, _c.CLAVE_2)
    print(informe(_c.NUM, _e, _a))
    raise SystemExit(1 if (_e and _c.NUM >= DESDE) else 0)
