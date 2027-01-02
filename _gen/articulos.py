# -*- coding: utf-8 -*-
"""Explicacion sencilla de los articulos citados (David, 02/01/2027: «quiero que los lectores puedan ser tecnicos, pero
tambien que no lo sean»). La pagina subraya con puntos «articulo N» y al pasar el raton, tocar o tabular sale esto.

Reglas: una o dos frases, sin jerga, fieles al texto oficial. Cuando se cite uno que no este, se ANADE aqui leyendo antes el
articulo en el BOE o EUR-Lex. Si falta, el articulo queda sin subrayar; nunca se improvisa. En el texto, la norma
va siempre al lado del numero («articulo 33 del RGPD»): es lo que usa la pagina para saber de cual se habla.
"""
import json

NORMAS = {
 "RGPD": ("Reglamento General de Protección de Datos", "http://data.europa.eu/eli/reg/2016/679/oj"),
 "NIS2": ("NIS2, directiva de ciberseguridad", "http://data.europa.eu/eli/dir/2022/2555/oj"),
 "DORA": ("DORA, ciberseguridad del sector financiero", "http://data.europa.eu/eli/reg/2022/2554/oj"),
 "IA": ("Reglamento de IA", "http://data.europa.eu/eli/reg/2024/1689/oj"),
 "CRA": ("Reglamento de Ciberresiliencia", "http://data.europa.eu/eli/reg/2024/2847/oj"),
 "CER": ("Directiva de entidades críticas", "http://data.europa.eu/eli/dir/2022/2557/oj"),
 "MAR": ("Reglamento de Abuso de Mercado", "http://data.europa.eu/eli/reg/2014/596/oj"),
 "NORM": ("Reglamento de normalización europea", "http://data.europa.eu/eli/reg/2012/1025/oj"),
 "L39": ("Ley 39/2015, del procedimiento administrativo", "https://www.boe.es/eli/es/l/2015/10/01/39/con"),
 "L50": ("Ley 50/1997, del Gobierno", "https://www.boe.es/eli/es/l/1997/11/27/50/con"),
 "ENS": ("Esquema Nacional de Seguridad", "https://www.boe.es/eli/es/rd/2022/05/03/311/con"),
 "CE": ("Constitución Española", "https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229"),
 "TFUE": ("Tratado de Funcionamiento de la Unión Europea", "http://data.europa.eu/eli/treaty/tfeu_2012/oj"),
}

ART = {
 "RGPD": {
  "3.2": "El RGPD también obliga a empresas de fuera de la Unión si ofrecen productos o servicios a personas que están en ella, o si siguen su comportamiento.",
  "4.12": "Define «brecha de datos personales»: no es solo que los roben. También cuenta que se pierdan, se destruyan, se alteren o alguien acceda sin permiso.",
  "5": "Los principios básicos: usar los datos de forma legal y clara, para un fin concreto, solo los necesarios, exactos, el tiempo justo y bien protegidos.",
  "5.1.a": "Los datos se tratan de forma legal, leal y transparente: la persona tiene que saber qué se hace con ellos.",
  "5.1.c": "Minimización: pedir y usar solo los datos necesarios para el fin, ni uno más.",
  "5.1.f": "Integridad y confidencialidad: hay que proteger los datos para que nadie acceda sin permiso ni se pierdan.",
  "6": "Las seis razones legales para poder tratar datos, como el consentimiento, un contrato o una obligación legal. Sin una de ellas, no se puede.",
  "9": "Datos especialmente delicados: salud, biometría, ideología, religión, origen étnico, vida sexual. Están prohibidos salvo excepciones concretas.",
  "13": "Qué hay que contar a la persona cuando se le piden sus datos: quién los usa, para qué, cuánto tiempo y qué derechos tiene.",
  "28": "Cuando otra empresa trata datos por tu cuenta (un proveedor), hace falta un contrato que fije qué puede hacer, cómo los protege y que te ayude si hay un problema.",
  "28.3.g": "Al acabar el servicio, el proveedor tiene que borrar o devolver todos los datos, a elección del cliente.",
  "32": "Obliga a proteger los datos con medidas técnicas y de organización proporcionadas al riesgo, como cifrado, copias o control de accesos.",
  "33": "Si hay una brecha de datos, avisar a la autoridad de protección de datos en 72 horas desde que se conoce, salvo que sea improbable que suponga un riesgo para las personas.",
  "33.2": "Si la brecha la sufre un proveedor, tiene que avisar a su cliente sin retraso. Es el cliente quien notifica a la autoridad.",
  "34": "Si la brecha supone un riesgo alto para las personas, hay que avisarlas también a ellas, sin retraso y con palabras claras.",
  "34.3.b": "No hace falta avisar a los afectados si la empresa ya ha tomado medidas que eliminan el riesgo alto.",
  "35": "Antes de un tratamiento que pueda suponer un riesgo alto, hay que estudiar por escrito su impacto en las personas.",
  "56": "Si una empresa opera en varios países de la Unión, lleva el caso una sola autoridad principal: la del país donde tiene su sede principal.",
  "58": "Lo que puede hacer la autoridad de protección de datos: investigar, advertir, ordenar cambios, prohibir un tratamiento y multar.",
  "83.5": "El tramo alto de multas: hasta 20 millones de euros o el 4 % de la facturación mundial, la cifra mayor.",
  "88": "Permite que cada país ponga reglas propias sobre los datos de los trabajadores, con garantías para su dignidad e intimidad.",
 },
 "NIS2": {
  "20": "La dirección de la empresa tiene que aprobar las medidas de ciberseguridad, supervisarlas y formarse. Y responde si no se cumplen.",
  "21": "La lista mínima de medidas de ciberseguridad: análisis de riesgos, gestión de incidentes, copias, proveedores, formación, cifrado o doble factor, entre otras.",
  "21.2.d": "Seguridad de la cadena de suministro: hay que controlar también el riesgo que llega por los proveedores directos.",
  "21.2.e": "Seguridad al comprar, desarrollar y mantener sistemas, incluida la gestión de sus fallos de seguridad.",
  "21.2.i": "Seguridad del personal, control de quién accede a qué e inventario de los equipos y sistemas.",
  "21.3": "Al valorar a un proveedor hay que mirar sus puntos débiles concretos y la calidad de sus prácticas de seguridad.",
  "22": "La Unión puede evaluar de forma conjunta el riesgo de cadenas de suministro críticas.",
  "23": "Avisar de un incidente grave en tres pasos: primera alerta en 24 horas, notificación en 72 e informe final en un mes.",
  "34": "Las multas: hasta 10 millones de euros o el 2 % de la facturación mundial para entidades esenciales, y 7 millones o el 1,4 % para las importantes.",
  "35": "Si un fallo de ciberseguridad implica también una brecha de datos personales, se informa a la autoridad de protección de datos.",
 },
 "DORA": {
  "2": "A quién se aplica: bancos, aseguradoras, empresas de inversión, entidades de pago y otros financieros, además de sus proveedores tecnológicos.",
  "3.21": "Define «servicios de TIC»: servicios digitales y de datos prestados de forma continua a través de sistemas informáticos, incluido el alquiler de equipos.",
  "8": "La entidad tiene que saber qué funciones dependen de la tecnología, con qué sistemas y qué proveedores, y tenerlo documentado.",
  "17": "Hay que tener un proceso para detectar, gestionar y notificar los incidentes informáticos.",
  "18": "Cómo decidir si un incidente es grave: clientes afectados, duración, alcance, datos perdidos, servicios críticos e impacto económico.",
  "19": "Los incidentes informáticos graves se notifican al supervisor financiero, en varias fases: aviso inicial, informe intermedio y final.",
  "19.1": "La entidad financiera notifica los incidentes graves a su autoridad supervisora.",
  "19.3": "Si un incidente grave afecta al dinero o los intereses de los clientes, hay que contárselo sin retraso y explicar qué se ha hecho.",
  "26": "Las entidades designadas tienen que hacer, al menos cada tres años, un ataque simulado realista sobre sus sistemas en funcionamiento.",
  "28": "Cómo controlar a los proveedores tecnológicos. La entidad sigue siendo responsable aunque externalice, y debe tener un registro de todos esos contratos.",
  "29": "Antes de contratar hay que valorar si se depende demasiado de un mismo proveedor.",
  "30": "Lo que tiene que decir por escrito un contrato con un proveedor tecnológico: niveles de servicio, auditoría, seguridad y salida, entre otros.",
  "31": "Cómo se decide qué proveedores tecnológicos son esenciales para el sector financiero y pasan a estar vigilados a nivel europeo.",
  "31.8": "Quién queda fuera de esa designación, como los proveedores del propio grupo.",
  "31.9": "Las autoridades europeas publican y actualizan cada año la lista de proveedores esenciales.",
  "46": "Qué supervisor vigila a cada tipo de entidad financiera.",
  "50": "Los supervisores pueden investigar y sancionar. Las multas concretas las fija cada país en su ley.",
 },
 "IA": {
  "9": "Un sistema de IA de alto riesgo necesita un proceso continuo para identificar, valorar y reducir sus riesgos.",
  "10": "Los datos con los que se entrena y prueba una IA de alto riesgo tienen que ser de calidad, y hay que buscar y corregir sesgos.",
  "14": "Una persona tiene que poder vigilar la IA de alto riesgo mientras funciona, entenderla y pararla.",
  "17": "Quien fabrica una IA de alto riesgo debe tener un sistema de calidad documentado que demuestre que cumple.",
  "26": "Lo que debe hacer quien usa una IA de alto riesgo: seguir las instrucciones, vigilarla y guardar registros.",
  "26.2": "Quien usa una IA de alto riesgo tiene que encargar su vigilancia a personas con formación y autoridad suficientes.",
  "27": "Antes de usar ciertas IA de alto riesgo, hay que estudiar cómo pueden afectar a los derechos de las personas.",
  "40": "Si se siguen las normas técnicas europeas publicadas en el Diario Oficial, se presume que se cumple el Reglamento.",
  "57": "Crea los espacios controlados de pruebas: entornos vigilados por la autoridad donde probar una IA antes de sacarla al mercado.",
  "57.3": "El Supervisor Europeo de Protección de Datos también puede crear un espacio de pruebas, para las instituciones de la Unión.",
 },
 "CRA": {
  "13": "Lo que debe hacer el fabricante: diseñar el producto seguro, corregir sus fallos y dar actualizaciones durante su vida útil.",
  "14": "El fabricante avisa de los fallos que ya se estén explotando y de los incidentes graves: primera alerta en 24 horas.",
  "35.2": "Los países debían intentar que, a 11 de diciembre de 2026, hubiera suficientes organismos autorizados para evaluar productos.",
  "69.3": "La obligación de avisar de fallos y de incidentes alcanza también a los productos que ya estaban a la venta antes de la aplicación general.",
 },
 "CER": {
  "4": "Cada país debe tener una estrategia para que sus entidades críticas resistan y se recuperen.",
  "6": "Cada país identifica qué entidades son críticas y se lo comunica.",
  "12": "La entidad crítica tiene que analizar sus riesgos: naturales, accidentales y provocados.",
  "13": "La entidad crítica aplica medidas para prevenir, resistir y recuperarse, y las recoge en un plan.",
  "15": "La entidad crítica avisa de los incidentes que interrumpan de forma importante su servicio, con un primer aviso en 24 horas.",
 },
 "MAR": {
  "7.1": "Define «información privilegiada»: información concreta, no pública, que movería el precio de una acción si se supiera.",
  "17": "Una empresa cotizada tiene que hacer pública cuanto antes la información que pueda mover el precio de sus acciones.",
  "19": "Los directivos de una cotizada comunican las operaciones que hacen con acciones de su propia empresa.",
 },
 "NORM": {"10.6": "Si una norma técnica europea cumple lo que se pidió, la Comisión publica su referencia en el Diario Oficial."},
 "L39": {
  "30": "Cómo se cuentan los plazos en los trámites con la Administración: qué días y horas valen.",
  "32": "La Administración puede ampliar plazos. Si un ciberataque afecta gravemente a sus sistemas, puede ampliarlos de forma general.",
  "85": "Si se reconoce la infracción o se paga pronto, la multa se reduce, al menos un 20 % por cada motivo.",
 },
 "L50": {
  "21": "Lo que puede y no puede hacer un Gobierno en funciones, el que sigue tras unas elecciones hasta que hay otro.",
  "21.5.b": "Un Gobierno en funciones no puede enviar proyectos de ley al Congreso. Por eso la ley de NIS2 no puede salir por la vía normal.",
 },
 "ENS": {"19": "Al comprar productos o servicios de seguridad, la Administración usa los que tengan su seguridad certificada, según el nivel del sistema."},
 "CE": {"86": "El Gobierno puede aprobar decretos-leyes por urgencia, pero no sobre derechos fundamentales ni instituciones básicas.",
        "86.1": "El Gobierno puede aprobar decretos-leyes por urgencia, pero no sobre derechos fundamentales, instituciones básicas, autonomías ni elecciones generales."},
 "TFUE": {
  "82.1": "Cooperación entre jueces de la Unión en asuntos penales.",
  "82.2": "Permite fijar reglas mínimas comunes en los procesos penales de varios países.",
  "83.1": "Permite definir en común delitos graves que cruzan fronteras, como los informáticos.",
  "218": "Cómo negocia y firma la Unión acuerdos con otros países u organizaciones.",
  "260.3": "Si un país no comunica a tiempo cómo ha pasado una directiva a su ley, el Tribunal puede multarlo ya en la primera sentencia.",
 },
}

CSS = """
.art,abbr[data-t]{text-decoration:underline dotted;text-decoration-thickness:1.5px;text-underline-offset:3px;cursor:help;border:0;border-radius:2px}
.art:focus-visible,abbr[data-t]:focus-visible{outline:2px solid currentColor;outline-offset:2px}
#exp{position:fixed;z-index:120;max-width:min(360px,calc(100vw - 24px));padding:14px 16px;border-radius:8px;background:#0f2b46;color:#fff;box-shadow:0 8px 28px rgba(0,0,0,.35);font:400 15px/1.5 Inter,system-ui,sans-serif;text-align:left;hyphens:manual}
#exp[hidden]{display:none}#exp b{display:block;font-weight:700;font-size:13px;line-height:1.35;color:#F0CF8A;margin-bottom:5px}
#exp a{display:inline-block;margin-top:8px;color:#fff;font-size:13px;font-weight:600;text-decoration:underline}
.bdr{width:21px;height:14px;object-fit:cover;border-radius:2px;box-shadow:0 0 0 1px rgba(0,0,0,.16);vertical-align:-2px;margin-right:6px;display:inline-block}
.llano{margin:10px 0 0;padding:9px 12px;border-left:3px solid #0f2b46;background:rgba(15,43,70,.06);font:400 14.5px/1.5 Inter,system-ui,sans-serif;color:var(--ink2);text-align:left}
.llano b{color:var(--ink)}.pz-p{display:flex;align-items:center;margin:0 0 6px;font:600 12.5px/1.3 Inter,system-ui,sans-serif;color:var(--ink2);white-space:normal}
.why{break-inside:avoid}
@media print{#exp{display:none}}
"""

JS = r"""(function(){
var D=JSON.parse(document.getElementById("art-j").textContent),main=document.querySelector("main");if(!main)return;
var N=[["RGPD",/RGPD|Reglamento General de Protección de Datos/],["NIS2",/NIS2/],["DORA",/DORA/],["IA",/Reglamento de IA|2024\/1689/],["CRA",/Ciberresiliencia|2024\/2847|\bCRA\b/],
 ["CER",/[Dd]irectiva de entidades críticas|2022\/2557/],["MAR",/Abuso de Mercado/],["NORM",/1025\/2012/],["L39",/Ley 39\/2015/],["L50",/Ley 50\/1997/],["ENS",/311\/2022|Esquema Nacional de Seguridad/],["CE",/Constitución/],["TFUE",/del Tratado/]];
var SEC={ai:"IA"},G=new RegExp("("+N.map(function(n){return n[1].source;}).join("|")+")","g");
function cual(t){for(var i=0;i<N.length;i++)if(N[i][1].test(t))return N[i][0];return "";}
function hay(n,a){var A=D.a[n];if(!A)return "";a=a.replace(/\)$/,"");while(a){if(A[a])return a;var p=a.lastIndexOf(".");if(p<0)return "";a=a.slice(0,p);}return "";}
function todas(t){var o=[],m;G.lastIndex=0;while((m=G.exec(t)))o.push({n:cual(m[0]),i:m.index});return o;}
function norma(t,i,f,nums,caja,ant){
 var d=t.slice(f,f+75).replace(/\b(\d+)\.(?=\d|[a-z]\b)/g,"$1_").split(/[.;]/)[0];
 var x=d.match(/^\)?,?(?: apartados? [\d, y]+)?,? (?:de la|del|de|de los) (ley|código|directiva|reglamento propuesto|directiva modificada|convenio|acta|resolución|real decreto|texto)/i),k=todas(d);
 if(x&&!(k.length&&k[0].i<x[0].length+14))return "";
 if(k.length)return k[0].n;
 var a=t.slice(Math.max(0,i-90),i).split(/[.;]\s/).pop();k=todas(a);if(k.length)return k[k.length-1].n;
 // sin norma en la misma frase: 33 y 34 son siempre del RGPD; 6 y 28 solo si el caso no mezcla normas
 if(nums.every(function(n){return /^3[34](\.|$)/.test(n);}))return caja.closest(".inc,tr")?"RGPD":"";
 var T=todas((ant+t).replace(/\s+/g," ")).map(function(e){return e.n;});
 if(nums.some(function(n){return /^6(\.|$)/.test(n);}))return "";
 if(nums.some(function(n){return /^28(\.|$)/.test(n);})&&T.indexOf("DORA")>=0&&T.indexOf("RGPD")>=0)return "";
 k=todas(ant+t.slice(0,i)).reverse();for(var j=0;j<k.length;j++)if(nums.some(function(n){return hay(k[j].n,n);}))return k[j].n;
 var s=caja.closest("article[data-sec]");if(s&&SEC[s.dataset.sec])return SEC[s.dataset.sec];
 return "";}
var R=/[Aa]rtículos? (\d+(?:\.\d+)*(?:\.[a-z]\b\)?)?(?:(?:, | y | o | a )\d+(?:\.\d+)*(?:\.[a-z]\b\)?)?)*)/g;
function marca(raiz){if(!raiz||!raiz.querySelectorAll)return;
 var bl=[].slice.call(raiz.querySelectorAll("p,li,td,dd,h3,h4,.pd,.pt"));if(raiz.matches("p,li,td,dd"))bl.push(raiz);
 bl.forEach(function(c){if(c.dataset.ar||c.querySelector("p,li,td,dd,ul,table,.pd")||c.closest("script,button,summary,.hst:not([open]),#t-archivo,.gl"))return;c.dataset.ar="1";
  if(!/rt\u00ad?í\u00ad?cu/.test(c.textContent))return;
  var w=document.createTreeWalker(c,NodeFilter.SHOW_TEXT),n,t="",M=[];while((n=w.nextNode())){if(n.parentNode.closest("a"))  {for(var q=0;q<n.length;q++)if(n.data[q]!=="\u00ad"){t+=n.data[q]==="\u00a0"?" ":n.data[q];M.push(null);}continue;}
   for(var k=0;k<n.length;k++)if(n.data[k]!=="\u00ad"){t+=n.data[k]==="\u00a0"?" ":n.data[k];M.push([n,k]);}}
  var gr=c.closest(".inc,tr.det,article,.bu,.ficha")||c,ant="";if(gr!==c){var rg=document.createRange();rg.setStart(gr,0);rg.setEndBefore(c);ant=rg.toString().replace(/\u00ad/g,"");}
  var H=[],m;R.lastIndex=0;while((m=R.exec(t))){var ns=[],r=/\d+(?:\.\d+)*(?:\.[a-z]\b\)?)?/g,o=m.index+m[0].length-m[1].length,y;while((y=r.exec(m[1])))ns.push([y[0],o+y.index]);
   var z=norma(t,m.index,m.index+m[0].length,ns.map(function(e){return e[0];}),c,ant);if(!z)continue;
   ns.forEach(function(e,i){var h=hay(z,e[0]);if(h)H.push([i?e[1]:m.index,e[1]+e[0].length-1,z,h]);});}
  H.reverse().forEach(function(h){var a=M[h[0]],b=M[h[1]];if(!a||!b||a[0]!==b[0])return;var g=document.createRange();g.setStart(a[0],a[1]);g.setEnd(b[0],b[1]+1);
   var s=document.createElement("span");s.className="art";s.tabIndex=0;s.setAttribute("role","button");s.dataset.n=h[2];s.dataset.a=h[3];g.surroundContents(s);});});
 raiz.querySelectorAll("abbr[title]").forEach(function(a){a.dataset.t=a.title;a.removeAttribute("title");a.tabIndex=0;});}
// globo
var x=document.createElement("div"),de=null,ti=0,fijo=false;x.id="exp";x.hidden=true;x.setAttribute("role","tooltip");document.body.appendChild(x);
function abre(e){clearTimeout(ti);if(de===e&&!x.hidden)return;de=e;x.textContent="";var b=document.createElement("b"),p=document.createElement("div");
 if(e.dataset.a){b.textContent="Artículo "+e.dataset.a+" · "+D.n[e.dataset.n][0];p.textContent=D.a[e.dataset.n][e.dataset.a];}else{b.textContent=e.textContent.replace(/\u00ad/g,"");p.textContent=e.dataset.t.charAt(0).toUpperCase()+e.dataset.t.slice(1)+".";}
 x.appendChild(b);x.appendChild(p);if(e.dataset.a){var a=document.createElement("a");a.href=D.n[e.dataset.n][1];a.target="_blank";a.rel="noopener noreferrer";a.textContent="Texto oficial";x.appendChild(a);}
 x.hidden=false;e.setAttribute("aria-describedby","exp");var r=e.getClientRects()[0]||e.getBoundingClientRect(),W=x.offsetWidth,H=x.offsetHeight;
 x.style.left=Math.max(12,Math.min(innerWidth-W-12,r.left))+"px";x.style.top=(r.bottom+H+14<innerHeight-60?r.bottom+6:Math.max(8,r.top-H-6))+"px";}
function cierra(){clearTimeout(ti);x.hidden=true;fijo=false;if(de)de.removeAttribute("aria-describedby");de=null;}
function es(t){return t&&t.closest&&t.closest(".art,abbr[data-t]");}
document.addEventListener("pointerover",function(e){if(e.pointerType==="touch")return;var t=es(e.target);if(t&&!fijo)abre(t);else if(e.target.closest&&e.target.closest("#exp"))clearTimeout(ti);});
document.addEventListener("pointerout",function(e){if(e.pointerType==="touch"||fijo)return;if(es(e.target)||(e.target.closest&&e.target.closest("#exp"))){clearTimeout(ti);ti=setTimeout(cierra,250);}});
document.addEventListener("click",function(e){var t=es(e.target);if(t){if(fijo&&de===t)cierra();else{abre(t);fijo=true;}}else if(!(e.target.closest&&e.target.closest("#exp")))cierra();});
document.addEventListener("focusin",function(e){var t=es(e.target);if(t&&t.matches(":focus-visible"))abre(t);});
document.addEventListener("keydown",function(e){if(e.key==="Escape")cierra();else if((e.key==="Enter"||e.key===" ")&&es(e.target)){e.preventDefault();abre(e.target);}});
addEventListener("scroll",function(){if(!x.hidden)cierra();},{passive:true});
// banderas: junto al pais en las fichas y en el antetitulo de cada asunto
function bd(k){var i=new Image();i.className="bdr";i.alt="";i.loading="lazy";i.onerror=function(){i.remove();};i.src="https://flagcdn.com/"+k.toLowerCase()+".svg";return i;}
function banderas(){var P={},p=(function(){try{return JSON.parse(document.getElementById("ci-j").textContent).pai;}catch(e){return {};}})();
 document.querySelectorAll(".inc[data-id]:not([data-bd]),tr[data-inc]:not([data-bd])").forEach(function(r){r.dataset.bd="1";var w=r.tagName==="TR"?r.querySelector("td.ent em"):r.querySelector(".meta>b"),k=(typeof PAI==="object"&&PAI[r.dataset.id])||[];if(w)k.filter(function(c){return c!=="ZZ";}).reverse().forEach(function(c){w.insertBefore(bd(c),w.firstChild);});});
 document.querySelectorAll("article[data-sec]:not([data-bd]),article[data-breve]:not([data-bd])").forEach(function(a){a.dataset.bd="1";var w=a.querySelector(".ante");if(!w)return;var t=w.textContent.replace(/\u00ad/g,""),k=Object.keys(p).filter(function(c){return c!=="ZZ"&&t.indexOf(p[c])>=0;}).slice(0,3);
  if(!k.length)k=a.dataset.sec==="es"?["ES"]:a.dataset.sec==="eu"?["EU"]:[];var z=w.querySelector(".prio,span");k.reverse().forEach(function(c){var b=bd(c);if(z&&z===w.firstElementChild&&!w.firstChild.nodeValue)z.after(b);else w.insertBefore(b,w.firstChild);});});}
function todo(){marca(main);banderas();}
setTimeout(todo,60);
document.addEventListener("toggle",function(e){if(e.target.classList&&e.target.classList.contains("hst")&&e.target.open)setTimeout(function(){marca(e.target);},30);},true);
if(window.MutationObserver){var q=0,ob=new MutationObserver(function(){clearTimeout(q);q=setTimeout(todo,120);});["lista-inc","ficha","notaN","explN"].forEach(function(i){var e=document.getElementById(i);if(e)ob.observe(e,{childList:true});});var tb=document.querySelector("#tabla-inc tbody");if(tb)ob.observe(tb,{childList:true});}
})();"""


def bloque():
    j = json.dumps({"n": NORMAS, "a": ART}, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    return f'<style id="art-css">{CSS}</style><script type="application/json" id="art-j">{j}</script><script id="art-js">{JS}</script>'
