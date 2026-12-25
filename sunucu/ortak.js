// Ortak yardımcılar: cevaplar, özet ve imza, hız sınırı, olay kaydı.
const enc = new TextEncoder();
export const b64 = (b) => btoa(String.fromCharCode(...new Uint8Array(b))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
export const b64coz = (s) => Uint8Array.from(atob(String(s).replace(/-/g, "+").replace(/_/g, "/")), (c) => c.charCodeAt(0));
export const rastgele = (n = 32) => b64(crypto.getRandomValues(new Uint8Array(n)));
export const ozet = async (s) => b64(await crypto.subtle.digest("SHA-256", typeof s === "string" ? enc.encode(s) : s));
export const simdi = () => new Date().toISOString();

export class Hata extends Error { constructor(kod, mesaj, alan) { super(mesaj); this.kod = kod; this.alan = alan; } }

export const BASLIKLAR = {
  "X-Content-Type-Options": "nosniff", "Referrer-Policy": "same-origin", "X-Frame-Options": "DENY",
  "Strict-Transport-Security": "max-age=31536000; includeSubDomains", "Cross-Origin-Opener-Policy": "same-origin",
  "Content-Security-Policy": "default-src 'self'; img-src 'self' data:; object-src 'none'; frame-ancestors 'none'; base-uri 'self'; form-action 'none'",
  "Cache-Control": "no-store", "X-Robots-Tag": "noindex, nofollow"
};
export const json = (veri, kod = 200, ek = {}) => new Response(JSON.stringify(veri), { status: kod, headers: { "Content-Type": "application/json; charset=utf-8", ...BASLIKLAR, ...ek } });

// Gövdeyi okurken boyutu sınırlar; başlıktaki uzunluğa güvenmez.
export async function govde(istek, sinir = 20000) {
  if (!/^application\/json/i.test(istek.headers.get("Content-Type") || "")) throw new Hata(415, "Geçersiz istek.");
  const y = await metinOku(istek, sinir);
  try { const v = JSON.parse(y); if (v && typeof v === "object" && !Array.isArray(v)) return v; } catch {}
  throw new Hata(400, "Geçersiz istek.");
}
export async function metinOku(istek, sinir) {
  const o = istek.body?.getReader(), p = []; let n = 0;
  if (!o) return "";
  for (;;) { const { done, value } = await o.read(); if (done) break; n += value.length; if (n > sinir) { await o.cancel(); throw new Hata(413, "Gönderilen veri çok büyük."); } p.push(value); }
  const t = new Uint8Array(n); let k = 0; for (const x of p) { t.set(x, k); k += x.length; }
  return new TextDecoder().decode(t);
}
// Başka bir sitenin ziyaretçi adına istek göndermesini engeller.
export function ayniKaynak(istek) {
  if (istek.headers.get("Origin") !== new URL(istek.url).origin) throw new Hata(403, "Bu istek kabul edilmedi.");
}

// Gizli anahtarlar ilk kullanımda üretilir ve yalnızca veritabanında durur.
const bellek = new Map();
export async function gizli(db, ad, uret = () => rastgele(32)) {
  if (bellek.has(ad)) return bellek.get(ad);
  let v = await db.prepare("SELECT v FROM ayarlar WHERE k = ?").bind(ad).first("v");
  if (!v) {
    await db.prepare("INSERT OR IGNORE INTO ayarlar VALUES (?, ?)").bind(ad, await uret()).run();
    v = await db.prepare("SELECT v FROM ayarlar WHERE k = ?").bind(ad).first("v");
  }
  bellek.set(ad, v); return v;
}
export async function imza(db, metin) {
  const k = await crypto.subtle.importKey("raw", b64coz(await gizli(db, "imza")), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  return b64(await crypto.subtle.sign("HMAC", k, enc.encode(metin)));
}
export function esit(a, b) { // süre ölçerek tahmin edilemeyen karşılaştırma
  const x = enc.encode(a), y = enc.encode(b); let f = x.length ^ y.length;
  for (let i = 0; i < x.length; i++) f |= x[i] ^ (y[i % (y.length || 1)] || 0);
  return f === 0;
}

// Hız sınırı: IP'nin kendisi yazılmaz, imzalı özeti süre bitene kadar durur.
export async function hizSinir(db, istek, ad, enCok, saniye) {
  const ip = istek === null ? "genel" : istek.headers.get("CF-Connecting-IP") || "yerel";
  const pencere = Math.floor(Date.now() / 1000 / saniye), bitis = (pencere + 1) * saniye;
  const k = ad + ":" + (await imza(db, `${ad}|${pencere}|${ip}`)).slice(0, 24);
  const n = await db.prepare("INSERT INTO gecici (anahtar, n, bitis) VALUES (?, 1, ?) ON CONFLICT(anahtar) DO UPDATE SET n = n + 1 RETURNING n").bind(k, bitis).first("n");
  if (n > enCok) throw new Hata(429, "Çok fazla deneme oldu. Lütfen biraz sonra yeniden deneyin.");
}
// Tek kullanımlık kayıt: aynı anahtar ikinci kez gelirse false döner.
export async function birKez(db, anahtar, saniye) {
  const r = await db.prepare("INSERT OR IGNORE INTO gecici (anahtar, bitis) VALUES (?, ?)").bind(anahtar, Math.floor(Date.now() / 1000) + saniye).run();
  return r.meta.changes === 1;
}
export const olay = (db, kullanici, tur, nesne, id, ayrinti) =>
  db.prepare("INSERT INTO olaylar (zaman, kullanici_id, tur, nesne, nesne_id, ayrinti) VALUES (?, ?, ?, ?, ?, ?)").bind(simdi(), kullanici ?? null, tur, nesne ?? null, id ?? null, ayrinti ?? null);

// Metin alanı: denetim karakterlerini atar, uzunluğu sınırlar.
export const metin = (v, enCok, cokSatir = false) => typeof v !== "string" && typeof v !== "number" ? "" :
  String(v).normalize("NFC").replace(cokSatir ? /[\u0000-\u0009\u000B-\u001F\u007F]/g : /[\u0000-\u001F\u007F]+/g, cokSatir ? "" : " ").trim().slice(0, enCok);
export const epostaMi = (s) => /^[^\s@<>()",;:]+@[a-z0-9.-]+\.[a-z]{2,}$/i.test(s) && s.length <= 120;
export const gunMu = (s) => /^\d{4}-\d\d-\d\d$/.test(s) && !isNaN(Date.parse(s));
