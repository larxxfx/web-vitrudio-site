// VİTRUDİO CRM ekranları. Veri her açılışta sunucudan gelir, cihazda saklanmaz. Sayfaya yazılar yalnızca metin olarak eklenir.
import * as V from "./veri.js";
const ana = document.getElementById("ana"), asamaAd = Object.fromEntries(V.ASAMALAR.map((a) => [a.id, a.ad]));
let ben = null;

// h("p", { class: "x", onclick }, "yazı", altÖğe)
function h(ad, oz = {}, ...cocuk) {
  const e = document.createElement(ad);
  for (const [k, v] of Object.entries(oz || {})) {
    if (v === false || v === null || v === undefined) continue;
    if (k.startsWith("on")) e.addEventListener(k.slice(2), v); else if (k === "value" || k === "checked" || k === "selected" || k === "hidden" || k === "disabled") e[k] = v; else e.setAttribute(k, v);
  }
  e.append(...cocuk.flat(3).filter((c) => c !== null && c !== undefined && c !== false)); return e;
}
let bilgiZ;
function bilgi(yazi, hata) { document.querySelector(".bilgi")?.remove(); const e = h("div", { class: "bilgi" + (hata ? " hata" : ""), role: hata ? "alert" : "status" }, yazi); document.body.append(e); clearTimeout(bilgiZ); bilgiZ = setTimeout(() => e.remove(), hata ? 6000 : 2200); }
async function api(yol, v) {
  let r; try { r = await fetch("/api/panel/" + yol, v === undefined ? {} : { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(v) }); } catch { throw new Error("Bağlantı yok. İnternetinizi kontrol edin."); }
  if (r.status === 401) { location.replace("/panel/giris"); throw new Error("Oturum kapandı."); }
  const c = await r.json().catch(() => ({})); if (!r.ok) throw Object.assign(new Error(c.hata || "Bir sorun oluştu."), { alan: c.alan, kod: r.status }); return c;
}
// Düğme işi: çift dokunmayı engeller, hatayı gösterir.
const yap = (f) => async (o) => { const d = o?.currentTarget; if (d?.disabled) return; if (d && "disabled" in d) d.disabled = true; try { await f(o); } catch (e) { bilgi(e.message, true); } finally { if (d && "disabled" in d) d.disabled = false; } };
const dg = (yazi, f, sinif = "") => h("button", { type: "button", class: "dg " + sinif, onclick: yap(f) }, yazi);
const rozet = (a, ad) => h("span", { class: "rozet " + a }, ad || asamaAd[a] || a);
const secim = (o, secili, ek = {}, bos) => h("select", ek, bos !== undefined && h("option", { value: "" }, bos), Object.entries(o).map(([k, v]) => h("option", { value: k, selected: k === secili }, v)));
const alan = (ad, e, sinif = "") => h("label", { class: "a " + sinif }, ad, e);
const tarih = (z) => z ? new Date(z).toLocaleDateString("tr-TR", { day: "numeric", month: "short", year: "numeric", timeZone: "Europe/Istanbul" }) : "";
const yuzde = (a, b) => b ? "%" + (100 * a / b).toLocaleString("tr-TR", { maximumFractionDigits: 1 }) : "–";
const baslik = (yazi, ...sag) => h("div", { class: "bas" }, h("h1", {}, yazi), h("div", { class: "satir yazma" }, sag));
const takipYaz = (g) => { const b = V.bugun(); return !g ? "" : g < b ? h("span", { class: "gec" }, "Gecikti: " + V.gunYaz(g)) : g === b ? h("b", {}, "Bugün") : V.gunYaz(g); };
const git = (y) => { location.hash = y; };

// ---------- Bugün ----------
async function bugunEkrani(q) {
  const gun = q.get("gun") || "30", o = await api("ozet?gun=" + gun), s = o.sayilar, z = o.site;
  const say = (ad, n, alt) => h("div", {}, h("dt", {}, ad), h("dd", {}, typeof n === "number" ? n.toLocaleString("tr-TR") : n), alt && h("small", {}, alt));
  const enCok = Math.max(1, ...V.ASAMALAR.map((a) => o.asamalar[a.id] || 0));
  return [
    baslik("Bugün", h("a", { class: "dg", href: "#/yeni" }, "Aday ekle")),
    h("div", { class: "izgara" },
      h("section", { class: "kutu" }, h("h2", {}, "Takip edilecekler"), o.takip.length ? h("ul", { class: "liste" }, o.takip.map((t) => h("li", {},
        h("div", {}, h("a", { class: "ad", href: "#/aday/" + t.id }, t.isletme), h("div", { class: "ince" }, t.takip_notu || asamaAd[t.asama])),
        h("div", { class: "satir" }, h("span", { class: "ince" }, takipYaz(t.sonraki_takip)), dg("3 gün ertele", async () => { await api("adaylar/" + t.id, { sonraki_takip: V.bugun(3) }); await ciz(); }, "ikincil kucuk"))))) : h("p", { class: "bos" }, "Bugün için bekleyen takip yok.")),
      h("section", { class: "kutu" }, h("h2", {}, "Son başvurular"), o.basvurular.length ? h("ul", { class: "liste" }, o.basvurular.map((b) => h("li", {},
        h("div", {}, h("a", { class: "ad", href: "#/aday/" + b.aday_id }, b.isletme || b.ad), h("div", { class: "ince" }, b.hizmetler.map((x) => V.HIZMETLER[x]).join(", ") + (b.butce ? " · " + V.BUTCELER[b.butce] : ""))),
        h("div", { class: "satir" }, h("span", { class: "ince" }, tarih(b.olusturma)), rozet(b.asama))))) : h("p", { class: "bos" }, "Henüz başvuru yok. Siteden gelen başvurular burada görünür."))),
    h("div", { class: "bas", style: null }, h("h2", {}, "Satış ölçümü"), secim({ 30: "Son 30 gün", 90: "Son 90 gün", 365: "Son 1 yıl", 0: "Tüm zamanlar" }, gun, { "aria-label": "Dönem", onchange: (e) => git("#/?gun=" + e.target.value) })),
    h("dl", { class: "sayilar" }, say("Toplam aday", s.toplam, `${s.eklenen} yeni bu dönemde`), say("Başvuru", s.basvuru), say("Görüşme", s.gorusme), say("Gönderilen teklif", s.teklif), say("Kazanılan", s.kazanilan, V.tl(s.gelir)), say("Kaybedilen", s.kaybedilen)),
    h("dl", { class: "sayilar" }, say("Ziyaret", z.ziyaret, "Dışarıdan gelen açılış"), say("Hizmet sayfaları", z.hizmet, "Ana sayfa ve berber sayfası"), say("Başvuru dönüşümü", yuzde(s.basvuru, z.ziyaret), "Başvuru / ziyaret"), say("Teklif dönüşümü", yuzde(s.kazanilan, s.teklif), "Kazanılan / teklif"), say("Müşteri başına gelir", s.gelirli ? V.tl(Math.round(s.gelir / s.gelirli)) : "–")),
    h("div", { class: "izgara" },
      h("section", { class: "kutu" }, h("h2", {}, "Aşamalar"), V.ASAMALAR.map((a) => { const n = o.asamalar[a.id] || 0, i = h("i"); i.style.width = 100 * n / enCok + "%"; return h("p", {}, h("a", { class: "satir", href: "#/adaylar?asama=" + a.id }, h("span", {}, a.ad), h("span", {}, String(n))), h("span", { class: "cubuk", hidden: !n }, i)); })),
      h("section", { class: "kutu" }, h("h2", {}, "Satış kanalları"), o.kaynaklar.length ? h("div", { class: "kaydir" }, h("table", { class: "tablo" }, h("tr", {}, ["Kanal", "Aday", "Kazanılan", "Gelir"].map((x, i) => h("th", { class: i ? "sayi" : "" }, x))), o.kaynaklar.map((k) => h("tr", {}, h("td", {}, V.KANALLAR[k.kaynak] || k.kaynak), h("td", { class: "sayi" }, String(k.aday)), h("td", { class: "sayi" }, String(k.kazanilan)), h("td", { class: "sayi" }, V.tl(k.gelir)))))) : h("p", { class: "bos" }, "Bu dönemde aday yok.")),
      h("section", { class: "kutu" }, h("h2", {}, "En çok açılan sayfalar"), o.sayfalar.length ? h("ul", { class: "liste" }, o.sayfalar.map((x) => h("li", {}, x.sayfa, h("span", {}, x.n.toLocaleString("tr-TR"))))) : h("p", { class: "bos" }, "Sayaç henüz veri toplamadı.")),
      h("section", { class: "kutu" }, h("h2", {}, "Ziyaretin geldiği yer"), o.kanallar.length ? h("ul", { class: "liste" }, o.kanallar.map((x) => h("li", {}, V.KANALLAR[x.kanal] || x.kanal, h("span", {}, x.n.toLocaleString("tr-TR"))))) : h("p", { class: "bos" }, "Sayaç henüz veri toplamadı."))),
    o.eskiyen > 0 && h("p", { class: "kutu ince" }, `${o.eskiyen} aday bir yıldır hareketsiz. `, h("a", { href: "#/adaylar?eskiyen=1" }, "Gözden geçirip silin"))
  ];
}

// ---------- Aday listesi ----------
async function adaylarEkrani(q) {
  const v = await api("adaylar?" + q), sf = +(q.get("sayfa") || 0);
  const degis = (k, d) => { d ? q.set(k, d) : q.delete(k); if (k !== "sayfa") q.delete("sayfa"); git("#/adaylar?" + q); };
  return [
    baslik("Adaylar", h("a", { class: "dg ikincil", href: "#/csv" }, "CSV"), h("a", { class: "dg", href: "#/yeni" }, "Aday ekle")),
    h("form", { class: "alanlar kutu", onsubmit: (e) => { e.preventDefault(); degis("ara", e.target.ara.value.trim()); } },
      alan("Ara", h("input", { name: "ara", type: "search", value: q.get("ara") || "", placeholder: "İşletme, kişi, ilçe, telefon", enterkeyhint: "search" })),
      alan("Aşama", secim(asamaAd, q.get("asama"), { onchange: (e) => degis("asama", e.target.value) }, "Tümü")),
      alan("Sektör", secim(V.SEKTORLER, q.get("sektor"), { onchange: (e) => degis("sektor", e.target.value) }, "Tümü")),
      alan("Sıralama", secim({ puan: "Öncelik puanı", takip: "Takip tarihi", yeni: "En yeni", ad: "İşletme adı" }, q.get("sira") || "puan", { onchange: (e) => degis("sira", e.target.value) }))),
    h("section", { class: "kutu" }, v.adaylar.length ? h("div", { class: "kaydir" }, h("table", { class: "tablo" },
      h("tr", {}, h("th", {}, "İşletme"), h("th", { class: "sayi" }, "Puan"), h("th", {}, "Aşama"), h("th", {}, "Sonraki takip"), h("th", { class: "dar-gizle" }, "Kaynak")),
      v.adaylar.map((a) => h("tr", { class: "git", onclick: (e) => { if (!e.target.closest("a")) git("#/aday/" + a.id); } },
        h("td", {}, h("a", { href: "#/aday/" + a.id }, a.isletme), h("div", { class: "ince" }, [V.SEKTORLER[a.sektor], a.ilce, a.il].filter(Boolean).join(", "))),
        h("td", { class: "sayi" }, String(a.puan)), h("td", {}, rozet(a.asama)), h("td", {}, a.yazilmasin ? "Mesaj istemiyor" : takipYaz(a.sonraki_takip)), h("td", { class: "dar-gizle" }, V.KANALLAR[a.kaynak] || ""))))) : h("p", { class: "bos" }, q.size ? "Bu süzgece uyan aday yok." : "Henüz aday yok. Tek tek ekleyebilir ya da CSV dosyası yükleyebilirsiniz."),
      v.toplam > 50 && h("div", { class: "satir" }, sf > 0 && dg("Önceki", () => degis("sayfa", String(sf - 1)), "ikincil kucuk"), h("span", { class: "ince" }, `${sf * 50 + 1}–${Math.min(v.toplam, sf * 50 + 50)} / ${v.toplam}`), (sf + 1) * 50 < v.toplam && dg("Sonraki", () => degis("sayfa", String(sf + 1)), "ikincil kucuk")))
  ];
}

// ---------- Satış hattı ----------
async function hatEkrani() {
  const v = await Promise.all(V.ASAMALAR.map((a) => api("adaylar?sira=puan&asama=" + a.id)));
  const tasi = async (id, asama) => { try { await api("adaylar/" + id, { asama }); bilgi(asamaAd[asama]); } catch (e) { bilgi(e.message, true); } await ciz(); };
  return [baslik("Satış hattı", h("a", { class: "dg", href: "#/yeni" }, "Aday ekle")), h("div", { class: "hat", tabindex: "0", role: "region", "aria-label": "Aşamalar, yana kaydırın" }, V.ASAMALAR.map((a, i) => {
    const k = h("section", { ondragover: (e) => { e.preventDefault(); k.classList.add("uzerinde"); }, ondragleave: () => k.classList.remove("uzerinde"), ondrop: (e) => { e.preventDefault(); k.classList.remove("uzerinde"); const id = +e.dataTransfer.getData("text/plain"); if (id) tasi(id, a.id); } },
      h("h2", {}, a.ad, h("span", {}, String(v[i].toplam))),
      v[i].adaylar.map((x) => h("article", { draggable: "true", ondragstart: (e) => e.dataTransfer.setData("text/plain", String(x.id)) }, h("a", { href: "#/aday/" + x.id, draggable: "false" }, x.isletme), h("div", { class: "ince" }, `Puan ${x.puan}`, x.ilce ? ` · ${x.ilce}` : ""), x.sonraki_takip && h("div", { class: "ince" }, takipYaz(x.sonraki_takip)),
        secim(asamaAd, x.asama, { "aria-label": x.isletme + " aşaması", onchange: (e) => tasi(x.id, e.target.value) }))),
      v[i].toplam > 50 && h("a", { href: "#/adaylar?asama=" + a.id }, "Tümünü gör"));
    return k;
  }))];
}

// ---------- Yeni aday ----------
function yeniEkrani() {
  const f = h("form", { class: "kutu", onsubmit: (e) => e.preventDefault() }, h("div", { class: "alanlar" },
    alan("İşletme adı", h("input", { name: "isletme", required: "", maxlength: "120" }), "tam"), alan("Sektör", secim(V.SEKTORLER, "berber", { name: "sektor" })), alan("Kaynak", secim(V.KANALLAR, "arastirma", { name: "kaynak" })),
    alan("Şehir", h("input", { name: "il", value: "İstanbul" })), alan("İlçe", h("input", { name: "ilce" })), alan("Telefon", h("input", { name: "telefon", type: "tel" })), alan("Instagram", h("input", { name: "instagram", placeholder: "@kullanici", autocapitalize: "none" })),
    alan("Web sitesi", h("input", { name: "web", inputmode: "url", autocapitalize: "none" })), alan("E-posta", h("input", { name: "eposta", type: "email" }))),
    h("p", { class: "ince" }, "Yalnızca işletmenin herkese açık iletişim bilgilerini yazın."),
    dg("Adayı kaydet", async () => { try { const r = await api("adaylar", Object.fromEntries(new FormData(f))); git("#/aday/" + r.id); } catch (e) { f.elements[e.alan]?.focus(); throw e; } }));
  return [baslik("Yeni aday"), f];
}

// ---------- Aday sayfası ----------
async function adayEkrani(q, id) {
  const v = await api("adaylar/" + id), a = v.aday;
  const kaydet = async (c) => { try { await api("adaylar/" + id, c); bilgi("Kaydedildi"); } catch (e) { bilgi(e.message, true); } };
  const yazi = (k, ad, ek = {}, sinif) => alan(ad, h(ek.cok ? "textarea" : "input", { name: k, value: a[k] ?? "", ...ek, cok: null, onchange: (e) => kaydet({ [k]: e.target.value }) }), sinif);
  const yenile = (f) => async () => { await f(); await ciz(); };
  const wa = a.telefon && !a.yazilmasin;

  const teklifFormu = (t) => {
    const kutu = h("div"), kalemEkle = (k = {}) => kutu.append(h("div", { class: "kalem" }, h("input", { "aria-label": "Kalem", placeholder: "Örneğin: Vitrin paketi", value: k.ad || "" }), h("input", { "aria-label": "Tutar (TL)", inputmode: "numeric", placeholder: "TL", value: k.tutar ?? "" }), h("button", { type: "button", class: "duz", "aria-label": "Kalemi sil", onclick: (e) => e.currentTarget.parentNode.remove() }, "Sil")));
    (t?.kalemler || [{}]).forEach(kalemEkle);
    const b = h("input", { value: t?.baslik || "Web sitesi", maxlength: "120" }), g = h("input", { type: "date", value: t?.gecerlilik || V.bugun(14) }), k = h("textarea", { value: t?.kosullar ?? "Ödeme: yarısı başlangıçta, yarısı site yayına girmeden önce.\nAlan adı işletmenin adına alınır, yıllık ücretini işletme öder." });
    return h("div", { class: "mesaj" }, alan("Başlık", b), h("p", { class: "ince" }, "Kalemler ve tutarları"), kutu, h("button", { type: "button", class: "duz", onclick: () => kalemEkle() }, "Kalem ekle"), alan("Geçerlilik", g), alan("Koşullar", k),
      dg("Teklifi kaydet", yenile(() => api(t ? "teklifler/" + t.id : `adaylar/${id}/teklif`, { baslik: b.value, gecerlilik: g.value, kosullar: k.value, kalemler: [...kutu.children].map((s) => { const [x, y] = s.querySelectorAll("input"); return { ad: x.value, tutar: y.value.replace(/[^\d,]/g, "").replace(",", ".") || "x" }; }) }))));
  };
  const teklifYeri = h("div");
  const taslakKarti = (t) => {
    const m = h("textarea", { value: t.metin, "aria-label": "Mesaj", disabled: t.durum === "gonderildi" }), is = (islem, ek) => api("taslaklar/" + t.id, { islem, ...ek }), onay = t.durum === "onaylandi";
    const ac = t.kanal === "whatsapp" ? wa && ["WhatsApp'ta aç", `https://wa.me/${a.telefon}?text=${encodeURIComponent(t.metin)}`] : t.kanal === "eposta" ? a.eposta && ["E-postada aç", `mailto:${a.eposta}?subject=${encodeURIComponent("VİTRUDİO: " + a.isletme)}&body=${encodeURIComponent(t.metin)}`] : a.instagram && ["Instagram'ı aç", `https://www.instagram.com/${encodeURIComponent(a.instagram)}/`];
    return h("div", { class: "mesaj" }, h("div", { class: "satir" }, h("b", {}, `${V.TASLAK_TUR[t.tur]}, ${V.TASLAK_KANAL[t.kanal]}`), rozet(t.durum, V.TASLAK_DURUM[t.durum]), t.onaylayan && h("span", { class: "ince" }, "Onaylayan: " + t.onaylayan)), m,
      t.durum !== "gonderildi" && h("div", { class: "satir" },
        !onay && dg("Kontrol ettim, onayla", yenile(async () => { if (m.value !== t.metin) await is("kaydet", { metin: m.value }); await is("onayla"); }), "kucuk"),
        onay && ac && h("a", { class: "dg kucuk", href: ac[1], target: "_blank", rel: "noopener" }, ac[0]),
        onay && dg("Metni kopyala", async () => { await navigator.clipboard.writeText(t.metin); bilgi("Kopyalandı"); }, "ikincil kucuk"),
        onay && dg("Gönderdim", yenile(() => is("gonderildi")), "ikincil kucuk"),
        dg("Değişikliği kaydet", yenile(() => is("kaydet", { metin: m.value })), "ikincil kucuk"), dg("Sil", yenile(() => is("sil")), "ikincil kucuk")));
  };
  const tur = secim(V.TASLAK_TUR, v.teklifler.length ? "teklif" : a.iletisim_tarihi ? "takip" : "ilk"), kanal = secim(V.TASLAK_KANAL, a.telefon ? "whatsapp" : a.eposta ? "eposta" : "instagram"), notM = h("textarea", { "aria-label": "Not" }), notT = secim({ not: "Not", gorusme: "Görüşme", arama: "Telefon", mesaj: "Mesajlaşma" }, "not", { "aria-label": "Tür" });

  return [
    h("div", { class: "bas" }, h("div", {}, h("a", { class: "ince", href: "#/adaylar" }, "Adaylar"), h("h1", {}, a.isletme), h("div", { class: "satir" }, rozet(a.asama), h("span", { class: "ince" }, `Puan ${a.puan}`), a.sonraki_takip && takipYaz(a.sonraki_takip))),
      h("div", { class: "satir" }, wa && h("a", { class: "dg ikincil", href: "tel:+" + a.telefon }, "Ara"), h("a", { class: "dg ikincil", href: "#/rapor/" + id }, "Fırsat raporu"))),
    a.yazilmasin ? h("p", { class: "uyari" }, "Bu işletme mesaj istemiyor. Taslak ve hatırlatma kapalı.") : null,
    h("div", { class: "sutun" }, h("div", {},
      h("section", { class: "kutu" }, h("h2", {}, "Satış"), h("div", { class: "alanlar" },
        alan("Aşama", secim(asamaAd, a.asama, { onchange: async (e) => { await kaydet({ asama: e.target.value }); await ciz(); } })), yazi("puan", "Öncelik puanı (boşsa hesaplanır)", { inputmode: "numeric", value: a.puan_elle ? a.puan : "", placeholder: String(a.puan) }),
        yazi("son_temas", "Son iletişim", { type: "date" }), yazi("sonraki_takip", "Sonraki takip", { type: "date" }), yazi("takip_notu", "Takipte ne yapılacak", {}, "tam"),
        h("div", { class: "satir tam" }, [[1, "Yarın"], [3, "3 gün"], [7, "1 hafta"], [30, "1 ay"]].map(([g, y]) => dg(y, yenile(() => api("adaylar/" + id, { sonraki_takip: V.bugun(g) })), "ikincil kucuk")), a.sonraki_takip && dg("Takvime ekle", () => takvim(a), "ikincil kucuk")),
        yazi("kazanc", "Satış tutarı (TL)", { inputmode: "numeric" }), a.asama === "kaybedildi" && yazi("kayip_nedeni", "Kaybetme nedeni"))),
      h("section", { class: "kutu" }, h("h2", {}, "İşletme"), h("div", { class: "alanlar" }, yazi("isletme", "İşletme adı", {}, "tam"), yazi("kisi", "Yetkili"), alan("Sektör", secim(V.SEKTORLER, a.sektor, { onchange: (e) => kaydet({ sektor: e.target.value }) }, "Seçin")), yazi("il", "Şehir"), yazi("ilce", "İlçe"), yazi("telefon", "Telefon", { type: "tel" }), yazi("eposta", "E-posta", { type: "email" }), yazi("instagram", "Instagram", { autocapitalize: "none" }), yazi("web", "Web sitesi", { inputmode: "url", autocapitalize: "none" }), alan("Kaynak", secim(V.KANALLAR, a.kaynak, { onchange: (e) => kaydet({ kaynak: e.target.value }) }, "Seçin"))),
        h("div", { class: "satir" }, a.web && h("a", { href: a.web, target: "_blank", rel: "noopener noreferrer" }, "Siteyi aç"), a.instagram && h("a", { href: "https://www.instagram.com/" + encodeURIComponent(a.instagram) + "/", target: "_blank", rel: "noopener noreferrer" }, "Instagram'ı aç")),
        h("label", { class: "sec" }, h("input", { type: "checkbox", checked: !!a.yazilmasin, onchange: async (e) => { await kaydet({ yazilmasin: e.target.checked }); await ciz(); } }), "Mesaj istemiyor"),
        h("p", { class: "ince" }, a.ileti_onayi ? "Kampanya mesajı için formda izin verdi." : "Kampanya mesajı için izin vermedi.")),
      h("section", { class: "kutu" }, h("h2", {}, "Dijital eksikler"), h("p", { class: "ince" }, "Yalnızca kendiniz görüp doğruladıklarınızı işaretleyin; rapor ve mesaj bunlardan hazırlanır."),
        V.EKSIKLER.map((e) => h("label", { class: "sec" }, h("input", { type: "checkbox", name: "eksik", value: e.id, checked: a.eksikler.includes(e.id), onchange: async (o) => { await kaydet({ eksikler: [...o.target.closest("section").querySelectorAll("[name=eksik]:checked")].map((x) => x.value) }); } }), e.ad)),
        yazi("cozum", "Sunulabilecek çözüm", { cok: 1 }))),
      h("div", {},
        v.basvurular.map((b) => h("section", { class: "kutu" }, h("h2", {}, "Başvuru V-" + String(b.id).padStart(4, "0")), h("p", { class: "ince" }, [tarih(b.olusturma), b.hizmetler.map((x) => V.HIZMETLER[x]).join(", "), V.BUTCELER[b.butce], V.ZAMANLAR[b.zaman]].filter(Boolean).join(" · ")), h("p", { class: "not" }, b.aciklama), h("p", { class: "ince" }, [b.ad, b.telefon && "+" + b.telefon, b.eposta].filter(Boolean).join(" · ")))),
        h("section", { class: "kutu" }, h("h2", {}, "Mesaj taslakları"), a.yazilmasin ? h("p", { class: "bos" }, "Bu işletme mesaj istemiyor.") : h("div", { class: "alanlar" }, alan("Tür", tur), alan("Kanal", kanal), h("div", { class: "tam" }, dg("Taslak hazırla", yenile(() => api(`adaylar/${id}/taslak`, { tur: tur.value, kanal: kanal.value }))))), h("p", { class: "ince" }, "Panel hiçbir mesajı kendisi göndermez. Siz okuyup onaylar, kendi uygulamanızdan gönderirsiniz."), v.taslaklar.map(taslakKarti)),
        h("section", { class: "kutu" }, h("h2", {}, "Teklifler"), v.teklifler.map((t) => h("div", { class: "mesaj" }, h("div", { class: "satir" }, h("b", {}, t.baslik), h("span", {}, V.tl(t.toplam)), rozet(t.durum, V.TEKLIF_DURUM[t.durum])), h("div", { class: "satir" }, h("a", { class: "dg ikincil kucuk", href: `#/teklif/${id}/${t.id}` }, "Belgeyi aç"),
          t.durum === "taslak" && dg("Düzenle", () => teklifYeri.replaceChildren(teklifFormu(t)), "ikincil kucuk"), (t.durum === "taslak" || t.durum === "ret") && dg("Gönderdim", yenile(() => api("teklifler/" + t.id, { durum: "gonderildi" })), "ikincil kucuk"),
          t.durum === "gonderildi" && [dg("Kabul edildi", yenile(() => api("teklifler/" + t.id, { durum: "kabul" })), "kucuk"), dg("Reddedildi", yenile(() => api("teklifler/" + t.id, { durum: "ret" })), "ikincil kucuk")]))), teklifYeri, h("p", {}, dg("Yeni teklif", () => teklifYeri.replaceChildren(teklifFormu()), "ikincil"))),
        h("section", { class: "kutu" }, h("h2", {}, "Notlar"), notM, h("div", { class: "satir" }, notT, dg("Notu ekle", yenile(() => api(`adaylar/${id}/not`, { metin: notM.value, tur: notT.value })))), v.notlar.map((n) => h("div", { class: "not" }, n.metin, h("small", {}, [n.kim, tarih(n.olusturma)].filter(Boolean).join(", "))))),
        h("section", { class: "kutu" }, h("details", {}, h("summary", {}, "İşlem geçmişi"), v.olaylar.map((o) => h("p", { class: "ince" }, `${tarih(o.zaman)} · ${o.kim || "Site"} · ${OLAY[o.tur] || o.tur}${o.tur === "asama" ? ": " + o.ayrinti.split(" > ").map((x) => asamaAd[x] || x).join(" → ") : ""}`))),
          ben.rol === "sahip" && h("p", {}, dg("Adayı ve bütün kayıtlarını sil", async () => { if (!confirm(`${a.isletme} ve bütün notları, teklifleri, başvuruları kalıcı olarak silinsin mi?`)) return; await api(`adaylar/${id}/sil`, {}); git("#/adaylar"); }, "ikincil kucuk")))))
  ];
}
const OLAY = { asama: "Aşama", guncellendi: "Bilgiler güncellendi", aday_eklendi: "Eklendi", basvuru: "Başvuru geldi", taslak_onay: "Mesaj onaylandı", mesaj_gonderildi: "Mesaj gönderildi", teklif_gonderildi: "Teklif gönderildi", teklif_kabul: "Teklif kabul edildi", teklif_ret: "Teklif reddedildi" };
function indir(ad, tur, icerik) { const u = URL.createObjectURL(new Blob([icerik], { type: tur })); h("a", { href: u, download: ad }).click(); setTimeout(() => URL.revokeObjectURL(u), 5000); }
function takvim(a) {
  const g = a.sonraki_takip.replace(/-/g, ""), y = (s) => String(s || "").replace(/([\\;,])/g, "\\$1").replace(/\n/g, "\\n");
  indir("takip.ics", "text/calendar", ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//VITRUDIO//Panel//TR", "BEGIN:VEVENT", `UID:aday-${a.id}-${g}@vitrudio.com`, `DTSTAMP:${g}T060000Z`, `DTSTART:${g}T070000Z`, `DTEND:${g}T071500Z`, "SUMMARY:" + y("Takip: " + a.isletme), "DESCRIPTION:" + y(a.takip_notu), "BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:Takip", "TRIGGER:PT0M", "END:VALARM", "END:VEVENT", "END:VCALENDAR"].join("\r\n"));
}

// ---------- Yazdırılan belgeler ----------
const belgeBas = (id) => h("div", { class: "satir yazma", style: null }, h("a", { class: "dg ikincil", href: "#/aday/" + id }, "Adaya dön"), dg("Yazdır ya da PDF kaydet", () => window.print()));
const belge = (id, tarihi, ...ic) => [belgeBas(id), h("br"), h("article", { class: "belge" }, h("header", {}, h("b", {}, "VİTRUDİO"), h("span", { class: "ince" }, tarihi)), ...ic)];
async function raporEkrani(q, id) {
  const { aday: a } = await api("adaylar/" + id), e = V.EKSIKLER.filter((x) => a.eksikler.includes(x.id)).sort((x, y) => y.agirlik - x.agirlik);
  return belge(id, V.gunYaz(V.bugun()), h("h1", {}, a.isletme), h("p", { class: "ince" }, "Dijital fırsat raporu" + ([a.ilce, a.il].filter(Boolean).length ? ", " + [a.ilce, a.il].filter(Boolean).join(", ") : "")),
    e.length ? [h("h2", {}, "Gördüklerimiz"), h("ul", {}, e.map((x) => h("li", {}, h("b", {}, x.ad), x.etki))), h("h2", {}, "Önerimiz"), h("ul", {}, e.map((x) => h("li", {}, x.cozum + "."))), a.cozum && h("p", {}, a.cozum)] : h("p", { class: "uyari yazma" }, "Bu adayda henüz eksik işaretlenmemiş. Raporun dolması için aday sayfasında gördüklerinizi işaretleyin."),
    h("footer", {}, "Bu rapor, işletmenin herkese açık sayfalarına bakılarak elle hazırlanmıştır.\nvitrudio.com"));
}
async function teklifEkrani(q, id, tid) {
  const { aday: a, teklifler } = await api("adaylar/" + id), t = teklifler.find((x) => x.id === +tid); if (!t) throw new Error("Teklif bulunamadı.");
  return belge(id, tarih(t.gonderim ? t.gonderim + "T12:00:00Z" : t.olusturma), h("h1", {}, t.baslik), h("p", { class: "ince" }, `Teklif T-${String(t.id).padStart(4, "0")}, ${a.isletme}${a.kisi ? ", " + a.kisi : ""}`), h("br"),
    h("table", { class: "tablo" }, h("tr", {}, h("th", {}, "Kapsam"), h("th", { class: "sayi" }, "Tutar")), t.kalemler.map((k) => h("tr", {}, h("td", {}, k.ad), h("td", { class: "sayi" }, V.tl(k.tutar)))), h("tr", { class: "toplam" }, h("td", {}, "Toplam"), h("td", { class: "sayi" }, V.tl(t.toplam)))),
    t.gecerlilik && h("p", {}, `Bu teklif ${V.gunYaz(t.gecerlilik)} tarihine kadar geçerlidir.`), h("footer", {}, t.kosullar || ""));
}

// ---------- CSV ----------
function csvOku(m) {
  m = m.replace(/^\uFEFF/, ""); const ilk = m.split(/\r?\n/, 1)[0], ay = (ilk.match(/;/g) || []).length >= (ilk.match(/,/g) || []).length ? ";" : ","; const s = [[]]; let h_ = "", t = false;
  for (let i = 0; i < m.length; i++) { const c = m[i]; if (t) { if (c === '"') { if (m[i + 1] === '"') { h_ += '"'; i++; } else t = false; } else h_ += c; } else if (c === '"' && !h_) t = true; else if (c === ay) { s.at(-1).push(h_); h_ = ""; } else if (c === "\n") { s.at(-1).push(h_.replace(/\r$/, "")); h_ = ""; s.push([]); } else h_ += c; }
  s.at(-1).push(h_.replace(/\r$/, "")); return s.filter((x) => x.some((y) => y.trim()));
}
const sade = (s) => String(s).toLocaleLowerCase("tr").replace(/ı/g, "i").normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^a-z0-9]/g, "");
const ES = { isletme: ["isletme", "isletmeadi", "firma", "ad", "name"], kisi: ["yetkili", "kisi"], il: ["sehir", "il", "city"], ilce: ["ilce", "district"], web: ["website", "websitesi", "site", "web"], telefon: ["telefon", "phone", "tel", "gsm"], eposta: ["eposta", "email", "mail"], instagram: ["instagram", "ig"] };
function cevir(o, m) { const s = sade(m); return Object.keys(o).find((k) => sade(k) === s || sade(o[k]) === s) || ""; }
function csvEkrani() {
  const sonuc = h("div"), d = h("input", { type: "file", accept: ".csv,text/csv", "aria-label": "CSV dosyası", onchange: yap(async () => {
    const f = d.files[0]; if (!f) return; if (f.size > 2e6) throw new Error("Dosya 2 MB'den büyük. Parçalara bölün.");
    const b = await f.arrayBuffer(); let m; try { m = new TextDecoder("utf-8", { fatal: true }).decode(b); } catch { m = new TextDecoder("windows-1254").decode(b); }
    const [bas, ...s] = csvOku(m), es = bas.map((x) => V.ALANLAR.find(([k, ad]) => sade(ad) === sade(x) || (ES[k] || []).includes(sade(x)))?.[0]);
    if (!es.includes("isletme")) throw new Error("\"İşletme adı\" sütunu bulunamadı. Örnek dosyadaki başlıkları kullanın.");
    const satir = s.map((x) => { const o = {}; es.forEach((k, i) => { const y = (x[i] || "").trim().replace(/^'(?=[=+\-@])/, ""); if (!k || !y) return;
      if (k === "sektor") o[k] = cevir(V.SEKTORLER, y) || "diger"; else if (k === "kaynak") o[k] = cevir(V.KANALLAR, y) || "diger"; else if (k === "asama") o[k] = cevir(asamaAd, y) || "yeni";
      else if (k === "eksikler") o[k] = y.split(",").map((e) => V.EKSIKLER.find((z) => sade(z.ad) === sade(e) || z.id === e.trim())?.id).filter(Boolean); else if (k !== "puan") o[k] = y; }); return o; });
    sonuc.replaceChildren(h("section", { class: "kutu" }, h("h2", {}, `${satir.length} satır okundu`), h("p", { class: "ince" }, "Tanınan sütunlar: " + V.ALANLAR.filter(([k]) => es.includes(k)).map((x) => x[1]).join(", ") + ". İlk satırlar:"),
      h("div", { class: "kaydir" }, h("table", { class: "tablo" }, h("tr", {}, ["İşletme", "İlçe", "Telefon", "Instagram"].map((x) => h("th", {}, x))), satir.slice(0, 5).map((x) => h("tr", {}, ["isletme", "ilce", "telefon", "instagram"].map((k) => h("td", {}, x[k] || "")))))),
      h("p", {}, dg("Adayları ekle", async (o) => { const t = { eklenen: 0, atlanan: 0, hatali: [] };
        for (let i = 0; i < satir.length; i += 200) { const r = await api("adaylar/ice", { satirlar: satir.slice(i, i + 200) }); t.eklenen += r.eklenen; t.atlanan += r.atlanan; t.hatali.push(...r.hatali.map((x) => ({ satir: x.satir + i + 2, mesaj: x.mesaj }))); }
        sonuc.replaceChildren(h("section", { class: "kutu", role: "status" }, h("h2", {}, `${t.eklenen} aday eklendi`), h("p", {}, `${t.atlanan} satır zaten kayıtlı olduğu için atlandı, ${t.hatali.length} satır okunamadı.`), t.hatali.slice(0, 20).map((x) => h("p", { class: "ince" }, `Satır ${x.satir}: ${x.mesaj}`)), h("a", { class: "dg", href: "#/adaylar" }, "Adayları gör"))); }))));
  }) });
  return [baslik("CSV"), h("div", { class: "izgara" },
    h("section", { class: "kutu" }, h("h2", {}, "İçe aktar"), h("p", { class: "ince" }, "Excel'de \"CSV\" olarak kaydedilmiş dosyayı seçin. Aynı telefon, Instagram ya da e-posta ikinci kez eklenmez."), h("p", {}, d), h("button", { type: "button", class: "duz", onclick: () => indir("vitrudio-ornek.csv", "text/csv", "\uFEFFİşletme adı;Yetkili;Sektör;Şehir;İlçe;Web sitesi;Instagram;Telefon;E-posta;Kaynak;Dijital eksikler\r\nÖrnek Berber;;Berber;İstanbul;Kadıköy;;ornekberber;;;Kendi araştırmamız;Web sitesi yok, Online randevu yok\r\n") }, "Örnek dosyayı indir")),
    h("section", { class: "kutu" }, h("h2", {}, "Dışa aktar"), h("p", { class: "ince" }, "Bütün adaylar Excel'de açılan tek dosyada iner. Dosyada kişisel bilgi olur; işiniz bitince silin."), ben.rol === "sahip" ? h("a", { class: "dg", href: "/api/panel/adaylar/disa", download: "" }, "CSV indir") : h("p", { class: "ince" }, "Dışa aktarmayı yalnızca sahip yetkisi olan kişi yapabilir."))), h("br"), sonuc];
}

// ---------- Ayarlar ----------
async function ayarlarEkrani() {
  const { kullanicilar } = await api("ekip"), ad = h("input", { maxlength: "60" }), rol = secim({ sahip: "Sahip: her şey", uye: "Üye: silme ve dışa aktarma hariç" }, "sahip"), yer = h("div");
  const goster = (d, y) => { const u = location.origin + "/panel/giris#" + d; yer.replaceChildren(h("div", { class: "mesaj" }, h("b", {}, y), h("input", { readonly: "", value: u, "aria-label": "Davet bağlantısı", onfocus: (e) => e.target.select() }), h("br"), dg("Bağlantıyı kopyala", async () => { await navigator.clipboard.writeText(u); bilgi("Kopyalandı"); }, "kucuk"), h("p", { class: "ince" }, "Bağlantı tek kullanımlık. Yalnızca o kişiye gönderin."))); };
  return [baslik("Ayarlar", dg("Çıkış yap", async () => { await api("cikis", {}); location.replace("/panel/giris"); }, "ikincil")),
    h("div", { class: "izgara" }, h("section", { class: "kutu" }, h("h2", {}, "Ekip ve cihazlar"), h("ul", { class: "liste" }, kullanicilar.map((k) => h("li", {}, h("div", {}, h("b", {}, k.ad), h("div", { class: "ince" }, (k.rol === "sahip" ? "Sahip" : "Üye") + (k.aktif ? "" : ", erişimi kapalı")),
        k.cihazlar.map((c) => h("div", { class: "satir ince" }, `${c.cihaz || "Cihaz"}, son giriş ${tarih(c.son || c.olusturma)}`, (ben.rol === "sahip" || k.id === ben.id) && h("button", { type: "button", class: "duz", onclick: yap(async () => { if (!confirm("Bu cihaz bir daha giriş yapamasın mı?")) return; const r = await api("cihaz/sil", { id: c.id }); if (r.cikis) location.replace("/panel/giris"); else await ciz(); }) }, "Kaldır")))),
        ben.rol === "sahip" && k.id !== ben.id && dg(k.aktif ? "Erişimi kapat" : "Erişimi aç", async () => { await api("ekip/" + k.id, { aktif: !k.aktif }); await ciz(); }, "ikincil kucuk")))),
      h("p", {}, dg("Kendi yeni cihazımı ekle", async () => goster((await api("ekip", { kendim: true })).davet, "Yeni cihazınızda açın (1 saat geçerli)"), "ikincil")),
      ben.rol === "sahip" && h("div", {}, h("h3", {}, "Kişi davet et"), alan("Adı", ad), alan("Yetki", rol), h("p", {}, dg("Davet bağlantısı oluştur", async () => goster((await api("ekip", { ad: ad.value, rol: rol.value })).davet, `${ad.value} için davet (48 saat geçerli)`)))), yer),
    h("section", { class: "kutu" }, h("h2", {}, "Bildirim"), h("p", { class: "ince" }, "Yeni başvuru gelince ve sabah 09.00'da takip varsa bu cihaza bildirim gelir. İçinde müşteri bilgisi yazmaz. iPhone ve iPad'de önce paneli Ana Ekran'a ekleyip oradan açın."),
      h("p", {}, dg("Bu cihazda bildirimleri aç", async () => { if (!("PushManager" in window)) throw new Error("Bu tarayıcıda bildirim yok. iPhone ve iPad'de paneli Ana Ekran'dan açın."); if (await Notification.requestPermission() !== "granted") throw new Error("Bildirim izni verilmedi.");
        const s = await navigator.serviceWorker.register("/panel/sw.js", { scope: "/panel/" }); await navigator.serviceWorker.ready; const a = await s.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: Uint8Array.from(atob(ben.bildirim.replace(/-/g, "+").replace(/_/g, "/")), (c) => c.charCodeAt(0)) }); await api("bildirim", { adres: a.endpoint }); bilgi("Bildirimler açık"); }))))];
}

// ---------- Yönlendirme ----------
const EKRAN = { "": bugunEkrani, adaylar: adaylarEkrani, hat: hatEkrani, yeni: yeniEkrani, aday: adayEkrani, rapor: raporEkrani, teklif: teklifEkrani, csv: csvEkrani, ayarlar: ayarlarEkrani };
let sira = 0, sonYol = null;
async function ciz() {
  const n = ++sira, [yol, soru] = location.hash.replace(/^#\/?/, "").split("?"), [ad, ...p] = yol.split("/");
  document.querySelectorAll(".ust nav a").forEach((a) => { const b = a.getAttribute("href").slice(2); if (b === ad || (b === "adaylar" && ["aday", "yeni", "rapor", "teklif"].includes(ad))) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current"); });
  try {
    ben ||= await api("ben"); const e = await (EKRAN[ad] || bugunEkrani)(new URLSearchParams(soru), ...p);
    if (n !== sira) return; const ayni = sonYol === yol; sonYol = yol; ana.replaceChildren(...e.flat(3).filter(Boolean));
    document.title = (ana.querySelector("h1")?.textContent || "Panel") + " | VİTRUDİO"; if (!ayni) { scrollTo(0, 0); ana.focus({ preventScroll: true }); }
  } catch (x) { if (n === sira) ana.replaceChildren(h("p", { class: "uyari", role: "alert" }, x.message), h("br"), dg("Yeniden dene", ciz)); }
}
addEventListener("hashchange", ciz); ciz();
