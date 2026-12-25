// Yalnızca bildirim için. Sayfa ya da müşteri verisi cihazda saklanmaz.
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", (e) => e.waitUntil(self.clients.claim()));
self.addEventListener("push", (e) => e.waitUntil((async () => {
  let yazi = "Panelde bakmanız gereken bir şey var.";
  try {
    const r = await fetch("/api/panel/bildirim", { credentials: "same-origin" });
    if (r.ok) { const v = await r.json(); yazi = [v.yeni && `${v.yeni} yeni başvuru`, v.takip && `bugün ${v.takip} takip`].filter(Boolean).join(", ") || yazi; }
  } catch {}
  await self.registration.showNotification("VİTRUDİO", { body: yazi, icon: "/apple-touch-icon.png", tag: "panel" });
})()));
self.addEventListener("notificationclick", (e) => { e.notification.close(); e.waitUntil(self.clients.openWindow("/panel/")); });
