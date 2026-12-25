// Uçtan uca deneme: yerel sunucuda formu, girişi, paneli ve güvenlik sınırlarını dener. Canlı adreste çalıştırmayın.
// Kullanım: sunucu/README.md, "Deneme". Ekran görüntüleri EKRAN klasörüne yazılır.
import { chromium } from "playwright-core";
const S = process.env.SITE || "http://localhost:8787", E = process.env.EKRAN || "/tmp/ekran", KUR = process.env.KURULUM || "deneme-kurulum-anahtari-123456";
if (!/localhost/.test(S)) throw new Error("Yalnızca yerelde çalışır.");
let kac = 0, bozuk = 0; const ok = (ad, x, ek = "") => { kac++; if (!x) { bozuk++; console.log("HATA  " + ad, ek); } else console.log("iyi   " + ad); };
const ayar = process.env.CHROMIUM ? { executablePath: process.env.CHROMIUM, args: ["--no-sandbox"] } : {};
const b = await chromium.launch({ ...ayar, headless: true });
const pc = await b.newContext({ viewport: { width: 1280, height: 860 }, locale: "tr-TR", timezoneId: "Europe/Istanbul" });
pc.setDefaultTimeout(7000); const konsol = []; const izle = (s) => { s.on("console", (m) => m.type() === "error" && konsol.push(s.url() + " " + m.text())); s.on("pageerror", (e) => konsol.push(s.url() + " " + e.message)); };
const s = await pc.newPage(); izle(s);
const cek = (ad, tam = true, p = s) => p.screenshot({ path: `${E}/${ad}.png`, fullPage: tam });
const api = (yol, v, p = s) => p.evaluate(async ([y, v]) => { const r = await fetch(y, v === null ? {} : { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(v) }); return { kod: r.status, v: await r.json().catch(() => null) }; }, [yol, v ?? null]);

// ---- Ziyaretçi: planlayıcı, telefon boyunda
const tel = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true, locale: "tr-TR" });
tel.setDefaultTimeout(7000); const t = await tel.newPage(); izle(t);
await t.goto(S + "/contact?hizmet=web&sektor=berber&utm_source=instagram"); await t.waitForSelector("#planla:not([hidden])");
ok("bağlantıdaki seçim gelir", await t.isChecked("[name=hizmetler][value=web]") && await t.inputValue("[name=sektor]") === "berber");
await cek("form-1-telefon", true, t);
await t.click("[data-ileri]"); await t.click("[data-ileri]");
ok("boş açıklama uyarılır", await t.isVisible("[data-hata=aciklama]") && await t.isVisible("[data-hata=butce]"));
await t.fill("[name=aciklama]", "İki koltuklu berber dükkânım için fiyat listesi ve <b>WhatsApp</b> düğmesi olan site."); await t.check("[name=butce][value='5']"); await t.check("[name=zaman][value=ay]");
await cek("form-2-telefon", true, t); await t.click("[data-ileri]");
await t.click("[type=submit]"); ok("iletişimsiz gönderilmez", await t.isVisible("[data-hata=telefon]"));
await t.fill("[name=ad]", "Deneme Kişi"); await t.fill("[name=isletme]", "Işık Erkek Kuaförü"); await t.fill("[name=telefon]", "0532 000 00 01"); await t.fill("[name=il]", "İstanbul"); await t.fill("[name=ilce]", "Kadıköy"); await t.selectOption("[name=kanal]", "instagram");
ok("düzeltilen alanın uyarısı kalkar", !(await t.isVisible("[data-hata=ad]")) && !(await t.isVisible("[data-hata=telefon]"))); await cek("form-3-telefon", true, t); await t.waitForTimeout(2500); await t.click("[type=submit]"); await t.waitForSelector("#pl-bitti:not([hidden])");
ok("başvuru numarası gösterilir", /V-0001/.test(await t.textContent("#pl-no"))); ok("başarı mesajı ekranda görünür", await t.evaluate(() => { const r = document.getElementById("pl-bitti").getBoundingClientRect(); return r.top >= 0 && r.top < innerHeight / 2 + 100; })); await cek("form-4-telefon", false, t);
ok("yatay taşma yok", await t.evaluate(() => document.documentElement.scrollWidth <= innerWidth));

// ---- Kötüye kullanım
await t.goto(S + "/contact"); const kod = (await api("/api/form", undefined, t)).v.kod, iyi = { kod, hizmetler: ["web"], aciklama: "Deneme başvurusu metni", butce: "5", ad: "A", telefon: "05320000002" };
ok("çok hızlı gönderim reddedilir", (await api("/api/basvuru", iyi, t)).kod === 400);
ok("sahte form kodu reddedilir", (await api("/api/basvuru", { ...iyi, kod: "abc.def" }, t)).kod === 400);
await t.waitForTimeout(3100);
ok("tuzak alan sessizce atılır", (await api("/api/basvuru", { ...iyi, site_adresi: "x" }, t)).v.no === null);
ok("bilinmeyen hizmet reddedilir", (await api("/api/basvuru", { ...iyi, hizmetler: ["__proto__"] }, t)).kod === 422);
ok("bozuk e-posta reddedilir", (await api("/api/basvuru", { ...iyi, eposta: "a@b" }, t)).v.alan === "eposta");
ok("büyük gövde reddedilir", (await api("/api/basvuru", { ...iyi, aciklama: "x".repeat(30000) }, t)).kod === 413);
const c1 = await api("/api/basvuru", iyi, t), c2 = await api("/api/basvuru", iyi, t); ok("aynı form iki kez kaydedilmez", c1.v.no === "V-0002" && c2.v.no === null, JSON.stringify([c1, c2]));
const dis = await fetch(S + "/api/basvuru", { method: "POST", headers: { "Content-Type": "application/json", Origin: "https://baska.example" }, body: "{}" }); ok("başka siteden istek reddedilir", dis.status === 403);
let son; for (let i = 0; i < 6; i++) son = await api("/api/basvuru", { ...iyi, kod: (await api("/api/form", undefined, t)).v.kod }, t); ok("form kodu yaşı her denemede aranır", son.kod === 400);

// ---- Panel kapalı mı
for (const y of ["adaylar", "adaylar/1", "adaylar/disa", "ekip", "ozet"]) ok("oturumsuz kapalı: " + y, (await fetch(S + "/api/panel/" + y)).status === 401);
ok("oturumsuz ekran açılmaz", (await fetch(S + "/panel/uygulama.js", { redirect: "manual" })).status === 302);

// ---- Kurulum ve geçiş anahtarı (sanal kimlik doğrulayıcı)
const cihaz = async (p) => { const c = await p.context().newCDPSession(p); await c.send("WebAuthn.enable"); return c.send("WebAuthn.addVirtualAuthenticator", { options: { protocol: "ctap2", transport: "internal", hasResidentKey: true, hasUserVerification: true, isUserVerified: true, automaticPresenceSimulation: true } }); };
await cihaz(s); await s.goto(S + "/panel/giris#kurulum"); await s.fill("#ad", "Arif"); await s.fill("#anahtar", "yanlis"); await s.click("#dugme"); await s.waitForSelector("#hata:not([hidden])"); ok("yanlış kurulum anahtarı reddedilir", /yanlış/.test(await s.textContent("#hata")));
await cek("giris-kurulum", false); await s.fill("#anahtar", KUR); await s.click("#dugme"); await s.waitForURL(/\/panel\/$/); await s.waitForSelector("h1"); ok("ilk yönetici kuruldu", true);
ok("kurulum ikinci kez çalışmaz", (await api("/api/giris/kurulum", { anahtar: KUR, ad: "X" })).kod === 403);
const cz = (await pc.cookies()).find((c) => c.name === "__Host-oturum"); ok("oturum çerezi korumalı", cz?.httpOnly && cz?.secure && cz?.sameSite === "Lax");
await s.goto(S + "/panel/#/ayarlar"); await s.click("text=Çıkış yap"); await s.waitForURL(/giris/); await s.click("#dugme"); await s.waitForURL(/\/panel\/$/); ok("geçiş anahtarıyla giriş", true);
await s.waitForSelector("text=Işık Erkek Kuaförü"); ok("başvuru panelde görünür", true);

// ---- Aday, eksik, taslak, teklif, satış
await s.goto(S + "/panel/#/yeni"); await s.fill("[name=isletme]", "Deneme Berber"); await s.fill("[name=ilce]", "Beşiktaş"); await s.fill("[name=instagram]", "https://www.instagram.com/DenemeBerber/"); await s.fill("[name=telefon]", "0533 000 00 03"); await s.click("text=Adayı kaydet"); await s.waitForURL(/aday\/\d+/); await s.waitForSelector("text=Dijital eksikler");
const id = +s.url().match(/aday\/(\d+)/)[1];
await s.check("[name=eksik][value=site_yok]"); await s.waitForSelector(".bilgi"); await s.waitForTimeout(300); await s.check("[name=eksik][value=randevu_yok]"); await s.waitForTimeout(500);
let a = (await api("/api/panel/adaylar/" + id)).v; ok("puan eksiklerden hesaplanır", a.aday.puan === 60 && a.aday.instagram === "denemeberber" && a.aday.telefon === "905330000003", JSON.stringify(a.aday));
ok("aynı telefon ikinci kez eklenmez", (await api("/api/panel/adaylar", { isletme: "Kopya", telefon: "+90 533 000 00 03" })).kod === 409);
await s.click("text=Taslak hazırla"); await s.waitForSelector(".mesaj textarea"); const m = await s.inputValue(".mesaj textarea"); ok("taslak işletmeye özel", m.includes("Deneme Berber") && m.includes("bir daha mesaj göndermeyiz") && m.includes("Arif"));
a = (await api("/api/panel/adaylar/" + id)).v; ok("onaysız gönderildi denemez", (await api("/api/panel/taslaklar/" + a.taslaklar[0].id, { islem: "gonderildi" })).kod === 409);
await cek("panel-aday"); await s.click("text=Kontrol ettim, onayla"); await s.waitForSelector("text=WhatsApp'ta aç"); await s.click("text=Gönderdim"); await s.waitForTimeout(700);
a = (await api("/api/panel/adaylar/" + id)).v; ok("gönderim aşama ve takip tarihini yazar", a.aday.asama === "yanit" && !!a.aday.sonraki_takip && !!a.aday.iletisim_tarihi);
await s.click("text=Yeni teklif"); await s.fill("[aria-label=Kalem]", "Vitrin paketi"); await s.fill("[aria-label='Tutar (TL)']", "4.900"); await s.click("text=Teklifi kaydet"); await s.waitForSelector("text=Belgeyi aç");
a = (await api("/api/panel/adaylar/" + id)).v; const tk = a.teklifler[0]; ok("teklif tutarı doğru", tk.toplam === 4900);
ok("taslak teklif doğrudan kabul edilemez", (await api("/api/panel/teklifler/" + tk.id, { durum: "kabul" })).kod === 409);
await api("/api/panel/teklifler/" + tk.id, { durum: "gonderildi" }); await api("/api/panel/teklifler/" + tk.id, { durum: "kabul" });
a = (await api("/api/panel/adaylar/" + id)).v; ok("kabul satışa döner", a.aday.asama === "kazanildi" && a.aday.kazanc === 4900 && !!a.aday.kapanis_tarihi && !!a.aday.teklif_tarihi);
await s.goto(S + `/panel/#/teklif/${id}/${tk.id}`); await s.waitForSelector(".belge"); await cek("panel-teklif"); await s.goto(S + `/panel/#/rapor/${id}`); await s.waitForSelector("text=Gördüklerimiz"); await cek("panel-rapor");

// ---- CSV
await s.goto(S + "/panel/#/csv"); await s.waitForSelector("input[type=file]");
await s.setInputFiles("input[type=file]", { name: "a.csv", mimeType: "text/csv", buffer: Buffer.from("\uFEFFİşletme adı;Sektör;Şehir;İlçe;Telefon;Dijital eksikler;Takip notu\r\n\"Usta; Makas\";Berber;İstanbul;Şişli;0534 000 00 04;Web sitesi yok, Site yavaş açılıyor;'=1+1\r\nKopya;Berber;İstanbul;Şişli;0533 000 00 03;;\r\nÖmer Kuaför;Kuaför;İstanbul;Üsküdar;0535 000 00 05;;\r\n;Berber;;;;;\r\n") });
await s.click("text=Adayları ekle"); await s.waitForSelector("text=2 aday eklendi"); ok("CSV eklenir, kopya ve bozuk satır ayrılır", /1 satır zaten kayıtlı.*1 satır okunamadı/s.test(await s.textContent("#ana"))); await cek("panel-csv");
const csv = await s.evaluate(async () => { const r = await fetch("/api/panel/adaylar/disa"); return new TextDecoder("utf-8", { ignoreBOM: true }).decode(await r.arrayBuffer()); }); ok("CSV çıktısı Excel'e uygun ve formül etkisiz", csv.startsWith("\uFEFFİşletme adı;") && csv.includes('"Usta; Makas"') && csv.includes("'=1+1"), csv.slice(0, 400));

// ---- Yetki: üye ve kapatılan erişim
const dv = (await api("/api/panel/ekip", { ad: "Emir", rol: "uye" })).v.davet, k2 = await b.newContext({ locale: "tr-TR" }), u = await k2.newPage(); izle(u); await cihaz(u);
await u.goto(S + "/panel/giris#" + dv); await u.click("#dugme"); await u.waitForURL(/\/panel\/$/); ok("davetle ikinci kişi girer", true);
ok("üye silemez, dışa aktaramaz", (await api(`/api/panel/adaylar/${id}/sil`, {}, u)).kod === 403 && (await api("/api/panel/adaylar/disa", undefined, u)).kod === 403 && (await api("/api/panel/ekip", { ad: "Z" }, u)).kod === 403);
ok("davet ikinci kez kullanılamaz", (await api("/api/giris/kayit-baslat", { davet: dv }, u)).kod === 410);
const ekip = (await api("/api/panel/ekip")).v.kullanicilar; await api("/api/panel/ekip/" + ekip[1].id, { aktif: false }); ok("erişim kapatılınca oturum düşer", (await api("/api/panel/ben", undefined, u)).kod === 401);
ok("mesaj istemeyene taslak yok", (await api("/api/panel/adaylar/1", { yazilmasin: true })).kod === 200 && (await api("/api/panel/adaylar/1/taslak", { tur: "ilk", kanal: "whatsapp" })).kod === 409); await api("/api/panel/adaylar/1", { yazilmasin: false });

// ---- Ölçüm ve ekranlar
await s.waitForTimeout(400); const o = (await api("/api/panel/ozet?gun=30")).v; ok("ölçüm sayıları", o.sayilar.basvuru === 2 && o.sayilar.teklif === 1 && o.sayilar.kazanilan === 1 && o.sayilar.gelir === 4900 && o.sayilar.gorusme === 1, JSON.stringify(o.sayilar)); ok("ziyaret kanalı sayılır", o.kanallar.some((x) => x.kanal === "instagram"), JSON.stringify([o.kanallar, o.site]));
for (const [ad, y] of [["panel-bugun", "#/"], ["panel-adaylar", "#/adaylar"], ["panel-hat", "#/hat"], ["panel-ayarlar", "#/ayarlar"]]) { await s.goto(S + "/panel/" + y); await s.waitForTimeout(700); await cek(ad); }
await s.goto(S + "/panel/#/adaylar?ara=" + encodeURIComponent("işletme yok")); await s.waitForSelector("text=uyan aday yok"); await s.goto(S + "/panel/#/adaylar?ara=" + encodeURIComponent("ömer")); await s.waitForSelector("text=Ömer Kuaför"); ok("Türkçe arama", true);
await s.setViewportSize({ width: 390, height: 844 }); for (const [ad, y] of [["panel-bugun-telefon", "#/"], ["panel-aday-telefon", "#/aday/" + id]]) { await s.goto(S + "/panel/" + y); await s.waitForTimeout(700); await cek(ad); ok(ad + " taşma yok", await s.evaluate(() => document.documentElement.scrollWidth <= innerWidth)); } await s.setViewportSize({ width: 1280, height: 860 });
await api(`/api/panel/adaylar/${id}/sil`, {}); ok("silinen adayın her şeyi gider", (await api("/api/panel/adaylar/" + id)).kod === 404);

await s.goto(S + "/"); await s.waitForTimeout(400); await s.locator("#hizmetler").screenshot({ path: `${E}/ana-hizmetler.png` }); await s.screenshot({ path: `${E}/ana-ust.png` });
// ---- Satış sayfaları
for (const [ad, p, g] of [["berber-pc", s], ["berber-telefon", t]]) { await p.goto(S + "/berber-kuafor"); await p.waitForTimeout(500); await cek(ad, true, p); ok(ad + " taşma yok", await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth)); }
await s.goto(S + "/contact?hizmet=eticaret"); await s.waitForTimeout(500); await cek("form-pc"); ok("özet paketi gösterir", /Katalog, 9\.900 TL/.test(await s.textContent("#pl-ozet")));
const kb = konsol.filter((x) => !/status of 4\d\d/.test(x)); ok("tarayıcıda hata yok", !kb.length, kb.join("\n"));
console.log(`\n${kac - bozuk}/${kac} deneme geçti`); await b.close(); process.exit(bozuk ? 1 : 0);
