// Proje planlayıcıdan gelen başvuru. Tarayıcıdaki denetime güvenmez, her alan burada yeniden denetlenir.
import { BUTCELER, HIZMETLER, KANALLAR, SEKTORLER, ZAMANLAR, bugun, puanHesapla, telefonDuzelt } from "../panel/veri.js";
import { Hata, ayniKaynak, birKez, epostaMi, esit, govde, hizSinir, imza, json, metin, olay, simdi } from "./ortak.js";
import { bildir } from "./bildirim.js";
export const METIN_SURUMU = "2026-12"; // gizlilik metni değişince artırın

export async function formKodu(istek, db) {
  await hizSinir(db, istek, "form", 200, 3600);
  const t = Date.now().toString(36);
  return json({ kod: `${t}.${await imza(db, "form|" + t)}` });
}
async function kodDenetle(db, kod) {
  const [t, i] = String(kod || "").split("."), yas = Date.now() - parseInt(t, 36);
  if (!i || !esit(i, await imza(db, "form|" + t)) || !(yas < 24 * 3600e3)) throw new Hata(400, "Form uzun süre açık kalmış. Sayfayı yenileyip yeniden gönderin.");
  if (yas < 3000) throw new Hata(400, "Lütfen bilgileri kontrol edip yeniden gönderin.");
}

export async function basvur(istek, env, ctx, db) {
  ayniKaynak(istek);
  const v = await govde(istek);
  if (metin(v.site_adresi, 200)) return json({ tamam: true, no: null }); // gizli tuzak alan: yalnızca botlar doldurur
  await kodDenetle(db, v.kod);

  const hizmetler = [...new Set(Array.isArray(v.hizmetler) ? v.hizmetler : [])].filter((h) => Object.hasOwn(HIZMETLER, h));
  const sec = (s, d) => Object.hasOwn(s, d) ? d : null;
  const b = {
    aciklama: metin(v.aciklama, 2000, true), butce: sec(BUTCELER, v.butce), zaman: sec(ZAMANLAR, v.zaman), ad: metin(v.ad, 80), isletme: metin(v.isletme, 120),
    telefon: telefonDuzelt(metin(v.telefon, 30)), eposta: metin(v.eposta, 120).toLowerCase(), sektor: sec(SEKTORLER, v.sektor), il: metin(v.il, 40), ilce: metin(v.ilce, 40),
    kanal: sec(KANALLAR, v.kanal) || "form", ileti: v.ileti_onayi === true ? 1 : 0
  };
  if (!hizmetler.length) throw new Hata(422, "En az bir hizmet seçin.", "hizmetler");
  if (b.aciklama.length < 10) throw new Hata(422, "Projenizi birkaç kelimeyle anlatın.", "aciklama");
  if (!b.butce) throw new Hata(422, "Yaklaşık bütçenizi seçin. Bilmiyorsanız \"Henüz bilmiyorum\" da olur.", "butce");
  if (!b.ad) throw new Hata(422, "Adınızı yazın.", "ad");
  if (!b.telefon && !b.eposta) throw new Hata(422, "Size ulaşabilmemiz için telefon ya da e-posta yazın.", "telefon");
  if (b.telefon && (b.telefon.length < 10 || b.telefon.length > 15)) throw new Hata(422, "Telefon numarasını kontrol edin.", "telefon");
  if (b.eposta && !epostaMi(b.eposta)) throw new Hata(422, "E-posta adresini kontrol edin.", "eposta");

  await hizSinir(db, istek, "basvuru", 10, 3600);
  await hizSinir(db, null, "basvuru-gun", 300, 86400);
  // Aynı form ikinci kez gelirse (çift dokunma, kopan bağlantı) yeni kayıt açılmaz.
  if (!(await birKez(db, "form:" + v.kod, 86400))) return json({ tamam: true, no: null });

  try { return await kaydet(db, ctx, b, hizmetler); }
  catch (e) { await db.prepare("DELETE FROM gecici WHERE anahtar = ?").bind("form:" + v.kod).run().catch(() => {}); throw e; } // kayıt olmadıysa yeniden gönderilebilsin
}

async function kaydet(db, ctx, b, hizmetler) {
  const z = simdi(), gun = bugun();
  const eski = await db.prepare("SELECT id, asama, eksikler, telefon, eposta, instagram, sektor, puan_elle, puan FROM adaylar WHERE (telefon <> '' AND telefon = ?1) OR (eposta <> '' AND eposta = ?2) ORDER BY id DESC LIMIT 1").bind(b.telefon, b.eposta).first();
  let id = eski?.id;
  if (eski) {
    const puan = eski.puan_elle ? eski.puan : puanHesapla({ ...eski, eksikler: JSON.parse(eski.eksikler), basvurdu: true });
    await db.prepare(`UPDATE adaylar SET basvurdu = 1, puan = ?, ileti_onayi = MAX(ileti_onayi, ?), asama = CASE WHEN asama = 'kaybedildi' THEN 'yeni' ELSE asama END,
      kapanis_tarihi = CASE WHEN asama = 'kaybedildi' THEN NULL ELSE kapanis_tarihi END, sonraki_takip = ?, takip_notu = 'Yeni başvuru geldi', guncelleme = ? WHERE id = ?`).bind(puan, b.ileti, gun, z, id).run();
  } else {
    id = await db.prepare(`INSERT INTO adaylar (isletme, kisi, sektor, il, ilce, telefon, eposta, kaynak, puan, basvurdu, ileti_onayi, sonraki_takip, takip_notu, olusturma, guncelleme)
      VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 1, ?, ?, 'Yeni başvuru: ilk dönüşü yapın', ?, ?) RETURNING id`)
      .bind(b.isletme || b.ad, b.ad, b.sektor, b.il, b.ilce, b.telefon, b.eposta, b.kanal, puanHesapla({ telefon: b.telefon, eposta: b.eposta, sektor: b.sektor, basvurdu: true }), b.ileti, gun, z, z).first("id");
  }
  const no = await db.prepare(`INSERT INTO basvurular (aday_id, hizmetler, aciklama, butce, zaman, ad, isletme, telefon, eposta, sektor, il, ilce, kanal, ileti_onayi, metin_surumu, olusturma)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?) RETURNING id`)
    .bind(id, JSON.stringify(hizmetler), b.aciklama, b.butce, b.zaman, b.ad, b.isletme, b.telefon, b.eposta, b.sektor, b.il, b.ilce, b.kanal, b.ileti, METIN_SURUMU, z).first("id");
  await olay(db, null, "basvuru", "aday", id, "Site formu").run();
  ctx.waitUntil(bildir(db).catch(() => {}));
  return json({ tamam: true, no: "V-" + String(no).padStart(4, "0") });
}
