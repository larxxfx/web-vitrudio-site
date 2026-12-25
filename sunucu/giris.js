// Panele giriş: şifre yok, geçiş anahtarı (WebAuthn) var. Kayıt yalnızca tek kullanımlık davetle olur.
import { Hata, b64, b64coz, esit, govde, hizSinir, json, metin, olay, ozet, rastgele, simdi } from "./ortak.js";
const enc = new TextEncoder(), OTURUM = 14 * 86400, CEREZ = "__Host-oturum";
const sn = () => Math.floor(Date.now() / 1000);

export async function oturumBul(istek, db) {
  const t = (istek.headers.get("Cookie") || "").split(/;\s*/).find((c) => c.startsWith(CEREZ + "="))?.slice(CEREZ.length + 1);
  if (!t || t.length > 100) return null;
  return db.prepare("SELECT k.id, k.ad, k.rol FROM oturumlar o JOIN kullanicilar k ON k.id = o.kullanici_id WHERE o.ozet = ? AND o.bitis > ? AND k.aktif = 1").bind(await ozet(t), sn()).first();
}
async function oturumAc(db, id) {
  const t = rastgele(32);
  await db.batch([
    db.prepare("INSERT INTO oturumlar VALUES (?, ?, ?, ?)").bind(await ozet(t), id, simdi(), sn() + OTURUM),
    olay(db, id, "giris", "kullanici", id)]);
  return { "Set-Cookie": `${CEREZ}=${t}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=${OTURUM}` };
}
export async function cikis(istek, db) {
  const t = (istek.headers.get("Cookie") || "").match(/__Host-oturum=([\w-]+)/)?.[1];
  if (t) await db.prepare("DELETE FROM oturumlar WHERE ozet = ?").bind(await ozet(t)).run();
  return json({ tamam: true }, 200, { "Set-Cookie": `${CEREZ}=; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=0` });
}

export async function davetYaz(db, { kullanici_id = null, ad = null, rol = null }, saat = 48) {
  const t = rastgele(32);
  await db.prepare("INSERT INTO davetler VALUES (?, ?, ?, ?, ?)").bind(await ozet(t), kullanici_id, ad, rol, sn() + saat * 3600).run();
  return t;
}
const davetBul = async (db, t) => {
  const d = typeof t === "string" && t.length < 100 && await db.prepare("SELECT d.*, k.ad AS kad FROM davetler d LEFT JOIN kullanicilar k ON k.id = d.kullanici_id WHERE d.ozet = ? AND d.bitis > ?").bind(await ozet(t), sn()).first();
  if (!d) throw new Hata(410, "Bu davet kullanılmış ya da süresi dolmuş. Yeni bir davet isteyin.");
  return d;
};

async function soru(db, tur) {
  const c = rastgele(32);
  await db.prepare("INSERT INTO gecici (anahtar, veri, bitis) VALUES (?, ?, ?)").bind("soru:" + c, tur, sn() + 300).run();
  return c;
}
// Tarayıcının imzaladığı cevabı denetler: doğru soru, doğru site, kullanıcı doğrulaması yapılmış.
async function denetle(istek, db, v, tur) {
  const ham = b64coz(v.istemci), c = JSON.parse(new TextDecoder().decode(ham)), u = new URL(istek.url);
  if (c.type !== (tur === "kayit" ? "webauthn.create" : "webauthn.get") || c.origin !== u.origin || c.crossOrigin === true) throw new Hata(400, "Doğrulama başarısız.");
  const r = await db.prepare("DELETE FROM gecici WHERE anahtar = ? AND veri = ? AND bitis > ? RETURNING anahtar").bind("soru:" + c.challenge, tur, sn()).first();
  if (!r) throw new Hata(400, "Sürenin dolduğu görünüyor. Yeniden deneyin.");
  const a = b64coz(v.dogrulayici);
  if (a.length < 37 || b64(a.slice(0, 32)) !== await ozet(u.hostname)) throw new Hata(400, "Doğrulama başarısız.");
  if ((a[32] & 5) !== 5) throw new Hata(400, "Yüz, parmak izi ya da cihaz şifresi doğrulanmadı.");
  return { a, ham, sayac: new DataView(a.buffer, a.byteOffset).getUint32(33) };
}
const al = (alg) => alg === -7 ? [{ name: "ECDSA", namedCurve: "P-256" }, { name: "ECDSA", hash: "SHA-256" }] : alg === -257 ? [{ name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, "RSASSA-PKCS1-v1_5"] : null;
function derCoz(d) { // DER imzayı WebCrypto'nun beklediği r||s biçimine çevirir
  let i = d[1] & 0x80 ? 3 : 2; const c = new Uint8Array(64);
  for (const son of [32, 64]) {
    if (d[i] !== 2) throw new Error("der");
    let n = d[i + 1], b = d.slice(i + 2, i + 2 + n); i += 2 + n;
    while (b.length > 32 && b[0] === 0) b = b.slice(1);
    if (b.length > 32) throw new Error("der");
    c.set(b, son - b.length);
  }
  return c;
}

export async function girisApi(istek, env, db, yol) {
  const u = new URL(istek.url);
  await hizSinir(db, istek, "giris", 40, 600);
  const v = await govde(istek);

  if (yol === "kurulum") { // yalnızca hiç geçiş anahtarı yokken çalışır
    await hizSinir(db, istek, "kurulum", 5, 3600);
    const k = env.KURULUM_ANAHTARI || "";
    if (k.length < 20 || await db.prepare("SELECT 1 x FROM anahtarlar LIMIT 1").first()) throw new Hata(403, "Kurulum kapalı.");
    if (!esit(await ozet(String(v.anahtar || "")), await ozet(k))) throw new Hata(403, "Kurulum anahtarı yanlış.");
    const ad = metin(v.ad, 60); if (!ad) throw new Hata(422, "Adınızı yazın.", "ad");
    return json({ davet: await davetYaz(db, { ad, rol: "sahip" }, 1) });
  }
  if (yol === "kayit-baslat") {
    const d = await davetBul(db, v.davet);
    return json({ ad: d.kad || d.ad, secenek: { challenge: await soru(db, "kayit"), rp: { id: u.hostname, name: "VİTRUDİO Panel" }, user: { id: rastgele(16), name: d.kad || d.ad, displayName: d.kad || d.ad } } });
  }
  if (yol === "kayit-bitir") {
    const d = await davetBul(db, v.davet), { a, sayac } = await denetle(istek, db, v, "kayit");
    const n = (a[53] << 8) | a[54];
    if (!(a[32] & 64) || b64(a.slice(55, 55 + n)) !== v.id || !al(v.alg)) throw new Hata(400, "Bu cihazın anahtarı desteklenmiyor.");
    await crypto.subtle.importKey("spki", b64coz(v.acik), al(v.alg)[0], false, ["verify"]);
    if (!(await db.prepare("DELETE FROM davetler WHERE ozet = ? RETURNING ozet").bind(d.ozet).first())) throw new Hata(410, "Bu davet kullanılmış.");
    const id = d.kullanici_id || await db.prepare("INSERT INTO kullanicilar (ad, rol, olusturma) VALUES (?, ?, ?) RETURNING id").bind(d.ad, d.rol, simdi()).first("id");
    await db.batch([
      db.prepare("INSERT INTO anahtarlar (id, kullanici_id, acik_anahtar, alg, sayac, cihaz, olusturma) VALUES (?, ?, ?, ?, ?, ?, ?)").bind(v.id, id, v.acik, v.alg, sayac, metin(v.cihaz, 60), simdi()),
      olay(db, id, "cihaz_eklendi", "kullanici", id, metin(v.cihaz, 60))]);
    return json({ tamam: true }, 200, await oturumAc(db, id));
  }
  if (yol === "baslat") {
    const kurulu = !!(await db.prepare("SELECT 1 x FROM anahtarlar LIMIT 1").first());
    return json({ kurulu, secenek: { challenge: await soru(db, "giris"), rpId: u.hostname } });
  }
  if (yol === "bitir") {
    const { a, ham, sayac } = await denetle(istek, db, v, "giris");
    const k = await db.prepare("SELECT a.*, k.aktif FROM anahtarlar a JOIN kullanicilar k ON k.id = a.kullanici_id WHERE a.id = ?").bind(String(v.id)).first();
    let dogru = false;
    if (k && k.aktif) {
      const [tur, islem] = al(k.alg), veri = new Uint8Array([...a, ...new Uint8Array(await crypto.subtle.digest("SHA-256", ham))]);
      const im = b64coz(v.imza);
      try { dogru = await crypto.subtle.verify(islem, await crypto.subtle.importKey("spki", b64coz(k.acik_anahtar), tur, false, ["verify"]), k.alg === -7 ? derCoz(im) : im, veri); } catch {}
    }
    if (!dogru || (sayac > 0 && sayac <= k.sayac)) throw new Hata(401, "Bu cihaz tanınmadı.");
    await db.prepare("UPDATE anahtarlar SET sayac = ?, son = ? WHERE id = ?").bind(sayac, simdi(), k.id).run();
    return json({ tamam: true }, 200, await oturumAc(db, k.kullanici_id));
  }
  throw new Hata(404, "Bulunamadı.");
}
