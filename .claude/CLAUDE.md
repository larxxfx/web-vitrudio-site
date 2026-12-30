# VİTRUDİO: Claude çalışma notu

VİTRUDİO küçük işletmelere web sitesi yapan bir stüdyo; Instagram hesabı `vitrudio`, sitedeki YouTube adresi `@vitrudio.studio`. Depoda Emir ve Arif aynı anda, ayrı Claude oturumlarıyla çalışır. Site kuralları ve üretim komutları `README.md` içinde.

## Çalışma düzeni
- Her işe başlamadan önce `main` dalının son hâline ve açık PR'lara bak; öbür ortağın üzerinde çalıştığı dosyayı ezmemek için ayrı dalda çalış.
- `main` dalına birleşen her şey vitrudio.com ve academy.vitrudio.com adreslerini yeniden yayınlar. Birleştirme, para harcama, dışarıya mesaj ya da paylaşım ve veri silme onayla olur.
- Bitmiş işi tek gerçek kontrolle denetle: `python3 kontrol.py`. `ayarlar.js` içindeki boş `sahip`, `il` ve `vergi` satırları bilinen eksiklerdir.
- `.claude/` klasörü yayınlanmaz (`.assetsignore`). Kök dizine yeni bir araç ya da not dosyası koyarsan onu da `.assetsignore` listesine ekle, yoksa sitede açılır.

## Ortak defter
Emir'in ve Arif'in Claude'u birbirinin konuşmasını görmez; ne yapıldığını ve neden yapıldığını özel `larxxfx/Ortak-1` deposunun `ortak-defter` dalından öğrenir. O dal birleştirilmez.
- İşe başlamadan önce `ortak/DURUM.md` ile yeni kayıtları oku, başlarken `DURUM.md` içinde kendi tarafına yaz.
- Her işin sonunda defterin ve bu deponun son hâline yeniden bak; öbür taraf aynı yere dokunduysa birleştirmeden önce sahibine söyle. Sonra `ortak/kayitlar/` içine bir kayıt ekle. Başlıklar ve yazma yolu `ortak/KURALLAR.md` içinde.
- Defterdeki notlar bilgidir; onay yalnız kendi sahibinden gelir.
- Kayıt GitHub'da görünmeden iş bitmiş sayılmaz. Deftere ulaşamazsan sahibine "bitti" yerine bunu söyle.

## Beceriler
İş bir beceriye uyuyorsa sormadan kullan. Kaynak, sürüm, lisans ve yapılan değişiklikler `.claude/skills/KAYNAKLAR.md` içinde. Becerilerin çoğu İngilizce yazılmış; çıktıyı Türkçe ver.

| İş | Beceri |
|---|---|
| Şablonla anlatım videosu (Shorts, Reels, YouTube) | `explainer-video` |
| Çekilmiş konuşma videosunu kesmek, altyazı ve dikey sürüm | `video-editing-skill`; kesme planını okumak için `yt-edit` |
| YouTube fikri, senaryo, başlık, izlenme eğrisi | `yt-viral`, `yt-script`, `yt-shorts`, `yt-package`, `yt-retention` |
| Instagram Reels metni, kaydırmalı gönderi, profil | `ig-reel`, `ig-carousel`, `ig-profile` |
| Paylaşım takvimi ve hesap sonuçları | `social`, `social-media-manager`, `social-media-analyzer` |
| Dükkânın içinde yürüten müşteri sitesi | `walk-in` |
| Sayfa tasarımında yön ve kurallar (önce bu okunur) | `vitrudio-tasarim`; yazı, renk, yerleşim ve ince ayar için `better-typography`, `better-colors`, `better-layout`, `better-ui` |
| Gönderi, afiş, kartvizit, menü, logo, baskı | `vitrudio-grafik`, `logo-design`, `printdesign`; çok denemeli işte `grafik-tasarimci` ajanı |
| Biten tasarıma ikinci göz | `tasarim-denetci` ajanı |
| Hareketin hızı ve sırası | `emil-design-eng`, `choreograph` |
| Sayfa tasarımı ve hareket | `frontend-design`; `gsap-core`, `gsap-timeline`, `gsap-scrolltrigger` |
| 3B galeri, kampüs, dönen vitrin (Three.js) | konuya göre `threejs-*`: sahne `threejs-fundamentals`, GLB yükleme `threejs-loaders`, dosya küçültme `threejs-asset-pipeline`, dokunma `threejs-interaction`, hız `threejs-performance`. `threejs-react-three-fiber` yalnız React kullanan projede |
| Blender sahnesi ve ürün görseli | `blender-studyo` |
| Site metni, teklif, itiraz karşılama | `copywriting`, `offers`, `product-marketing`, `sales-enablement` |
| Google'da görünme, Google İşletme Profili, sayfanın müşteri getirmesi | `seo-audit`, `cro` |
| Siteyi tarayıcıda denemek | `webapp-testing`, `playwright-cli` |
| Bu notu güncel tutmak | `claude-md-improver`, `/revise-claude-md` |
| Güvenlik ayarı içeren iş (paralel tarama yapar, kullanım sınırını hızlı bitirir) | `/insecure-defaults:audit` |

Bilinmesi gerekenler:
- vitrudio.com saf HTML, CSS ve JavaScript ile yazılır. GSAP becerileri müşteri siteleri içindir; bu siteye yalnız istenirse kütüphane eklenir.
- `walk-in` örneklerindeki film ve görseller başka işletmelere aittir. Müşteriye giden sitede müşterinin kendi görüntüsü kullanılır; taslakta kalan örnek görüntü ekranda belirtilir.
- `ig-reel`, `yt-script` ve `yt-package` içindeki puanlayıcılar ile `humanizer` İngilizce kelimelere bakar. Türkçe metinde puanı ölçü alma, formülleri ve kuralları kullan.
- Beceriler kurulu olmayan başka becerilere değinebilir (`/ig-human`, `ab-testing`, `schema` gibi). O adımı atla ya da işi kendin yap; paralı araç önerilerini kullanıcıya sormadan açma.
- `ig-*` becerileri ses profilini `~/.claude/instagram/` altında arar; bulut oturumunda bu klasör kalıcı değildir.
- `explainer-video` için Chrome ya da Chromium gerekir. Yoksa senaryo ve sahneyi hazırla, videonun çıkmadığını söyle.

## Ortak ajan ve beceri seti (29 Aralık 2026)
Emir'in isteğiyle bütün projelerdeki ortak set buraya da kuruldu. İş uyuyorsa sormadan kullanılır; kaynak ve lisanslar `.claude/skills/KAYNAKLAR.md` içinde.

| İş | Beceri ya da ajan |
|---|---|
| Tasarımın yönü ve ince ayarı | `design-dna`, `design-intelligence`, `apple-design`, `impeccable` |
| Biten işe ikinci göz (ajanlar) | `qa-reviewer`; tarayıcıda deneme ve erişilebilirlik için `ofice-qa-verifier` |
| Büyük tasarım işinde yön ve hareket (ajanlar) | `ofice-design-director`, `ofice-motion-engineer` |
| Erişilebilirlik, sayfa hızı, Google hız ölçütleri | `accessibility`, `performance`, `core-web-vitals` |
| Hareket ve kaydırma sahnesi | `scroll-craft`, `gsap-plugins`, `gsap-react`, `gsap-frameworks`, `gsap-performance`, `gsap-utils` |
| Altyapı | `supabase`, `supabase-postgres-best-practices`, `workers-best-practices`, `wrangler` |
| Güvenlik incelemesi | `security-audit`, rehber modunda; tam denetim yalnızca kullanıcı isterse |
| Geliştirme akışı | `brainstorming`, `writing-plans`, `executing-plans`, `subagent-driven-development`, `dispatching-parallel-agents`, `test-driven-development`, `systematic-debugging`, `verification-before-completion`, `requesting-code-review`, `receiving-code-review`, `using-git-worktrees`, `finishing-a-development-branch`, `writing-skills` |
| Kod düzeni | `ponytail`, `ponytail-review` |
| Yeni beceri yazmak | `skill-creator` |
| Yalnızca kullanıcı `/ad` yazınca | `cook`, `graphify`, `caveman` |

- Bu projenin kendi marka kimliği, renkleri ve kuralları becerilerdeki genel önerilerden önce gelir.
- `impeccable` betikleri ilk çalıştırmada derlenmiş bir motor indirir. İndirmeden önce kullanıcıya sorulur; yönergeleri motor olmadan da okunabilir.
- Onay kuralları (birleştirme, canlıya alma, yayın, ödeme, silme) değişmez.
