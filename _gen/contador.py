# -*- coding: utf-8 -*-
"""Contadores de incumplimiento de transposición. NO SE TOCA cada semana.

Existe porque la regla 2 del LEEME dice que las cifras se calculan y nunca se
escriben a mano. Aquí viven las fechas ancla y las cuantías pedidas por la
Comisión, verificadas en fuente primaria; el importe acumulado se recalcula
cada lunes solo.

Fuentes primarias de los datos de CER:
  - Asunto C-616/26, Comisión Europea / Reino de España. Recurso interpuesto el
    8 de junio de 2026, publicado en el DOUE serie C, C/2026/3986, de 3 de
    agosto de 2026. ELI: http://data.europa.eu/eli/C/2026/3986/oj
  - Plazo de transposición del artículo 26.1 de la Directiva (UE) 2022/2557:
    17 de octubre de 2024.
Fuente primaria de los datos de NIS2 (RELLENADO EL 23/11/2026, ver abajo):
  - Decisión de la Comisión de 8 de julio de 2026 de remitir al TJUE a Irlanda,
    España, Francia y Países Bajos, con petición de sanciones económicas.
    Países Bajos notificó tres medidas el 16 de julio de 2026, ocho días
    después de la decisión, y su recurso no llegó a interponerse.
  - Asunto C-1080/26, Comisión Europea / Reino de España. Recurso interpuesto
    el 1 de octubre de 2026, publicado en el DOUE serie C, C/2026/5893, de
    16 de noviembre de 2026. CELEX 62026CN1080.
    ELI: http://data.europa.eu/eli/C/2026/5893/oj
  - Plazo de transposición del artículo 41 de la Directiva (UE) 2022/2555:
    17 de octubre de 2024.

AVISO DE LITERALIDAD, verificado en pase adversarial el 23/11/2026. El aviso
español del C-1080/26 computa el importe diario «entre la fecha límite de
transposición [...] y la fecha de subsanación», mientras los avisos paralelos
de Irlanda (C-1076/26) y Francia (C-1089/26) dicen «entre el día siguiente a
la expiración del plazo». Es una divergencia real de redacción de un día. La
función dias() de este módulo cuenta desde el día siguiente, que es el literal
del C-616/26 de CER, de modo que para NIS2 la cifra que devuelve es la MENOR
de las dos lecturas posibles. Es deliberado: se publica la conservadora.

Y el tanto alzado es «el importe MÁS ELEVADO de los dos siguientes», nunca la
suma de ambos. Lo dicen los dos avisos con esas palabras.
"""
import datetime

HOY = datetime.date.today

CER = {
 "etiqueta": "CER, Directiva (UE) 2022/2557",
 "asunto": "C-616/26",
 "fin_plazo": datetime.date(2024, 10, 17),   # art. 26.1
 "recurso": datetime.date(2026, 6, 8),
 "publicacion_doue": datetime.date(2026, 8, 3),
 "diario": 34129.20,                          # euros por día, a tanto alzado
 "minimo": 7943000.00,                        # euros, suelo del tanto alzado
 "coercitiva": 183781.44,                     # euros por día desde la sentencia
 "expediente": "INFR(2024)0271",
}

NIS2 = {
 "etiqueta": "NIS2, Directiva (UE) 2022/2555",
 "asunto": "C-1080/26",                       # público desde el 16/11/2026
 "fin_plazo": datetime.date(2024, 10, 17),    # art. 41
 "decision_remision": datetime.date(2026, 7, 8),
 "recurso": datetime.date(2026, 10, 1),
 "publicacion_doue": datetime.date(2026, 11, 16),
 # El aviso del DOUE data la carta de emplazamiento el 27 de noviembre de
 # 2024; la nota de prensa de la Comisión del 8/07/2026 dice 28. Manda el
 # aviso, que es la fuente procesal.
 "emplazamiento": datetime.date(2024, 11, 27),
 "dictamen_motivado": datetime.date(2025, 5, 7),
 "diario": 34129.20,                          # euros por día, a tanto alzado
 "minimo": 7943000.00,                        # euros, suelo del tanto alzado
 "coercitiva": 204201.60,                     # euros por día desde la sentencia
 "expediente": "INFR(2024)0270",
}

# Los otros dos recursos por NIS2 publicados en la misma tanda del 16/11/2026.
# No se usan en el bloque del contador: están aquí porque son la prueba de que
# el mínimo es una cifra fija por Estado y no por directiva, y porque permiten
# dar la comparación sin volver a buscarla.
NIS2_OTROS = {
 "IE": {"asunto": "C-1076/26", "doue": "C/2026/5892",
        "recurso": datetime.date(2026, 10, 2),
        "diario": 11995.20, "minimo": 2792000.00, "coercitiva": 71769.60},
 "FR": {"asunto": "C-1089/26", "doue": "C/2026/5894",
        "recurso": datetime.date(2026, 10, 1),
        "diario": 62546.40, "minimo": 14557000.00, "coercitiva": 374227.20},
}

def dias(norma, hasta=None):
    """Días transcurridos desde el día siguiente al fin del plazo."""
    hasta = hasta or HOY()
    return (hasta - norma["fin_plazo"]).days

def tanto_alzado(norma, hasta=None):
    """Importe pedido a tanto alzado: el mayor entre diario x días y el mínimo.
    Devuelve None si la norma no tiene cuantías públicas."""
    if norma["diario"] is None:
        return None
    return max(dias(norma, hasta) * norma["diario"], norma["minimo"])

def eur(x, decimales=0):
    """12345678.9 -> '12.345.679'. Formato español, sin el símbolo."""
    if x is None:
        return None
    s = ("%%.%df" % decimales) % x
    ent, _, dec = s.partition(".")
    neg, ent = (ent[0] == "-"), ent.lstrip("-")
    grupos = []
    while len(ent) > 3:
        grupos.insert(0, ent[-3:]); ent = ent[:-3]
    grupos.insert(0, ent)
    out = ".".join(grupos) + ((("," + dec) if dec else ""))
    return ("-" if neg else "") + out

def millones(x, decimales=1):
    """24709540.8 -> '24,7'."""
    if x is None:
        return None
    return eur(x / 1e6, decimales)

def resumen(hasta=None):
    """Lo que la tarea del lunes necesita para el bloque de seguimiento."""
    hasta = hasta or HOY()
    r = {"fecha": hasta.isoformat()}
    for clave, norma in (("cer", CER), ("nis2", NIS2)):
        r[clave] = {
            "dias": dias(norma, hasta),
            "tanto_alzado": tanto_alzado(norma, hasta),
            "tanto_alzado_eur": eur(tanto_alzado(norma, hasta)),
            "tanto_alzado_millones": millones(tanto_alzado(norma, hasta)),
            "supera_minimo": (None if norma["minimo"] is None
                              else dias(norma, hasta) * norma["diario"] > norma["minimo"]),
        }
    return r

if __name__ == "__main__":
    import json
    print(json.dumps(resumen(), indent=1, ensure_ascii=False, default=str))
