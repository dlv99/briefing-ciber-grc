# -*- coding: utf-8 -*-
"""NOTICIA MODELO del libro de estilo (ESTILO.md). No la importa web.py: es el patrón que se copia.
Hechos leídos el 02/01/2027. ANTES DE USARLOS EN LA 020 HAY QUE VOLVER A ABRIR LAS FUENTES: el caso se mueve a diario.
Comprobación: `python3 modelo_periodico.py` tiene que dar 0 errores."""

NOTICIA = ("es", "Administración pública · España", True,
 "Detenido en Barcelona el presunto autor del ciberataque a Tráfico",

 "<b>Detención:</b> la Guardia Civil lo arrestó el 29 de diciembre, tras registrar un domicilio. La operación se llama Gridlock. "
 "<b>Datos:</b> los agentes dicen que evitaron que se difundiera la información sustraída. No han dicho qué datos son ni de cuánta gente. "
 "<b>Inteligencia artificial:</b> según la Guardia Civil, se habría usado una herramienta capaz de automatizar partes del ataque. "
 "Investigan si está detrás de otros ataques recientes. "
 "<b>Servicios:</b> Tráfico ha vuelto a matricular coches, primero los que tenían los papeles completos. La sede electrónica y miDGT siguen caídas. "
 "<b>Vehículos pendientes:</b> Tráfico habla de unos 40.000. Otros medios elevan la cifra a 60.000.",

 "<b>Si tienes un trámite a medias:</b> no has perdido el plazo. Están ampliados desde el 22 de diciembre. "
 "<b>Si tienes flota o concesionario:</b> cuenta con retrasos, porque no hay fecha para la vuelta completa. "
 "<b>Si tus datos están en Tráfico:</b> desconfía de mensajes sobre multas o permisos que pidan pagar o dar datos.",

 '<a href="https://web.guardiacivil.es/es/destacados/noticias/Detenido-en-Barcelona-el-presunto-autor-del-ciberataque-que-ha-afectado-a-los-servicios-de-la-DGT" @L>'
 'Guardia Civil</a> y <a href="https://es.euronews.com/2026/12/30/detenido-barcelona-presunto-autor-ciberataque-dgt-espana" @L>Euronews, con la versión de Tráfico</a>.',
 "",
 {"cli": "todos",
  "impacto": "Servicio: trámites de Tráfico por internet caídos desde el 21 de diciembre y unos 40.000 coches sin matricular.",
  "entrada": "La Guardia Civil dice que evitó que se difundiera la información robada. Tráfico vuelve a matricular coches, "
             "pero su web y su aplicación siguen caídas y no hay fecha.",
  "viene": "<b>El ataque:</b> Tráfico lo detectó el 18 de diciembre y cortó sus servicios por internet como medida de contención.",
  "hacer": "<b>Guarda los justificantes:</b> de lo que presentes en papel estos días, con su fecha. "
           "<b>Revisa tu plan:</b> ¿Podrías trabajar dos semanas sin el servicio público del que más dependes?",
  "analisis": "La lección no es la inteligencia artificial, es la espera. Dos semanas después, Tráfico sigue sin sus servicios. "
              "Cualquier empresa debería saber cuánto aguantaría ella."})

BREVES = [
 ("thr", "Banca pública · Países Bajos", False, "Un incidente en el banco BNG retrasa ayudas sociales en municipios neerlandeses", "", "",
  '<a href="https://www.binnenlandsbestuur.nl/financien/liveblog-bng-bank-nog-geen-dienstverlening-voor-maandag" @L>Binnenlands Bestuur</a>', "",
  {"breve": True, "cli": ["fin", "adm"],
   "entrada": "Los ayuntamientos no pueden ordenar pagos desde el 28 de diciembre. El banco no espera normalidad antes del 4 de enero "
              "e investiga si alguien entró en sus sistemas."}),
 ("thr", "Automoción · Francia", False, "Michelin aísla parte de sus sistemas tras un ciberataque", "", "",
  '<a href="https://www.globenewswire.com/news-release/2027/01/01/3429004/0/en/michelin-information-concerning-a-cybersecurity-incident.html" @L>Comunicado de Michelin</a>', "",
  {"breve": True, "cli": "todos",
   "entrada": "La empresa avisa de posibles interrupciones y de una vuelta gradual. No ha dicho qué plantas afecta ni si se han robado datos."}),
]

if __name__ == "__main__":
    import redaccion
    err, avi = [], []
    redaccion.periodico(20, [NOTICIA] + BREVES, [], "", "", "", err, avi)
    err = [e for e in err if e.startswith("Asunto")]
    e2, _ = redaccion.revisa(19, [NOTICIA])
    err += [e for e in e2 if e.startswith("Asunto")]
    print("modelo: %d errores" % len(err), *err, sep="\n  ")
    raise SystemExit(1 if err else 0)
