// Telefona ve bilgisayara "yeni başvuru" bildirimi (Web Push). İçinde kişisel veri gitmez; ayrıntı panelde açılır.
import { Hata, b64, gizli, simdi } from "./ortak.js";
const enc = new TextEncoder();
const IZINLI = /^(fcm\.googleapis\.com|([a-z0-9-]+\.)*push\.apple\.com|([a-z0-9-]+\.)*notify\.windows\.com|([a-z0-9-]+\.)*push\.services\.mozilla\.com)$/;

const anahtar = async (db) => JSON.parse(await gizli(db, "bildirim", async () => {
  const k = await crypto.subtle.generateKey({ name: "ECDSA", namedCurve: "P-256" }, true, ["sign", "verify"]);
  return JSON.stringify({ gizli: await crypto.subtle.exportKey("jwk", k.privateKey), acik: b64(await crypto.subtle.exportKey("raw", k.publicKey)) });
}));
export const acikAnahtar = async (db) => (await anahtar(db)).acik;

export async function abone(db, kullanici, adres) {
  let u; try { u = new URL(adres); } catch {}
  if (!u || u.protocol !== "https:" || !IZINLI.test(u.hostname) || adres.length > 1000) throw new Hata(422, "Bu tarayıcının bildirim adresi tanınmadı.");
  await db.prepare("INSERT INTO abonelikler VALUES (?, ?, ?) ON CONFLICT DO UPDATE SET kullanici_id = excluded.kullanici_id").bind(adres, kullanici, simdi()).run();
}

export async function bildir(db) {
  const { results } = await db.prepare("SELECT a.adres FROM abonelikler a JOIN kullanicilar k ON k.id = a.kullanici_id WHERE k.aktif = 1 LIMIT 20").all();
  if (!results.length) return;
  const a = await anahtar(db), g = await crypto.subtle.importKey("jwk", a.gizli, { name: "ECDSA", namedCurve: "P-256" }, false, ["sign"]);
  await Promise.all(results.map(async ({ adres }) => {
    const p = (o) => b64(enc.encode(JSON.stringify(o)));
    const ust = p({ typ: "JWT", alg: "ES256" }) + "." + p({ aud: new URL(adres).origin, exp: Math.floor(Date.now() / 1000) + 12 * 3600, sub: "https://vitrudio.com" });
    const jwt = ust + "." + b64(await crypto.subtle.sign({ name: "ECDSA", hash: "SHA-256" }, g, enc.encode(ust)));
    const r = await fetch(adres, { method: "POST", headers: { TTL: "86400", Urgency: "high", Authorization: `vapid t=${jwt}, k=${a.acik}` } });
    if (r.status === 404 || r.status === 410) await db.prepare("DELETE FROM abonelikler WHERE adres = ?").bind(adres).run();
  }));
}
