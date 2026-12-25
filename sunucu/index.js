// VİTRUDİO sunucusu: yalnızca /api ve /panel buradan geçer, sitenin geri kalanı eskisi gibi dosya olarak sunulur.
import { BASLIKLAR, Hata, ayniKaynak, json } from "./ortak.js";
import { semaKur } from "./sema.js";
import { girisApi, oturumBul } from "./giris.js";
import { basvur, formKodu } from "./basvuru.js";
import { say } from "./sayac.js";
import { panelApi } from "./panel.js";
import { bildir } from "./bildirim.js";
import { bugun } from "../panel/veri.js";

// Oturumsuz açılabilen panel dosyaları: giriş ekranı ve onun parçaları. Listede olmayan her şey oturum ister.
const ACIK = new Set(["/panel/giris", "/panel/giris.js", "/panel/panel.css", "/panel/sw.js", "/panel/panel.webmanifest"]);

export default {
  async fetch(istek, env, ctx) {
    const u = new URL(istek.url), y = u.pathname, api = y.startsWith("/api/");
    try {
      if (u.hostname !== env.ALAN) { // workers.dev ve önizleme adreslerinden panele girilmez
        if (api) throw new Hata(404, "Bulunamadı.");
        return Response.redirect(`https://${env.ALAN}/panel/`, 302);
      }
      const db = env.DB; await semaKur(db);
      if (y === "/api/sayac" && istek.method === "POST") return await say(istek, env, ctx, db);
      if (y === "/api/form" && istek.method === "GET") return await formKodu(istek, db);
      if (y === "/api/basvuru" && istek.method === "POST") return await basvur(istek, env, ctx, db);
      if (api) {
        if (!["GET", "POST"].includes(istek.method)) throw new Hata(405, "Geçersiz istek.");
        if (istek.method === "POST") ayniKaynak(istek);
        if (y.startsWith("/api/giris/") && istek.method === "POST") return await girisApi(istek, env, db, y.slice(11));
        if (y.startsWith("/api/panel/")) {
          const k = await oturumBul(istek, db); if (!k) throw new Hata(401, "Oturum kapalı. Yeniden giriş yapın.");
          return await panelApi(istek, env, db, k, y.slice(11));
        }
        throw new Hata(404, "Bulunamadı.");
      }
      if (!ACIK.has(y) && !(await oturumBul(istek, db))) return Response.redirect(new URL("/panel/giris", u), 302);
      const r = await env.ASSETS.fetch(istek), c = new Response(r.body, r);
      for (const [a, d] of Object.entries(BASLIKLAR)) c.headers.set(a, d);
      return c;
    } catch (e) {
      if (!(e instanceof Hata)) console.error(y, e?.stack || e); // kişisel veri yazılmaz, yalnızca adres ve hata
      return json({ hata: e instanceof Hata ? e.message : "Bir sorun oluştu. Biraz sonra yeniden deneyin.", alan: e.alan }, e instanceof Hata ? e.kod : 500);
    }
  },
  // Her sabah 09.00 (Türkiye): süresi dolan kayıtları temizler, bugün takip varsa bildirim gönderir.
  async scheduled(_, env, ctx) {
    const db = env.DB, sn = Math.floor(Date.now() / 1000); await semaKur(db);
    await db.batch(["gecici", "oturumlar", "davetler"].map((t) => db.prepare(`DELETE FROM ${t} WHERE bitis < ?`).bind(sn)));
    if (await db.prepare("SELECT 1 x FROM adaylar WHERE sonraki_takip <= ? AND yazilmasin = 0 LIMIT 1").bind(bugun()).first()) ctx.waitUntil(bildir(db));
  }
};
