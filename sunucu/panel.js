// Panelin API'si. Buraya yalnızca oturumu olan kullanıcı ulaşır (index.js denetler).
import * as V from "../panel/veri.js";
import { Hata, epostaMi, govde, gunMu, json, metin, olay, simdi } from "./ortak.js";
import { cikis, davetYaz } from "./giris.js";
import { abone, acikAnahtar } from "./bildirim.js";
const ASAMA = new Set(V.ASAMALAR.map((a) => a.id)), EKSIK = new Set(V.EKSIKLER.map((e) => e.id));
const ac = (a) => a && ({ ...a, eksikler: JSON.parse(a.eksikler) });
const sahipMi = (k) => { if (k.rol !== "sahip") throw new Hata(403, "Bunu yalnızca sahip yetkisi olan kullanıcı yapabilir."); };
const tamsayi = (v, enCok) => { const n = Math.round(Number(v)); return Number.isFinite(n) && n >= 0 && n <= enCok ? n : null; };

// Gelen alanlardan yalnızca tanınanları alır ve temizler.
function adayTemizle(v) {
  const c = {}; const var_ = (k) => Object.hasOwn(v, k);
  for (const [k, , n] of V.ALANLAR) if (var_(k) && !["eksikler", "puan", "asama", "kazanc", "son_temas", "sonraki_takip"].includes(k)) c[k] = metin(v[k], n, k === "cozum" || k === "takip_notu");
  if (var_("isletme") && !c.isletme) throw new Hata(422, "İşletme adı boş olamaz.", "isletme");
  if (c.sektor && !Object.hasOwn(V.SEKTORLER, c.sektor)) c.sektor = "diger";
  if (c.kaynak && !Object.hasOwn(V.KANALLAR, c.kaynak)) c.kaynak = "diger";
  if (c.telefon) c.telefon = V.telefonDuzelt(c.telefon);
  if (c.instagram) c.instagram = V.instagramDuzelt(c.instagram).slice(0, 40);
  if (c.eposta) { c.eposta = c.eposta.toLowerCase(); if (!epostaMi(c.eposta)) throw new Hata(422, "E-posta adresini kontrol edin.", "eposta"); }
  if (c.web) { if (!/^https?:\/\//i.test(c.web)) c.web = "https://" + c.web; if (!URL.canParse(c.web)) throw new Hata(422, "Site adresini kontrol edin.", "web"); }
  if (var_("eksikler")) c.eksikler = JSON.stringify([...new Set(Array.isArray(v.eksikler) ? v.eksikler : [])].filter((e) => EKSIK.has(e)));
  if (var_("asama")) { if (!ASAMA.has(v.asama)) throw new Hata(422, "Aşama tanınmadı.", "asama"); c.asama = v.asama; }
  for (const k of ["son_temas", "sonraki_takip"]) if (var_(k)) { const g = metin(v[k], 10); if (g && !gunMu(g)) throw new Hata(422, "Tarihi kontrol edin.", k); c[k] = g || null; }
  if (var_("kazanc")) c.kazanc = v.kazanc === "" || v.kazanc === null ? null : tamsayi(v.kazanc, 1e8);
  if (var_("kayip_nedeni")) c.kayip_nedeni = metin(v.kayip_nedeni, 200);
  for (const k of ["yazilmasin", "ileti_onayi"]) if (var_(k)) c[k] = v[k] ? 1 : 0;
  if (var_("puan")) { const p = v.puan === "" || v.puan === null ? null : tamsayi(v.puan, 100); c.puan_elle = p === null ? 0 : 1; if (p !== null) c.puan = p; }
  return c;
}
// Aşama değişince ölçüm tarihleri kendiliğinden yazılır; ilk tarih korunur.
function asamaTarih(eski, c) {
  const g = V.bugun(), a = c.asama; if (!a || a === eski.asama) return;
  const yaz = (k) => { if (!eski[k]) c[k] = g; };
  if (["iletisim", "yanit", "gorusme", "teklif", "kazanildi"].includes(a)) yaz("iletisim_tarihi");
  if (["gorusme", "kazanildi"].includes(a)) yaz("gorusme_tarihi");
  if (a === "teklif") yaz("teklif_tarihi");
  c.kapanis_tarihi = V.KAPALI.includes(a) ? g : null;
  if (V.KAPALI.includes(a) && !Object.hasOwn(c, "sonraki_takip")) c.sonraki_takip = null, c.takip_notu = "";
  if (["iletisim", "yanit", "gorusme", "teklif"].includes(a) && !Object.hasOwn(c, "son_temas")) c.son_temas = g;
}
const guncelle = (db, id, c) => { const k = Object.keys(c); return db.prepare(`UPDATE adaylar SET ${k.map((x) => x + " = ?").join(", ")}, guncelleme = ? WHERE id = ?`).bind(...k.map((x) => c[x]), simdi(), id); };
const adayAl = async (db, id) => { const a = await db.prepare("SELECT * FROM adaylar WHERE id = ?").bind(id).first(); if (!a) throw new Hata(404, "Aday bulunamadı."); return ac(a); };

async function ozetVer(db, gun) {
  const bas = gun ? V.bugun(-gun + 1) : "2000-01-01", b = V.bugun();
  // Olay tarihleri dönem içinde sayılır; böylece "bu ay kaç görüşme" sorusu bugünkü aşamadan etkilenmez.
  const [s, asama, say, sayfa, kanal, satis, takip, yeni, eski] = await db.batch([
    db.prepare(`SELECT COUNT(*) toplam, COALESCE(SUM(substr(olusturma,1,10) >= ?1),0) eklenen, COALESCE(SUM(iletisim_tarihi >= ?1),0) iletisim, COALESCE(SUM(gorusme_tarihi >= ?1),0) gorusme,
      COALESCE(SUM(asama = 'kazanildi' AND kapanis_tarihi >= ?1),0) kazanilan, COALESCE(SUM(asama = 'kaybedildi' AND kapanis_tarihi >= ?1),0) kaybedilen,
      COALESCE(SUM(CASE WHEN asama = 'kazanildi' AND kapanis_tarihi >= ?1 THEN kazanc END),0) gelir, COALESCE(SUM(asama = 'kazanildi' AND kapanis_tarihi >= ?1 AND kazanc > 0),0) gelirli,
      (SELECT COUNT(*) FROM basvurular WHERE substr(olusturma,1,10) >= ?1) basvuru, (SELECT COUNT(*) FROM teklifler WHERE gonderim >= ?1) teklif FROM adaylar`).bind(bas),
    db.prepare("SELECT asama, COUNT(*) n FROM adaylar GROUP BY asama"),
    db.prepare("SELECT COALESCE(SUM(ziyaret_n),0) ziyaret, COALESCE(SUM(sayfa_n),0) sayfa, COALESCE(SUM(CASE WHEN sayfa = '/berber-kuafor' OR sayfa = '/' THEN sayfa_n END),0) hizmet, COALESCE(SUM(CASE WHEN sayfa = '/contact' THEN sayfa_n END),0) form FROM sayac WHERE gun >= ?").bind(bas),
    db.prepare("SELECT sayfa, SUM(sayfa_n) n FROM sayac WHERE gun >= ? GROUP BY sayfa ORDER BY n DESC LIMIT 8").bind(bas),
    db.prepare("SELECT kanal, SUM(ziyaret_n) n FROM sayac WHERE gun >= ? AND kanal <> 'ic' GROUP BY kanal ORDER BY n DESC").bind(bas),
    db.prepare("SELECT COALESCE(NULLIF(kaynak,''),'diger') kaynak, COUNT(*) aday, SUM(asama = 'kazanildi') kazanilan, COALESCE(SUM(CASE WHEN asama = 'kazanildi' THEN kazanc END),0) gelir FROM adaylar WHERE substr(olusturma,1,10) >= ? GROUP BY 1 ORDER BY kazanilan DESC, aday DESC").bind(bas),
    db.prepare("SELECT id, isletme, asama, sonraki_takip, takip_notu, puan FROM adaylar WHERE sonraki_takip IS NOT NULL AND sonraki_takip <= ? AND yazilmasin = 0 ORDER BY sonraki_takip, puan DESC LIMIT 30").bind(b),
    db.prepare("SELECT b.id, b.aday_id, b.ad, b.isletme, b.hizmetler, b.butce, b.olusturma, a.asama FROM basvurular b JOIN adaylar a ON a.id = b.aday_id ORDER BY b.id DESC LIMIT 6"),
    db.prepare("SELECT COUNT(*) n FROM adaylar WHERE asama <> 'kazanildi' AND guncelleme < ?").bind(V.bugun(-365))
  ]);
  return { bugun: b, sayilar: s.results[0], asamalar: Object.fromEntries(asama.results.map((x) => [x.asama, x.n])), site: say.results[0], sayfalar: sayfa.results, kanallar: kanal.results, kaynaklar: satis.results,
    takip: takip.results, basvurular: yeni.results.map((x) => ({ ...x, hizmetler: JSON.parse(x.hizmetler) })), eskiyen: eski.results[0].n };
}

async function listele(db, q) {
  const k = [], d = []; const ek = (s, ...v) => { k.push(s); d.push(...v); };
  const ara = metin(q.get("ara"), 60);
  // Türkçe büyük/küçük harf SQLite'ta eşleşmediği için arama yazıldığı gibi ve baş harfi değişmiş hâliyle denenir.
  if (ara) { const y = [ara, ara.toLocaleLowerCase("tr"), ara.toLocaleUpperCase("tr"), ara[0].toLocaleUpperCase("tr") + ara.slice(1).toLocaleLowerCase("tr")].map((x) => "%" + x.replace(/[%_\\]/g, "\\$&") + "%");
    ek(`(${y.map(() => "isletme || ' ' || COALESCE(kisi,'') || ' ' || COALESCE(ilce,'') || ' ' || COALESCE(instagram,'') || ' ' || COALESCE(telefon,'') LIKE ? ESCAPE '\\'").join(" OR ")})`, ...y); }
  if (ASAMA.has(q.get("asama"))) ek("asama = ?", q.get("asama"));
  if (Object.hasOwn(V.SEKTORLER, q.get("sektor") || "")) ek("sektor = ?", q.get("sektor"));
  if (q.get("takip") === "1") ek("sonraki_takip <= ?", V.bugun());
  if (q.get("eskiyen") === "1") ek("asama <> 'kazanildi' AND guncelleme < ?", V.bugun(-365));
  const nerede = k.length ? " WHERE " + k.join(" AND ") : "", sayfa = tamsayi(q.get("sayfa"), 1000) || 0;
  const sira = { puan: "puan DESC, id DESC", yeni: "id DESC", takip: "sonraki_takip IS NULL, sonraki_takip, puan DESC", ad: "isletme" }[q.get("sira")] || "puan DESC, id DESC";
  const [l, n] = await db.batch([db.prepare(`SELECT * FROM adaylar${nerede} ORDER BY ${sira} LIMIT 50 OFFSET ?`).bind(...d, sayfa * 50), db.prepare("SELECT COUNT(*) n FROM adaylar" + nerede).bind(...d)]);
  return { adaylar: l.results.map(ac), toplam: n.results[0].n };
}

async function iceAktar(db, kul, satirlar) {
  if (!Array.isArray(satirlar) || !satirlar.length || satirlar.length > 200) throw new Hata(422, "Bir seferde en çok 200 satır gönderin.");
  const z = simdi(), iyi = [], hatali = [];
  satirlar.forEach((s, i) => { try {
    const c = adayTemizle({ ...s, isletme: s.isletme || "" }); const eks = JSON.parse(c.eksikler || "[]");
    if (!c.puan_elle) c.puan = V.puanHesapla({ ...c, eksikler: eks });
    asamaTarih({}, c); iyi.push({ kaynak: "arastirma", asama: "yeni", eksikler: "[]", ...c, puan: c.puan || 0, puan_elle: c.puan_elle || 0 });
  } catch (e) { hatali.push({ satir: i, mesaj: e instanceof Hata ? e.message : "Okunamadı" }); } });
  // Telefon, Instagram, e-posta ya da işletme adı + ilçe eşleşirse aynı aday sayılır ve atlanır.
  const alan = ["isletme", "kisi", "sektor", "il", "ilce", "web", "instagram", "telefon", "eposta", "kaynak", "eksikler", "cozum", "puan", "puan_elle", "asama", "son_temas", "sonraki_takip", "takip_notu", "kazanc", "iletisim_tarihi", "gorusme_tarihi", "teklif_tarihi", "kapanis_tarihi"];
  const gorulen = new Set(), tek = iyi.filter((c) => { const a = [c.telefon && "t" + c.telefon, c.instagram && "i" + c.instagram, c.eposta && "e" + c.eposta, "a" + (c.isletme + "|" + (c.ilce || "")).toLocaleLowerCase("tr")].filter(Boolean); if (a.some((x) => gorulen.has(x))) return false; a.forEach((x) => gorulen.add(x)); return true; });
  const j = (a) => `json_extract(j.value, '$.${a}')`;
  const r = await db.prepare(`INSERT INTO adaylar (${alan.join(", ")}, olusturma, guncelleme) SELECT ${alan.map(j).join(", ")}, ?2, ?2 FROM json_each(?1) j WHERE NOT EXISTS (SELECT 1 FROM adaylar a WHERE
    (${j("telefon")} <> '' AND a.telefon = ${j("telefon")}) OR (${j("instagram")} <> '' AND a.instagram = ${j("instagram")}) OR (${j("eposta")} <> '' AND a.eposta = ${j("eposta")}) OR (a.isletme = ${j("isletme")} AND COALESCE(a.ilce,'') = COALESCE(${j("ilce")},''))) RETURNING id`).bind(JSON.stringify(tek), z).all();
  const eklenen = r.results.length;
  await olay(db, kul.id, "csv_ice", null, null, `${eklenen} aday`).run();
  return { eklenen, atlanan: iyi.length - eklenen, hatali };
}

async function disaAktar(db, kul) {
  const { results } = await db.prepare("SELECT * FROM adaylar ORDER BY id").all();
  // = + - @ ile başlayan hücre, Excel'de formül gibi çalışmasın.
  const h = (v) => { let s = String(v ?? ""); if (/^[=+\-@\t\r]/.test(s)) s = "'" + s; return /[";\n\r]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s; };
  const yazi = { sektor: V.SEKTORLER, kaynak: V.KANALLAR, asama: Object.fromEntries(V.ASAMALAR.map((a) => [a.id, a.ad])) }, eks = Object.fromEntries(V.EKSIKLER.map((e) => [e.id, e.ad]));
  const satir = results.map(ac).map((a) => V.ALANLAR.map(([k]) => h(k === "eksikler" ? a.eksikler.map((e) => eks[e] || e).join(", ") : yazi[k] ? yazi[k][a[k]] || a[k] : a[k])).join(";"));
  await olay(db, kul.id, "csv_disa", null, null, `${results.length} aday`).run();
  return new Response("\uFEFF" + [V.ALANLAR.map((a) => a[1]).join(";"), ...satir].join("\r\n"), { headers: { "Content-Type": "text/csv; charset=utf-8", "Content-Disposition": `attachment; filename="vitrudio-adaylar-${V.bugun()}.csv"`, "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff" } });
}

export async function panelApi(istek, env, db, kul, yol) {
  const u = new URL(istek.url), y = istek.method, p = yol.split("/"), id = /^\d{1,9}$/.test(p[1] || "") ? +p[1] : null;
  const v = y === "POST" ? await govde(istek, p[1] === "ice" ? 400000 : 20000) : {};
  const t = y + " " + p[0] + (p[1] ? "/" + (id ? ":id" : p[1]) : "") + (p[2] ? "/" + p[2] : "");

  switch (t) {
    case "GET ben": return json({ ad: kul.ad, rol: kul.rol, id: kul.id, bildirim: await acikAnahtar(db) });
    case "POST cikis": return cikis(istek, db);
    case "GET ozet": return json(await ozetVer(db, { "30": 30, "90": 90, "365": 365 }[u.searchParams.get("gun")] || 0));
    case "GET bildirim": { // servis çalışanı okur; yalnızca sayı döner
      const r = await db.prepare("SELECT (SELECT COUNT(*) FROM adaylar WHERE asama = 'yeni' AND basvurdu = 1) yeni, (SELECT COUNT(*) FROM adaylar WHERE sonraki_takip <= ? AND yazilmasin = 0) takip").bind(V.bugun()).first();
      return json(r); }
    case "POST bildirim": await abone(db, kul.id, String(v.adres || "")); return json({ tamam: true });

    case "GET adaylar": return json(await listele(db, u.searchParams));
    case "GET adaylar/disa": sahipMi(kul); return disaAktar(db, kul);
    case "POST adaylar/ice": return json(await iceAktar(db, kul, v.satirlar));
    case "POST adaylar": {
      const c = { asama: "yeni", eksikler: "[]", ...adayTemizle({ ...v, isletme: v.isletme || "" }) };
      if (!c.puan_elle) c.puan = V.puanHesapla({ ...c, eksikler: JSON.parse(c.eksikler) });
      asamaTarih({}, c);
      const ayni = await db.prepare("SELECT id, isletme FROM adaylar WHERE (telefon <> '' AND telefon = ?1) OR (instagram <> '' AND instagram = ?2) OR (eposta <> '' AND eposta = ?3) LIMIT 1").bind(c.telefon || "", c.instagram || "", c.eposta || "").first();
      if (ayni) throw new Hata(409, `Bu iletişim bilgisi zaten kayıtlı: ${ayni.isletme}`, "ayni:" + ayni.id);
      const k = Object.keys(c), z = simdi();
      const yid = await db.prepare(`INSERT INTO adaylar (${k.join(", ")}, olusturma, guncelleme) VALUES (${k.map(() => "?").join(", ")}, ?, ?) RETURNING id`).bind(...k.map((x) => c[x]), z, z).first("id");
      await olay(db, kul.id, "aday_eklendi", "aday", yid).run();
      return json({ id: yid }, 201); }
    case "GET adaylar/:id": {
      const [a, b, n, te, ta, o] = await db.batch([
        db.prepare("SELECT * FROM adaylar WHERE id = ?").bind(id), db.prepare("SELECT * FROM basvurular WHERE aday_id = ? ORDER BY id DESC").bind(id),
        db.prepare("SELECT n.*, k.ad kim FROM notlar n LEFT JOIN kullanicilar k ON k.id = n.kullanici_id WHERE aday_id = ? ORDER BY n.id DESC").bind(id),
        db.prepare("SELECT * FROM teklifler WHERE aday_id = ? ORDER BY id DESC").bind(id),
        db.prepare("SELECT t.*, k.ad onaylayan FROM taslaklar t LEFT JOIN kullanicilar k ON k.id = t.onaylayan_id WHERE aday_id = ? ORDER BY t.id DESC").bind(id),
        db.prepare("SELECT o.zaman, o.tur, o.ayrinti, k.ad kim FROM olaylar o LEFT JOIN kullanicilar k ON k.id = o.kullanici_id WHERE nesne = 'aday' AND nesne_id = ? ORDER BY o.id DESC LIMIT 30").bind(id)]);
      if (!a.results[0]) throw new Hata(404, "Aday bulunamadı.");
      return json({ aday: ac(a.results[0]), basvurular: b.results.map((x) => ({ ...x, hizmetler: JSON.parse(x.hizmetler) })), notlar: n.results, teklifler: te.results.map((x) => ({ ...x, kalemler: JSON.parse(x.kalemler) })), taslaklar: ta.results, olaylar: o.results }); }
    case "POST adaylar/:id": {
      const eski = await adayAl(db, id), c = adayTemizle(v);
      if (!Object.keys(c).length) return json({ aday: eski });
      asamaTarih(eski, c);
      const yeni = { ...eski, ...c, eksikler: c.eksikler ? JSON.parse(c.eksikler) : eski.eksikler };
      if (!yeni.puan_elle) c.puan = V.puanHesapla(yeni);
      const is = [guncelle(db, id, c)];
      if (c.asama && c.asama !== eski.asama) is.push(olay(db, kul.id, "asama", "aday", id, `${eski.asama} > ${c.asama}`));
      else is.push(olay(db, kul.id, "guncellendi", "aday", id, Object.keys(c).filter((k) => k !== "puan" && k !== "puan_elle").join(", ")));
      await db.batch(is); return json({ aday: await adayAl(db, id) }); }
    case "POST adaylar/:id/sil": // KVKK silme isteği: aday, başvuruları, notları, teklifleri ve taslakları birlikte silinir
      sahipMi(kul); await adayAl(db, id);
      await db.batch([...["taslaklar", "teklifler", "notlar", "basvurular"].map((x) => db.prepare(`DELETE FROM ${x} WHERE aday_id = ?`).bind(id)), db.prepare("DELETE FROM olaylar WHERE nesne = 'aday' AND nesne_id = ?").bind(id), db.prepare("DELETE FROM adaylar WHERE id = ?").bind(id), olay(db, kul.id, "aday_silindi")]);
      return json({ tamam: true });

    case "POST adaylar/:id/not": {
      const m = metin(v.metin, 3000, true), tur = ["not", "gorusme", "arama", "mesaj"].includes(v.tur) ? v.tur : "not"; if (!m) throw new Hata(422, "Notu yazın.", "metin");
      await adayAl(db, id);
      const is = [db.prepare("INSERT INTO notlar (aday_id, tur, metin, kullanici_id, olusturma) VALUES (?, ?, ?, ?, ?)").bind(id, tur, m, kul.id, simdi())];
      if (tur !== "not") is.push(guncelle(db, id, { son_temas: V.bugun() }));
      await db.batch(is); return json({ tamam: true }, 201); }

    case "POST adaylar/:id/teklif": case "POST teklifler/:id": {
      const yeni = t.endsWith("/teklif"), eski = yeni ? null : await db.prepare("SELECT * FROM teklifler WHERE id = ?").bind(id).first();
      if (yeni) await adayAl(db, id); else if (!eski) throw new Hata(404, "Teklif bulunamadı.");
      const aday = yeni ? id : eski.aday_id, z = simdi(), g = V.bugun();
      if (!yeni && v.durum) {
        const gecer = { taslak: ["gonderildi"], gonderildi: ["kabul", "ret"], ret: ["gonderildi"], kabul: [] }[eski.durum];
        if (!gecer.includes(v.durum)) throw new Hata(409, "Teklif bu duruma geçemez.");
        const a = await adayAl(db, aday), c = { asama: v.durum === "gonderildi" ? "teklif" : v.durum === "kabul" ? "kazanildi" : a.asama };
        if (v.durum === "gonderildi") c.sonraki_takip = V.bugun(3), c.takip_notu = "Teklif için dönüş yapın";
        if (v.durum === "kabul") c.kazanc = (a.asama === "kazanildi" ? a.kazanc || 0 : 0) + eski.toplam;
        if (v.durum === "ret") c.sonraki_takip = g, c.takip_notu = "Teklif reddedildi: kapatın ya da yeni kapsam önerin";
        asamaTarih(a, c);
        await db.batch([db.prepare("UPDATE teklifler SET durum = ?, gonderim = CASE WHEN ?1 = 'gonderildi' THEN ? ELSE gonderim END, guncelleme = ? WHERE id = ?").bind(v.durum, g, z, id), guncelle(db, aday, c), olay(db, kul.id, "teklif_" + v.durum, "aday", aday, eski.baslik)]);
        return json({ tamam: true });
      }
      if (eski && eski.durum !== "taslak") throw new Hata(409, "Gönderilmiş teklif değiştirilmez. Yeni bir teklif açın.");
      const baslik = metin(v.baslik, 120), kosullar = metin(v.kosullar, 1500, true), gecerlilik = metin(v.gecerlilik, 10);
      const kalemler = (Array.isArray(v.kalemler) ? v.kalemler : []).slice(0, 30).map((k) => ({ ad: metin(k?.ad, 200), tutar: tamsayi(k?.tutar, 1e8) })).filter((k) => k.ad);
      if (!baslik) throw new Hata(422, "Teklifin başlığını yazın.", "baslik");
      if (!kalemler.length || kalemler.some((k) => k.tutar === null)) throw new Hata(422, "Her kalemin adını ve tutarını yazın.", "kalemler");
      if (gecerlilik && !gunMu(gecerlilik)) throw new Hata(422, "Geçerlilik tarihini kontrol edin.", "gecerlilik");
      const d = [baslik, JSON.stringify(kalemler), kalemler.reduce((x, k) => x + k.tutar, 0), gecerlilik || null, kosullar, z];
      const tid = yeni ? await db.prepare("INSERT INTO teklifler (baslik, kalemler, toplam, gecerlilik, kosullar, guncelleme, aday_id, kullanici_id, olusturma) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?) RETURNING id").bind(...d, aday, kul.id, z).first("id")
        : (await db.prepare("UPDATE teklifler SET baslik = ?, kalemler = ?, toplam = ?, gecerlilik = ?, kosullar = ?, guncelleme = ? WHERE id = ?").bind(...d, id).run(), id);
      return json({ id: tid }, yeni ? 201 : 200); }

    case "POST adaylar/:id/taslak": {
      const a = await adayAl(db, id);
      if (a.yazilmasin) throw new Hata(409, "Bu işletme mesaj istemiyor. Taslak hazırlanmadı.");
      if (!Object.hasOwn(V.TASLAK_TUR, v.tur) || !Object.hasOwn(V.TASLAK_KANAL, v.kanal)) throw new Hata(422, "Taslak türünü seçin.");
      const te = v.tur.startsWith("teklif") ? await db.prepare("SELECT * FROM teklifler WHERE aday_id = ? ORDER BY id DESC LIMIT 1").bind(id).first() : null;
      if (v.tur.startsWith("teklif") && !te) throw new Hata(409, "Önce bu aday için bir teklif hazırlayın.");
      const m = V.taslakYaz(v.tur, a, kul.ad, te);
      const tid = await db.prepare("INSERT INTO taslaklar (aday_id, tur, kanal, metin, kullanici_id, olusturma) VALUES (?, ?, ?, ?, ?, ?) RETURNING id").bind(id, v.tur, v.kanal, m, kul.id, simdi()).first("id");
      return json({ id: tid }, 201); }
    case "POST taslaklar/:id": {
      const x = await db.prepare("SELECT * FROM taslaklar WHERE id = ?").bind(id).first(); if (!x) throw new Hata(404, "Taslak bulunamadı.");
      const a = await adayAl(db, x.aday_id);
      if (x.durum === "gonderildi") throw new Hata(409, "Gönderilmiş mesaj değiştirilmez.");
      if (v.islem === "sil") { await db.prepare("DELETE FROM taslaklar WHERE id = ?").bind(id).run(); return json({ tamam: true }); }
      if (v.islem === "kaydet") { // metin değişince onay düşer
        const m = metin(v.metin, 4000, true); if (!m) throw new Hata(422, "Mesaj boş olamaz.");
        await db.prepare("UPDATE taslaklar SET metin = ?, durum = 'taslak', onaylayan_id = NULL, onay = NULL WHERE id = ?").bind(m, id).run(); return json({ tamam: true }); }
      if (a.yazilmasin) throw new Hata(409, "Bu işletme mesaj istemiyor.");
      if (v.islem === "onayla") { await db.batch([db.prepare("UPDATE taslaklar SET durum = 'onaylandi', onaylayan_id = ?, onay = ? WHERE id = ?").bind(kul.id, simdi(), id), olay(db, kul.id, "taslak_onay", "aday", a.id, V.TASLAK_TUR[x.tur])]); return json({ tamam: true }); }
      if (v.islem === "gonderildi") {
        if (x.durum !== "onaylandi") throw new Hata(409, "Önce mesajı onaylayın.");
        const c = { son_temas: V.bugun(), sonraki_takip: V.bugun(3), takip_notu: "Yanıt geldi mi?" };
        if (["yeni", "inceleniyor", "oncelikli", "takip"].includes(a.asama)) c.asama = "yanit";
        asamaTarih(a, c);
        await db.batch([db.prepare("UPDATE taslaklar SET durum = 'gonderildi', gonderim = ? WHERE id = ?").bind(simdi(), id), guncelle(db, a.id, c), olay(db, kul.id, "mesaj_gonderildi", "aday", a.id, V.TASLAK_KANAL[x.kanal])]);
        return json({ tamam: true }); }
      throw new Hata(400, "Geçersiz işlem."); }

    case "GET ekip": {
      const [k, c] = await db.batch([db.prepare("SELECT id, ad, rol, aktif FROM kullanicilar ORDER BY id"), db.prepare("SELECT id, kullanici_id, cihaz, olusturma, son FROM anahtarlar ORDER BY olusturma")]);
      return json({ kullanicilar: k.results.map((x) => ({ ...x, cihazlar: c.results.filter((y) => y.kullanici_id === x.id) })) }); }
    case "POST ekip": { // yeni kişi ya da kendi yeni cihazı için davet
      if (v.kendim) return json({ davet: await davetYaz(db, { kullanici_id: kul.id }, 1) });
      sahipMi(kul); const ad = metin(v.ad, 60); if (!ad) throw new Hata(422, "Kişinin adını yazın.", "ad");
      await olay(db, kul.id, "davet", "kullanici", null, ad).run();
      return json({ davet: await davetYaz(db, { ad, rol: v.rol === "sahip" ? "sahip" : "uye" }) }); }
    case "POST ekip/:id": { // erişimi kapat ya da aç
      sahipMi(kul); if (id === kul.id) throw new Hata(409, "Kendi erişiminizi kapatamazsınız.");
      const is = [db.prepare("UPDATE kullanicilar SET aktif = ? WHERE id = ?").bind(v.aktif ? 1 : 0, id), olay(db, kul.id, v.aktif ? "erisim_acildi" : "erisim_kapatildi", "kullanici", id)];
      if (!v.aktif) is.push(db.prepare("DELETE FROM oturumlar WHERE kullanici_id = ?").bind(id), db.prepare("DELETE FROM abonelikler WHERE kullanici_id = ?").bind(id));
      await db.batch(is); return json({ tamam: true }); }
    case "POST cihaz/sil": {
      const c = await db.prepare("SELECT kullanici_id, (SELECT COUNT(*) FROM anahtarlar b WHERE b.kullanici_id = a.kullanici_id) n FROM anahtarlar a WHERE id = ?").bind(String(v.id)).first();
      if (!c) throw new Hata(404, "Cihaz bulunamadı."); if (c.kullanici_id !== kul.id) sahipMi(kul);
      if (c.kullanici_id === kul.id && c.n < 2) throw new Hata(409, "Bu tek cihazınız. Önce başka bir cihaz ekleyin.");
      await db.batch([db.prepare("DELETE FROM anahtarlar WHERE id = ?").bind(String(v.id)), db.prepare("DELETE FROM oturumlar WHERE kullanici_id = ?").bind(c.kullanici_id), olay(db, kul.id, "cihaz_silindi", "kullanici", c.kullanici_id)]);
      return json({ tamam: true, cikis: c.kullanici_id === kul.id }); }
  }
  throw new Hata(404, "Bulunamadı.");
}
