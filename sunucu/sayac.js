// Çerezsiz sayaç. IP, cihaz ya da ziyaretçi kimliği okunmaz ve yazılmaz; yalnızca gün + sayfa + kanal toplamı artar.
import { bugun } from "../panel/veri.js";
import { BASLIKLAR, ayniKaynak, metinOku } from "./ortak.js";
const KANAL = new Set(["dogrudan", "google", "instagram", "youtube", "whatsapp", "tiktok", "yapayzeka", "diger"]);
const bilinen = new Map();
const tamam = () => new Response(null, { status: 204, headers: BASLIKLAR });

export async function say(istek, env, ctx, db) {
  ayniKaynak(istek);
  let v; try { v = JSON.parse(await metinOku(istek, 400)); } catch { return tamam(); }
  let s = v && typeof v.s === "string" ? v.s.replace(/(\.html|\/)$/, "") || "/" : "";
  if (!/^\/[a-z0-9\-\/]{0,90}$/.test(s) || s.startsWith("/panel") || s.startsWith("/api")) return tamam();
  // Var olmayan adresler sayılmaz; böylece uydurma adreslerle tablo doldurulamaz.
  if (!bilinen.has(s)) { if (bilinen.size > 500) bilinen.clear(); bilinen.set(s, (await env.ASSETS.fetch(new Request(new URL(s, istek.url), { method: "HEAD" }))).status < 400); }
  if (!bilinen.get(s)) return tamam();
  const k = KANAL.has(v.k) ? v.k : "ic", z = v.z === 1 ? 1 : 0;
  ctx.waitUntil(db.prepare("INSERT INTO sayac VALUES (?, ?, ?, 1, ?) ON CONFLICT DO UPDATE SET sayfa_n = sayfa_n + 1, ziyaret_n = ziyaret_n + excluded.ziyaret_n").bind(bugun(), s, z ? k : "ic", z).run().catch(() => {}));
  return tamam();
}
