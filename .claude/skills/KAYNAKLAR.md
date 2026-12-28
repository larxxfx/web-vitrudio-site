# Becerilerin kaynakları

28 Aralık 2026'da eklendi. Her becerinin lisansı kendi klasöründeki `LICENSE` ya da `LICENSE.txt` dosyasında. Güncellerken aynı kaynaktan yeniden kopyala, betikleri ve farkları oku, sürümü burada değiştir. Hiçbiri kanca, arka plan sunucusu ya da API anahtarı kurmaz.

## VİTRUDİO için seçilenler
| Beceri | Kaynak ve sürüm | Lisans | Değişiklik |
|---|---|---|---|
| `explainer-video` | [doorlessai/explainer-video](https://github.com/doorlessai/explainer-video) `342e7a0` | MIT | Yalnız yönerge ve başvuru dosyaları burada. Motor ilk kullanımda okunan sürüme sabitlenerek depo dışına iner. Ücretli ses ve video servisleri çıkarıldı, Türkçe seslendirme yolu eklendi. |
| `walk-in` | [Motionsites-AI/walk-in-skill](https://github.com/Motionsites-AI/walk-in-skill) `3c0a01d` | MIT | Yalnız baştaki açıklamanın yazımı: içindeki iki nokta YAML'ı bozuyordu. |
| `video-editing-skill` | [social-media-skills/video-editing-skill](https://github.com/social-media-skills/video-editing-skill) `f94d051` | MIT; Poppins yazı tipi OFL | Paylaşım servisi adımı ve betiği, örnek videolar çıkarıldı. Türkçe kayıt notları eklendi. |
| `ig-reel`, `ig-carousel`, `ig-profile` | [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) `d03c56b` | MIT | `beats.py` Türkçe harfli kelimeleri bölmeden sayar. |
| `gsap-core`, `gsap-timeline`, `gsap-scrolltrigger` | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) `aed9cfd` | MIT | Yok |
| `seo-audit`, `cro`, `sales-enablement` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) `52e78c7` | MIT | Yalnız `evals` klasörleri alınmadı. |

## Bütün projelerdeki ortak set
`larxxfx/Case-De-Louvre` `f075f51` deposundaki kopyalardan alındı.

| Beceri | Asıl kaynak ve sürüm | Lisans |
|---|---|---|
| `frontend-design`, `webapp-testing` | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 |
| `claude-md-improver`, `/revise-claude-md` | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) `c9308d8` | Apache-2.0 |
| `yt-package`, `yt-retention`, `yt-shorts`, `yt-viral`, `yt-script`, `yt-edit` | [Jakeschincariol/youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill) `a2feb21` | MIT |
| `humanizer` | [blader/humanizer](https://github.com/blader/humanizer) `772ddef` | MIT |
| `copywriting`, `social`, `product-marketing`, `offers` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) `90606af` | MIT |
| `playwright-cli` | [microsoft/playwright-cli](https://github.com/microsoft/playwright-cli) `e21cc1f` | Apache-2.0 |
| `social-media-manager`, `social-media-analyzer` | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) `40b19f3` | MIT |
| `insecure-defaults` | [trailofbits/skills](https://github.com/trailofbits/skills), `.claude/settings.json` içinde eklenti olarak açık, kopyalanmadı | CC-BY-SA-4.0 |

## Tasarım paketi
28 Aralık 2026'da eklendi: 10 beceri ve 2 ajan (`grafik-tasarimci`, `tasarim-denetci`). Ayrıntılı kaynak notu her klasördeki `KAYNAK.md` dosyasında.

| Beceri | Kaynak ve sürüm | Lisans | Not |
|---|---|---|---|
| `vitrudio-tasarim`, `vitrudio-grafik` | VİTRUDİO | Proje içi | `cek.mjs` görüntü almak için `playwright-core` ve `@sparticuz/chromium` ister. |
| `better-typography`, `better-colors`, `better-layout`, `better-ui` | [jakubkrehel/skills](https://github.com/jakubkrehel/skills) `0c1a632` | MIT | |
| `emil-design-eng`, `choreograph` | [emilkowalski/skills](https://github.com/emilkowalski/skills) `3ee2f06` | MIT | |
| `logo-design` | [kaankiziltug/logo-design-skill](https://github.com/kaankiziltug/logo-design-skill) `9e92d67` | MIT | Betikler ve logo arşivi alınmadı. |
| `printdesign` | [gh-samk/printdesign](https://github.com/gh-samk/printdesign) `69e1a2f` | MIT | Metni Almanca. |

## Three.js seti
28 Aralık 2026'da eklendi: 13 beceri. Yalnız `SKILL.md` ve lisans dosyaları var, betik yok.

| Beceri | Kaynak | Lisans | Değişiklik |
|---|---|---|---|
| `threejs-*` | [CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills), `ajan-beceri-paketi.zip` içindeki kopya | MIT | Yok |

## İncelenip eklenmeyenler
- `ffmpeg-skill` (kajisho5): kurgu için güçlü, ama hazır derlenmiş bir program indiriyor; içi okunamadığı için eklenmedi.
- `ghost-editor`: Apple işlemcili Mac istiyor, Linux ve bulutta denenmemiş.
- `video-shotcraft`, `video-talkcraft`, `claude-remotion-skill`: Remotion üzerine kurulu ve `explainer-video` ile aynı işi görüyor.
- `claude-seo`: 30 beceri ve 20 alt ajanla kullanım sınırını hızlı bitirir; `seo-audit` yeterli.
