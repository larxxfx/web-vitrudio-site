// Panel ile sunucunun ortak sözlüğü. Aşama, eksik ya da kanal eklemek için yalnızca bu dosya değişir.
// id'ler veritabanında durur: yazısını değiştirmek serbest, id'yi değiştirmeyin.
export const ASAMALAR = [
  { id: "yeni", ad: "Yeni aday" },
  { id: "inceleniyor", ad: "İnceleniyor" },
  { id: "oncelikli", ad: "Öncelikli aday" },
  { id: "iletisim", ad: "İletişim kuruldu" },
  { id: "yanit", ad: "Yanıt bekleniyor" },
  { id: "gorusme", ad: "Görüşme yapıldı" },
  { id: "teklif", ad: "Teklif gönderildi" },
  { id: "kazanildi", ad: "Kazanıldı" },
  { id: "kaybedildi", ad: "Kaybedildi" },
  { id: "takip", ad: "Takip edilecek" }
];
export const KAPALI = ["kazanildi", "kaybedildi"];

export const SEKTORLER = { berber: "Berber", kuafor: "Kuaför", guzellik: "Güzellik merkezi", eticaret: "E-ticaret", kafe: "Kafe ve restoran", diger: "Diğer" };

export const HIZMETLER = {
  web: "Web sitesi", eticaret: "E-ticaret", randevu: "Online randevu", uygulama: "Özel web uygulaması",
  yapayzeka: "Yapay zekâ entegrasyonu", otomasyon: "İşletme otomasyonu", marka: "Marka ve dijital deneyim",
  icerik: "İçerik ve video", kucuk: "Küçük paket", diger: "Başka bir konu"
};
export const BUTCELER = { "5": "5.000 TL'ye kadar", "10": "5.000 – 10.000 TL", "20": "10.000 – 20.000 TL", "50": "20.000 – 50.000 TL", "50+": "50.000 TL üstü", bilmiyor: "Henüz bilmiyorum" };
export const ZAMANLAR = { hemen: "Hemen", ay: "Bu ay içinde", ceyrek: "Üç ay içinde", belirsiz: "Acelem yok" };

export const KANALLAR = { dogrudan: "Doğrudan", google: "Google", instagram: "Instagram", youtube: "YouTube", whatsapp: "WhatsApp", tiktok: "TikTok", yapayzeka: "Yapay zekâ araçları", tavsiye: "Tavsiye", saha: "Yerinde ziyaret", arastirma: "Kendi araştırmamız", form: "Site formu", diger: "Diğer" };

// Puan: adayda işaretlenen eksiklerin ağırlığı + ulaşılabilirlik + başvuru yapmış olması. En çok 100.
export const EKSIKLER = [
  { id: "site_yok", ad: "Web sitesi yok", agirlik: 30, etki: "Sizi arayan biri fiyatınızı, saatlerinizi ve yerinizi tek adreste bulamıyor.", cozum: "Hizmetleriniz, fiyatlarınız ve konumunuzla kendi adresinizde bir site" },
  { id: "randevu_yok", ad: "Online randevu yok", agirlik: 15, etki: "Randevu için telefonla ya da mesajla sırayla ilgilenmeniz gerekiyor.", cozum: "Uygunsa online randevu, değilse hazır mesaj açan WhatsApp düğmesi" },
  { id: "mobil_kotu", ad: "Site telefonda zor kullanılıyor", agirlik: 15, etki: "Telefondan giren müşteri yazıları büyütmek ya da yana kaydırmak zorunda kalıyor.", cozum: "Önce telefon için tasarlanmış sayfalar" },
  { id: "guvensiz", ad: "Site güvenli bağlantı kullanmıyor", agirlik: 10, etki: "Tarayıcı ziyaretçiye \"güvenli değil\" uyarısı gösteriyor.", cozum: "Güvenli bağlantı ve güncel barındırma" },
  { id: "yavas", ad: "Site yavaş açılıyor", agirlik: 8, etki: "Sayfa açılana kadar ziyaretçi beklemek zorunda kalıyor.", cozum: "Küçültülmüş görseller ve hafif sayfalar" },
  { id: "harita_eksik", ad: "Google işletme kaydı eksik ya da eski", agirlik: 10, etki: "Haritada saat, telefon ya da site bilgisi eksik görünüyor.", cozum: "İşletme kaydının bilgilerini birlikte tamamlamak" },
  { id: "fiyat_yok", ad: "Hizmet ve fiyat listesi görünmüyor", agirlik: 8, etki: "Müşteri fiyatı öğrenmek için yazmak ya da aramak zorunda.", cozum: "Kolay güncellenen hizmet ve fiyat listesi" },
  { id: "whatsapp_yok", ad: "Tek dokunuşla iletişim yok", agirlik: 6, etki: "Müşteri numarayı kopyalayıp kendisi mesaj açıyor.", cozum: "WhatsApp, arama ve yol tarifi düğmeleri" },
  { id: "foto_zayif", ad: "Çalışma fotoğrafları dağınık", agirlik: 5, etki: "Yeni müşteri işçiliğinizi tek yerde göremiyor.", cozum: "Seçilmiş çalışmalardan bir galeri" }
];

export function puanHesapla(a) {
  let p = 0;
  for (const e of EKSIKLER) if ((a.eksikler || []).includes(e.id)) p += e.agirlik;
  p = Math.min(p, 60);
  if (a.telefon || a.eposta || a.instagram) p += 10;
  if (["berber", "kuafor"].includes(a.sektor)) p += 5;
  if (a.basvurdu) p += 25;
  return Math.min(100, p);
}

export const TEKLIF_DURUM = { taslak: "Taslak", gonderildi: "Gönderildi", kabul: "Kabul edildi", ret: "Reddedildi" };
export const TASLAK_TUR = { ilk: "İlk iletişim", takip: "Takip", teklif: "Teklif iletme", teklif_takip: "Teklif sonrası takip" };
export const TASLAK_DURUM = { taslak: "Onay bekliyor", onaylandi: "Onaylandı", gonderildi: "Gönderildi" };
export const TASLAK_KANAL = { whatsapp: "WhatsApp", eposta: "E-posta", instagram: "Instagram" };

const vurgu = (a) => EKSIKLER.filter((e) => (a.eksikler || []).includes(e.id)).sort((x, y) => y.agirlik - x.agirlik).slice(0, 2);

// Mesaj taslağı: yalnızca adayda gerçekten işaretlenen eksiklerden kurulur, sonuç ya da rakam vaat etmez.
export function taslakYaz(tur, a, kisi, teklif) {
  const kim = a.kisi ? a.kisi : a.isletme, imza = `${kisi}, VİTRUDİO\nvitrudio.com`;
  const e = vurgu(a), berber = ["berber", "kuafor"].includes(a.sektor);
  const son = "İstemezseniz yazmanız yeterli, bir daha mesaj göndermeyiz.";
  if (tur === "ilk") return [
    `Merhaba ${kim}, ben ${kisi}. VİTRUDİO adlı küçük bir web stüdyosundayız.`,
    e.length ? `${a.isletme} için herkese açık bilgilerinize baktık. ${e.map((x) => x.etki).join(" ")}` : `${a.isletme} için bir web sitesi önerimiz var.`,
    e.length ? `Önerimiz: ${e.map((x) => x.cozum[0].toLocaleLowerCase("tr") + x.cozum.slice(1)).join("; ")}.` : "",
    berber ? "Berber ve kuaförler için ne yaptığımız burada: vitrudio.com/berber-kuafor" : "Yaptığımız işler burada: vitrudio.com/projects",
    "Uygun olursanız 15 dakikalık ücretsiz bir görüşme yapalım mı?", son, imza].filter(Boolean).join("\n\n");
  if (tur === "takip") return [`Merhaba ${kim}, geçen mesajımla ilgili yazıyorum.`, `${a.isletme} için düşündüğümüz siteyi kısaca anlatmak isteriz. Size uygun bir gün var mı?`, son, imza].join("\n\n");
  const t = teklif ? `"${teklif.baslik}" teklifimiz` : "Teklifimiz";
  if (tur === "teklif") return [`Merhaba ${kim}, görüşmemize göre hazırladığımız teklifi iletiyorum.`, teklif ? `${teklif.baslik}: ${tl(teklif.toplam)}${teklif.gecerlilik ? `, ${gunYaz(teklif.gecerlilik)} tarihine kadar geçerli` : ""}.` : "", "Kapsamda değiştirmek istediğiniz bir şey olursa yazın, birlikte düzenleyelim.", imza].filter(Boolean).join("\n\n");
  return [`Merhaba ${kim}, ${t} hakkında aklınıza takılan bir şey oldu mu?`, "İsterseniz kapsamı küçültüp daha kısa bir başlangıç da planlayabiliriz.", imza].join("\n\n");
}

export const tl = (n) => (Number(n) || 0).toLocaleString("tr-TR") + " TL";
export const gunYaz = (g) => g ? new Date(g + "T12:00:00Z").toLocaleDateString("tr-TR", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }) : "";
// Türkiye saatiyle bugünün tarihi, YYYY-AA-GG
export const bugun = (ek = 0) => new Date(Date.now() + 3 * 3600e3 + ek * 864e5).toISOString().slice(0, 10);

// Telefonu 905xxxxxxxxx biçimine getirir; tanıyamazsa yalnızca rakamlarını bırakır.
export function telefonDuzelt(t) {
  let r = String(t || "").replace(/\D/g, "");
  if (r.startsWith("00")) r = r.slice(2);
  if (r.length === 11 && r[0] === "0") r = "9" + r;
  if (r.length === 10) r = "90" + r;
  return r;
}
export const instagramDuzelt = (t) => String(t || "").trim().replace(/^https?:\/\/(www\.)?instagram\.com\//i, "").replace(/[/?].*$/, "").replace(/^@/, "").toLowerCase();

// Adaya ait düzenlenebilir alanlar ve CSV başlıkları (içe ve dışa aktarma aynı sırayı kullanır).
export const ALANLAR = [
  ["isletme", "İşletme adı", 120], ["kisi", "Yetkili", 80], ["sektor", "Sektör", 20], ["il", "Şehir", 40], ["ilce", "İlçe", 40],
  ["web", "Web sitesi", 200], ["instagram", "Instagram", 40], ["telefon", "Telefon", 20], ["eposta", "E-posta", 120],
  ["kaynak", "Kaynak", 20], ["eksikler", "Dijital eksikler", 300], ["cozum", "Önerilen çözüm", 600], ["puan", "Puan", 3],
  ["asama", "Aşama", 20], ["son_temas", "Son iletişim", 10], ["sonraki_takip", "Sonraki takip", 10], ["takip_notu", "Takip notu", 300], ["kazanc", "Satış tutarı", 12]
];
