// Veritabanı şeması. Her sürüm bir kez çalışır; yayınlanmış bir sürümü değiştirmeyin, sona yenisini ekleyin.
const SURUMLER = [[
  `CREATE TABLE kullanicilar (id INTEGER PRIMARY KEY, ad TEXT NOT NULL, rol TEXT NOT NULL CHECK (rol IN ('sahip','uye')), aktif INTEGER NOT NULL DEFAULT 1, olusturma TEXT NOT NULL)`,
  `CREATE TABLE anahtarlar (id TEXT PRIMARY KEY, kullanici_id INTEGER NOT NULL REFERENCES kullanicilar(id) ON DELETE CASCADE, acik_anahtar TEXT NOT NULL, alg INTEGER NOT NULL, sayac INTEGER NOT NULL DEFAULT 0, cihaz TEXT, olusturma TEXT NOT NULL, son TEXT)`,
  `CREATE TABLE oturumlar (ozet TEXT PRIMARY KEY, kullanici_id INTEGER NOT NULL REFERENCES kullanicilar(id) ON DELETE CASCADE, olusturma TEXT NOT NULL, bitis INTEGER NOT NULL)`,
  `CREATE TABLE davetler (ozet TEXT PRIMARY KEY, kullanici_id INTEGER REFERENCES kullanicilar(id) ON DELETE CASCADE, ad TEXT, rol TEXT, bitis INTEGER NOT NULL)`,
  `CREATE TABLE gecici (anahtar TEXT PRIMARY KEY, n INTEGER NOT NULL DEFAULT 1, veri TEXT, bitis INTEGER NOT NULL)`,
  `CREATE TABLE ayarlar (k TEXT PRIMARY KEY, v TEXT NOT NULL)`,
  `CREATE TABLE adaylar (id INTEGER PRIMARY KEY AUTOINCREMENT, isletme TEXT NOT NULL, kisi TEXT, sektor TEXT, il TEXT, ilce TEXT, web TEXT, instagram TEXT, telefon TEXT, eposta TEXT,
    kaynak TEXT, eksikler TEXT NOT NULL DEFAULT '[]', cozum TEXT, puan INTEGER NOT NULL DEFAULT 0, puan_elle INTEGER NOT NULL DEFAULT 0, asama TEXT NOT NULL DEFAULT 'yeni',
    basvurdu INTEGER NOT NULL DEFAULT 0, ileti_onayi INTEGER NOT NULL DEFAULT 0, yazilmasin INTEGER NOT NULL DEFAULT 0,
    son_temas TEXT, sonraki_takip TEXT, takip_notu TEXT, kazanc INTEGER, kayip_nedeni TEXT,
    iletisim_tarihi TEXT, gorusme_tarihi TEXT, teklif_tarihi TEXT, kapanis_tarihi TEXT, olusturma TEXT NOT NULL, guncelleme TEXT NOT NULL)`,
  `CREATE INDEX adaylar_asama ON adaylar(asama, puan)`, `CREATE INDEX adaylar_takip ON adaylar(sonraki_takip)`,
  `CREATE INDEX adaylar_telefon ON adaylar(telefon)`, `CREATE INDEX adaylar_eposta ON adaylar(eposta)`, `CREATE INDEX adaylar_ig ON adaylar(instagram)`,
  `CREATE TABLE basvurular (id INTEGER PRIMARY KEY AUTOINCREMENT, aday_id INTEGER NOT NULL REFERENCES adaylar(id) ON DELETE CASCADE, hizmetler TEXT NOT NULL, aciklama TEXT NOT NULL, butce TEXT, zaman TEXT,
    ad TEXT NOT NULL, isletme TEXT, telefon TEXT, eposta TEXT, sektor TEXT, il TEXT, ilce TEXT, kanal TEXT, ileti_onayi INTEGER NOT NULL DEFAULT 0, metin_surumu TEXT NOT NULL, olusturma TEXT NOT NULL)`,
  `CREATE INDEX basvurular_aday ON basvurular(aday_id)`,
  `CREATE TABLE notlar (id INTEGER PRIMARY KEY AUTOINCREMENT, aday_id INTEGER NOT NULL REFERENCES adaylar(id) ON DELETE CASCADE, tur TEXT NOT NULL, metin TEXT NOT NULL, kullanici_id INTEGER, hazirlayan TEXT NOT NULL DEFAULT 'insan', olusturma TEXT NOT NULL)`,
  `CREATE INDEX notlar_aday ON notlar(aday_id)`,
  `CREATE TABLE teklifler (id INTEGER PRIMARY KEY AUTOINCREMENT, aday_id INTEGER NOT NULL REFERENCES adaylar(id) ON DELETE CASCADE, baslik TEXT NOT NULL, kalemler TEXT NOT NULL, toplam INTEGER NOT NULL, gecerlilik TEXT, kosullar TEXT, durum TEXT NOT NULL DEFAULT 'taslak', hazirlayan TEXT NOT NULL DEFAULT 'insan', kullanici_id INTEGER, gonderim TEXT, olusturma TEXT NOT NULL, guncelleme TEXT NOT NULL)`,
  `CREATE INDEX teklifler_aday ON teklifler(aday_id)`,
  `CREATE TABLE taslaklar (id INTEGER PRIMARY KEY AUTOINCREMENT, aday_id INTEGER NOT NULL REFERENCES adaylar(id) ON DELETE CASCADE, tur TEXT NOT NULL, kanal TEXT NOT NULL, metin TEXT NOT NULL, durum TEXT NOT NULL DEFAULT 'taslak', hazirlayan TEXT NOT NULL DEFAULT 'insan', kullanici_id INTEGER, onaylayan_id INTEGER, onay TEXT, gonderim TEXT, olusturma TEXT NOT NULL)`,
  `CREATE INDEX taslaklar_aday ON taslaklar(aday_id)`,
  `CREATE TABLE olaylar (id INTEGER PRIMARY KEY AUTOINCREMENT, zaman TEXT NOT NULL, kullanici_id INTEGER, tur TEXT NOT NULL, nesne TEXT, nesne_id INTEGER, ayrinti TEXT)`,
  `CREATE INDEX olaylar_nesne ON olaylar(nesne, nesne_id)`,
  `CREATE TABLE sayac (gun TEXT NOT NULL, sayfa TEXT NOT NULL, kanal TEXT NOT NULL, sayfa_n INTEGER NOT NULL DEFAULT 0, ziyaret_n INTEGER NOT NULL DEFAULT 0, PRIMARY KEY (gun, sayfa, kanal)) WITHOUT ROWID`,
  `CREATE TABLE abonelikler (adres TEXT PRIMARY KEY, kullanici_id INTEGER NOT NULL REFERENCES kullanicilar(id) ON DELETE CASCADE, olusturma TEXT NOT NULL)`
]];

let hazir = null;
export function semaKur(db) {
  return hazir ||= (async () => {
    await db.prepare("CREATE TABLE IF NOT EXISTS sema (surum INTEGER PRIMARY KEY, tarih TEXT NOT NULL)").run();
    const v = (await db.prepare("SELECT MAX(surum) v FROM sema").first("v")) || 0;
    for (let i = v; i < SURUMLER.length; i++) {
      // batch tek işlemdir: iki istek aynı anda gelirse ikincisi bütünüyle geri alınır.
      try { await db.batch([db.prepare("INSERT INTO sema VALUES (?, ?)").bind(i + 1, new Date().toISOString()), ...SURUMLER[i].map((s) => db.prepare(s))]); }
      catch (e) { if (((await db.prepare("SELECT MAX(surum) v FROM sema").first("v")) || 0) <= i) throw e; }
    }
  })().catch((e) => { hazir = null; throw e; });
}
