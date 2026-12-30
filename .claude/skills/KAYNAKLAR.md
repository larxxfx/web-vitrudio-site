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

## Ortak ajan ve beceri seti (29 Aralık 2026)
Dosyalar Emir'in diğer projelerindeki (`web-vitrudio-site`, `Case-De-Louvre`, `KATS`) kopyalardan alındı; üst kaynak sürümleri oradaki kayıtlarda. Lisans metni her becerinin kendi klasöründe.

| Beceri | Üst kaynak | Lisans |
|---|---|---|
| `brainstorming`, `writing-plans`, `executing-plans`, `subagent-driven-development`, `dispatching-parallel-agents`, `test-driven-development`, `systematic-debugging`, `verification-before-completion`, `requesting-code-review`, `receiving-code-review`, `using-git-worktrees`, `finishing-a-development-branch`, `writing-skills` | [obra/superpowers](https://github.com/obra/superpowers) | MIT |
| `design-dna` | [zanwei/design-dna](https://github.com/zanwei/design-dna) | MIT |
| `design-intelligence` | [larxxfx/design-case-de-luevra-creative-system-](https://github.com/larxxfx/design-case-de-luevra-creative-system-) | Emir'in kendi becerisi |
| `impeccable` | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Apache-2.0 |
| `scroll-craft` | [nateherkai/scroll-craft](https://github.com/nateherkai/scroll-craft) | MIT |
| `apple-design` | Emil Kowalski | MIT |
| `gsap-frameworks`, `gsap-performance`, `gsap-plugins`, `gsap-react`, `gsap-utils` | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | MIT |
| `supabase`, `supabase-postgres-best-practices` | [supabase/agent-skills](https://github.com/supabase/agent-skills) | MIT |
| `workers-best-practices`, `wrangler` | [cloudflare/skills](https://github.com/cloudflare/skills) | Apache-2.0 |
| `security-audit` | [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | MIT |
| `graphify` | [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | Apache-2.0 |
| `caveman` | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | Apache-2.0 |
| `ponytail`, `ponytail-review` | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | MIT |
| `cook` | [Leonxlnx/cook](https://github.com/Leonxlnx/cook) | MIT |
| `skill-creator` | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 |

Ajanlar (`.claude/agents/`): `qa-reviewer`, `impeccable-asset-producer`, `impeccable-documenter`, `impeccable-finish-reviewer`, `impeccable-manual-edit-applier`, `impeccable-motion-reviewer`. `impeccable-*` ajanları pbakaus/impeccable (Apache-2.0), kalanlar kendi dosyalarımız.

Bilerek alınmayanlar:
- Ruflo becerileri, ajanları ve komutları: çoğu kurulu olmayan `claude-flow` sunucusunu, sürümü sabitlenmemiş `npx` paketlerini ya da ücretli Flow Nexus hizmetini ister.
- Ruflo'nun ödeme yapan ajanı, her adımda kod çalıştıran kancaları ve claude-mem.
- Bilgisayarda açık Blender isteyen 94 beceri ve aynı işi anlatan öbür Blender setleri; `blender-studyo` bulutta tek başına yeterli.
- Başka projeye özel beceri ve ajanlar.

## Arif'in paketinden eklenenler (30 Aralık 2026)
| Beceri ya da ajan | Kaynak | Lisans | Değişiklik |
|---|---|---|---|
| `accessibility`, `performance`, `core-web-vitals` | [addyosmani/web-quality-skills](https://github.com/addyosmani/web-quality-skills), Arif'in paketindeki kopya; sürümü pakette yazmıyor | MIT | `accessibility` içinden kurulu olmayan `web-quality-audit` becerisine giden bağlantı çıkarıldı. |
| `ofice-design-director`, `ofice-motion-engineer`, `ofice-qa-verifier` (ajan) | Ortak-1 başlangıç kiti | Proje içi | Bu deponun dosyalarına ve `python3 kontrol.py` komutuna uyarlandı, model oturumdan alınır. |

Paketteki öbür 61 beceri ve 7 ajan burada zaten vardı; bizdeki kopyalar korundu.
