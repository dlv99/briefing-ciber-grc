# -*- coding: utf-8 -*-
"""Cuenta con Google (David, 02/01/2027). Sincroniza sectores, tecnologias y guardados entre dispositivos.

Sin libreria: OAuth con PKCE contra el Supabase de CyberStudio. Solo entran los correos autorizados alli
(`allowed_emails`); al resto, Supabase le niega el alta y aqui se explica. Tabla `briefing_preferencias`, con RLS.
ACTIVA se pone a True cuando la direccion de vuelta este permitida en Supabase y David haya dado el visto bueno al
aviso de privacidad. Solo funciona en briefing-ciber-grc.pages.dev.
"""
ACTIVA = True

CSS = """.cta{margin:16px 0 0;font:500 14px/1.5 Inter,system-ui,sans-serif;color:var(--ink2)}
.cta button{all:unset;cursor:pointer;box-sizing:border-box}.cta button:focus-visible{outline:2px solid #1565C0;outline-offset:2px}
.cta .ent{display:inline-flex;align-items:center;gap:9px;padding:10px 16px;border-radius:8px;border:1px solid var(--ink3);font-weight:600;color:var(--ink)}
.cta .ent svg,.cta .yo svg{width:18px;height:18px;flex:none}.cta p{margin:7px 0 0}.cta .yo{display:flex;align-items:center;gap:8px;font-weight:600;color:var(--ink)}
.cta .ln{text-decoration:underline;text-underline-offset:3px;margin-right:16px}.cta .mal{color:#B71C1C;font-weight:600}
@media(prefers-color-scheme:dark){.cta .mal{color:#F08A80}}@media print{.cta{display:none}}"""

JS = r"""(function(){
 if(location.hostname!=="briefing-ciber-grc.pages.dev"&&!window.__cuenta)return;
 var U="https://ccqnfoomplhivvxvmhnf.supabase.co",A="sb_publishable_USTc0GxYPCzuxJaMCZ1nHA_tXmCTHJ1",K="briefing-cuenta",KP="briefing-pkce";
 var KS="briefing-cliente",KT="briefing-vuln-stack-v1",KF="briefing-favoritos",aviso="",ocupado=false;
 function lee(k,d){try{var v=localStorage.getItem(k);return v?JSON.parse(v):d;}catch(e){return d;}}
 function pon(k,v){try{if(v===null)localStorage.removeItem(k);else localStorage.setItem(k,JSON.stringify(v));}catch(e){}}
 function lista(x){return Array.isArray(x)?x:[];}
 function norma(d){d=d||{};return {s:lista(d.s).filter(function(x){return /^[a-z]{2,5}$/.test(x);}).sort(),
  t:lista(d.t).filter(function(x){return typeof x==="string"&&x.length<80;}).slice(0,300).sort(),
  g:lista(d.g).filter(function(x){return x&&typeof x.u==="string"&&x.u.charAt(0)==="/"&&x.u.charAt(1)!=="/";}).slice(0,150).map(function(x){return {id:String(x.id||""),u:x.u,t:String(x.t||"").slice(0,170),k:String(x.k||""),f:String(x.f||"")};})};}
 function local(){var s="";try{s=localStorage.getItem(KS)||"";}catch(e){}return norma({s:s.split(" ").filter(Boolean),t:lee(KT,[]),g:lee(KF,[])});}
 function aplica(d){try{localStorage.setItem(KS,d.s.join(" "));}catch(e){}pon(KT,d.t);pon(KF,d.g);}
 function une(a,b){function u(x,y){return x.concat(y.filter(function(z){return x.indexOf(z)<0;})).sort();}
  return norma({s:u(a.s,b.s),t:u(a.t,b.t),g:a.g.concat(b.g.filter(function(z){return !a.g.some(function(y){return y.u===z.u;});}))});}
 function guarda(j,ant){var n=((j.user||{}).user_metadata||{}),nom=String(n.full_name||n.name||"").split(" ")[0].slice(0,30);
  var c={at:j.access_token,rt:j.refresh_token,exp:Date.now()+(j.expires_in||3600)*1000,nom:nom||(ant||{}).nom||"",id:((j.user||{}).id)||(ant||{}).id,snap:(ant||{}).snap||null};pon(K,c);return c;}
 function token(tipo,cuerpo){return fetch(U+"/auth/v1/token?grant_type="+tipo,{method:"POST",credentials:"omit",headers:{apikey:A,"content-type":"application/json"},body:JSON.stringify(cuerpo)})
  .then(function(r){return r.json().then(function(j){if(!r.ok){var e=new Error("auth");e.estado=r.status;throw e;}return j;});});}
 function viva(){var c=lee(K,null);if(!c)return Promise.reject(new Error("sin"));if(c.exp-60000>Date.now())return Promise.resolve(c);
  return token("refresh_token",{refresh_token:c.rt}).then(function(j){return guarda(j,lee(K,c)||c);},function(e){if(e.estado>=400&&e.estado<500){pon(K,null);aviso="Tu sesión ha caducado. Vuelve a entrar cuando quieras.";pinta();}throw e;});}
 function rest(c,m,q,b,pref){return fetch(U+"/rest/v1/briefing_preferencias"+q,{method:m,credentials:"omit",keepalive:m==="POST",headers:Object.assign({apikey:A,authorization:"Bearer "+c.at,"content-type":"application/json"},pref?{prefer:pref}:{}),body:b?JSON.stringify(b):undefined})
  .then(function(r){if(!r.ok)throw new Error("rest "+r.status);return r.status===204||m!=="GET"?null:r.json();});}
 function sube(c,d){return rest(c,"POST","?on_conflict=user_id",{user_id:c.id,datos:d},"resolution=merge-duplicates,return=minimal").then(function(){var x=lee(K,null);if(x){x.snap=JSON.stringify(d);pon(K,x);}});}
 // sin foto previa, se juntan; si solo cambio un lado, gana ese; si cambiaron los dos, se juntan
 function sincro(){if(ocupado||!lee(K,null))return Promise.resolve();ocupado=true;
  return viva().then(function(c){return rest(c,"GET","?select=datos").then(function(f){
   var L=local(),lj=JSON.stringify(L),r=f&&f[0]?norma(f[0].datos):null,rj=r&&JSON.stringify(r),snap=c.snap,fin;
   if(!snap||(lj!==snap&&r&&rj!==snap))fin=r?une(L,r):L;else if(lj!==snap||!r)fin=L;else fin=r;
   var fj=JSON.stringify(fin),p=fj!==rj?sube(c,fin):Promise.resolve();
   return p.then(function(){var x=lee(K,null);if(x){x.snap=fj;pon(K,x);}if(fj!==lj){aplica(fin);location.reload();}});});})
  .catch(function(){}).then(function(){ocupado=false;});}
 function b64(b){return btoa(String.fromCharCode.apply(null,new Uint8Array(b))).replace(/\+/g,"-").replace(/\//g,"_").replace(/=+$/,"");}
 function entra(){var v=b64(crypto.getRandomValues(new Uint8Array(48)));
  crypto.subtle.digest("SHA-256",new TextEncoder().encode(v)).then(function(h){pon(KP,{v:v,ir:location.pathname+location.hash,ts:Date.now()});
   location.href=U+"/auth/v1/authorize?provider=google&redirect_to="+encodeURIComponent(location.origin+"/")+"&code_challenge="+b64(h)+"&code_challenge_method=s256&prompt=select_account";});}
 function sale(){var c=lee(K,null);pon(K,null);if(c)fetch(U+"/auth/v1/logout?scope=local",{method:"POST",credentials:"omit",headers:{apikey:A,authorization:"Bearer "+c.at}}).catch(function(){});aviso="Sesión cerrada. Lo que has marcado sigue en este dispositivo.";pinta();}
 function borra(b){if(!b.dataset.ok){b.dataset.ok="1";b.textContent="Pulsa otra vez para borrar";return;}
  viva().then(function(c){return rest(c,"DELETE","?user_id=eq."+c.id);}).then(function(){sale();aviso="Hecho. Hemos borrado tus preferencias de la cuenta.";pinta();},function(){aviso="No se ha podido borrar. Inténtalo otra vez en un momento.";pinta();});}
 var IC='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="8.5" r="3.8"/><path d="M4.5 20c1.2-3.6 4-5.3 7.5-5.3s6.3 1.7 7.5 5.3"/></svg>';
 var PR='<a class="ln" href="/privacidad">Privacidad</a>';
 function dibuja(d){var c=lee(K,null);d.innerHTML=c?'<div class="yo">'+IC+'<span></span></div><p>Tus sectores, tecnologías y guardados te siguen en todos tus dispositivos.</p><p><button type="button" class="ln" data-x="sale">Salir</button><button type="button" class="ln" data-x="borra">Borrar mis datos</button>'+PR+'</p>'
   :'<button type="button" class="ent" data-x="entra">'+IC+'Entrar con Google</button><p>Para tener tus sectores y guardados en el móvil y en el ordenador. '+PR+'</p>';
  if(c)d.querySelector(".yo span").textContent=c.nom?"Hola, "+c.nom:"Sesión iniciada";
  if(aviso){var p=document.createElement("p");p.setAttribute("role","status");p.textContent=aviso;if(/No |caducado/.test(aviso))p.className="mal";d.appendChild(p);}
  d.onclick=function(e){var b=e.target.closest("[data-x]");if(!b)return;if(b.dataset.x==="entra"){b.textContent="Abriendo Google…";entra();}else if(b.dataset.x==="sale")sale();else borra(b);};}
 function pinta(){[].forEach.call(document.querySelectorAll(".cta"),dibuja);}
 function monta(tras){var d=document.createElement("div");d.className="cta";tras.parentNode.insertBefore(d,tras.nextSibling);dibuja(d);}
 var cli=document.querySelector(".cli");if(cli)monta(cli);
 window.briefingCuenta={fila:function(caja){var d=document.createElement("div");d.className="cta";caja.insertBefore(d,caja.firstChild);dibuja(d);}};
 var q=new URLSearchParams(location.search),h=new URLSearchParams(location.hash.slice(1)),er=q.get("error")||h.get("error"),co=q.get("code"),pk=lee(KP,null);
 if(er||co){history.replaceState(null,"",location.pathname);pon(KP,null);}
 if(er){var t=(q.get("error_description")||h.get("error_description")||"");aviso=/saving new user|no autorizada/i.test(t)?"No se ha creado la cuenta: ese correo no está en la lista de lectores.":"No se ha podido entrar. Inténtalo otra vez.";pinta();}
 else if(co&&pk&&Date.now()-pk.ts<9e5)token("pkce",{auth_code:co,code_verifier:pk.v}).then(function(j){guarda(j,null);aviso="";pinta();return sincro();}).then(function(){if(pk.ir&&/^\/(?!\/)/.test(pk.ir)&&pk.ir!=="/"&&pk.ir!==location.pathname)location.replace(pk.ir);},function(){aviso="No se ha podido entrar. Inténtalo otra vez.";pinta();});
 else sincro();
 setInterval(function(){var c=lee(K,null);if(c&&c.snap&&!document.hidden&&JSON.stringify(local())!==c.snap)sincro();},4000);
 document.addEventListener("visibilitychange",function(){if(!document.hidden)sincro();});
})();"""


def bloque():
    return ('<style id="cta-css">%s</style><script id="cta-js">%s</script>' % (CSS, JS)) if ACTIVA else ""


PRIVACIDAD = """<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>Privacidad · Briefing Ciber-GRC</title><style>
:root{color-scheme:light dark}body{margin:0;background:#f7f4ee;color:#14161a;font:17px/1.6 Georgia,serif}main{max-width:680px;margin:0 auto;padding:36px 20px 70px}
h1{font-size:32px;line-height:1.15;margin:18px 0}h2{font:700 17px/1.3 system-ui,sans-serif;margin:28px 0 4px}p{margin:0 0 10px}a{color:#1565C0}
@media(prefers-color-scheme:dark){body{background:#14161a;color:#eceae5}a{color:#7FB0F5}}</style></head><body><main>
<p><a href="/">Volver al Briefing</a></p><h1>¿Qué hacemos con tus datos?</h1>
<p>Leer el Briefing no pide cuenta ni datos. La cuenta es opcional: sirve para que lo que marcas te siga en todos tus dispositivos.</p>
<h2>¿Quién responde?</h2><p>__RESPONSABLE__</p>
<h2>¿Qué guardamos si entras con Google?</h2><p>Tu correo, tu nombre y la dirección de tu foto de perfil, que nos da Google. Y lo que marcas aquí: sectores, tecnologías y guardados. Google no nos da tu contraseña.</p>
<h2>¿Qué no hacemos?</h2><p>No usamos tus datos para publicidad, no los vendemos y no guardamos qué lees tú. El contador de lecturas suma totales, sin saber de quién son.</p>
<h2>¿Por qué podemos guardarlo?</h2><p>Porque tú pides la cuenta y hace falta para dártela (artículo 6.1.b del RGPD). Si no la quieres, todo lo demás funciona igual.</p>
<h2>¿Dónde están?</h2><p>En Supabase, en servidores de París. Google interviene al iniciar sesión. Las dos son empresas de Estados Unidos y pueden tratar datos allí con las garantías del RGPD. La cuenta es la misma que la de CyberStudio, la aplicación de estudio del mismo autor: si ya la tienes, no se crea otra.</p>
<h2>¿Cuánto tiempo?</h2><p>Hasta que los borres. «Borrar mis datos» elimina al momento tus preferencias del Briefing. Para borrar la cuenta entera, también la de CyberStudio, pídelo y se hará en un plazo máximo de un mes.</p>
<h2>¿Qué derechos tienes?</h2><p>Ver tus datos, corregirlos, borrarlos, llevártelos u oponerte a su uso. Pídelo por el contacto de arriba. Si crees que no te hemos atendido bien, puedes reclamar ante la <a href="https://www.aepd.es">Agencia Española de Protección de Datos</a>.</p>
<h2>¿Y las cookies?</h2><p>No usamos. Tu sesión y tus preferencias se guardan en tu navegador, solo para que esto funcione.</p>
<p><small>Última actualización: 2 de enero de 2027.</small></p></main></body></html>"""
RESPONSABLE = "David Lara, autor del Briefing. Para cualquier petición, responde al correo semanal que recibes."   # aprobado por David, 02/01/2027


def privacidad():
    if not RESPONSABLE:
        raise SystemExit("cuenta.py: falta RESPONSABLE para publicar privacidad.html")
    return PRIVACIDAD.replace("__RESPONSABLE__", RESPONSABLE)
