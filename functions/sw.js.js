// Service worker del Briefing, servido como Pages Function porque el build solo
// copia *.html y *.json a dist/. Las Functions de /functions se despliegan aparte.
const SW = `/* Briefing Ciber-GRC: instalable, sin conexion basica y avisos */
const CACHE = "briefing-v2";
self.addEventListener("install", e => self.skipWaiting());
self.addEventListener("activate", e => e.waitUntil(self.clients.claim()));
self.addEventListener("fetch", e => {
  const r = e.request;
  if (r.method !== "GET" || new URL(r.url).origin !== location.origin) return;
  e.respondWith(fetch(r).then(res => {
    if (res.ok) { const c = res.clone(); caches.open(CACHE).then(k => k.put(r, c)); }
    return res;
  }).catch(() => caches.match(r).then(m => m || caches.match("/"))));
});
self.addEventListener("push", e => {
  let d = {};
  try { d = e.data ? e.data.json() : {}; } catch (x) {}
  e.waitUntil(self.registration.showNotification(d.title || "Briefing Ciber-GRC", {
    body: d.body || "Hay una edición nueva",
    icon: "/icono-192.png", badge: "/icono-192.png",
    tag: d.tag || "briefing", data: { url: d.url || "/" },
    actions: [{ action: "abrir", title: "Leer" }, { action: "baja", title: "No recibir más" }]
  }));
});
self.addEventListener("notificationclick", e => {
  e.notification.close();
  if (e.action === "baja") {
    // darse de baja desde la propia notificacion, sin abrir la aplicacion
    e.waitUntil(self.registration.pushManager.getSubscription().then(s => {
      if (!s) return;
      return fetch("https://ccqnfoomplhivvxvmhnf.supabase.co/functions/v1/briefing-push/baja", {
        method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ endpoint: s.endpoint })
      }).catch(() => {}).then(() => s.unsubscribe()).then(() => self.registration.showNotification("Avisos desactivados", {
        body: "Ya no recibirás avisos del Briefing en este móvil. Puedes volver a activarlos en Perfil.",
        icon: "/icono-192.png", tag: "baja", data: { url: "/" }
      }));
    }));
    return;
  }
  const u = (e.notification.data && e.notification.data.url) || "/";
  e.waitUntil(clients.matchAll({ type: "window", includeUncontrolled: true }).then(ws => {
    for (const w of ws) { if ("navigate" in w) { w.navigate(u); return w.focus(); } }
    return clients.openWindow(u);
  }));
});
`;
export function onRequest() {
  return new Response(SW, { headers: {
    "content-type": "application/javascript; charset=utf-8",
    "cache-control": "no-cache",
    "service-worker-allowed": "/"
  }});
}
