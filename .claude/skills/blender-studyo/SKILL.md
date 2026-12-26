---
name: blender-studyo
description: Blender ile 3B sahne, ürün görseli, model, animasyon ve web için GLB üretir; bilgisayarda açık bir Blender gerekmez, Claude'un bulut bilgisayarında bpy paketiyle ekransız çalışır. Kullanıcı Blender, 3B model, render, ürün sahnesi, dönen ürün, GLB, glTF, STL, FBX ya da .blend dediğinde, veya bir web sayfası, reklam ya da video için gerçek 3B görsel istediğinde kullan. Kullanıcının kendi bilgisayarında açık Blender varsa ve bağlıysa oradaki bağlantı araçlarını kullan.
license: MIT
---

# Blender Stüdyo (ekransız)

Blender burada penceresiz, `bpy` adlı resmî Python paketiyle çalışır. Betik yazarsın, sahneyi kurar, render alırsın ve çıkan görüntüye kendin bakarsın. Kullanıcı yalnızca sonucu görür; ondan Blender kurmasını isteme.

## Kurulum (oturum başına bir kez)

```bash
python3 --version
python3 -m venv ~/bpy-ortam && ~/bpy-ortam/bin/pip install bpy
~/bpy-ortam/bin/python <beceri>/scripts/studyo.py   # sürümü yazarsa hazır
```

- Her `bpy` sürümü tek bir Python sürümüyle çalışır: 5.3 ve 5.2 için 3.13, 5.0 için 3.11. "No matching distribution" çıkarsa Python'a uyan sürümü seç (`pip index versions bpy`).
- İndirme yaklaşık 430 MB. Yer ya da ağ yetmezse bunu söyle, render yapılmış gibi gösterme.
- Kullanıcının isteği dışında başka paket kurma.

## Bu ortamın sınırları

| Konu | Durum |
|---|---|
| Cycles (işlemci) | Çalışır. Her işte bunu kullan. |
| EEVEE ve Workbench | Ekran kartı ister, burada çalışmaz. Betikte açıkça `CYCLES` yaz, çünkü varsayılan EEVEE'dir. |
| `bpy.ops` ile ekran isteyen işler (heykel fırçası, görünüm yakalama) | Çalışmaz. Veri arayüzü (`bpy.data`, `bmesh`) kullan. |
| Uzun animasyon | Mümkün ama yavaş. Önce tek kareyi ölç, kare sayısıyla çarp, sonra karar ver. |
| `blender` komutu | Yok. Onu bekleyen beceri betikleri bu ortamda doğrudan çalışmaz. |

## İş akışı

1. **Hedefi yaz.** Ne üretilecek (kare görsel, dönen video, GLB), hangi boyut, tek görsel öncelik ne. Referans varsa önce ona bak.
2. **Kaba sahne.** Gerçek ölçüyle, metreyle kur (şişe 0,18 m). `studyo.py` işlevlerini kullan; bilinen bir işi baştan yazma.
3. **Küçük render.** 540 piksel, 32 örnek yaklaşık 15 saniye sürer. Görüntüyü aç ve bak: kadraj, ışık, siluet.
4. **Düzelt.** Her turda en çok göze batan bir iki şeyi değiştir. Yalnızca ışık ya da kamera değiştiyse sahneyi yeniden kurma.
5. **Kontrol.** `dort_aci` ile dört yönden bak, `denetle` ile açık kenar ve malzemesiz nesne ara.
6. **Son render ve teslim.** 1080 piksel, 96 örnek ya da üstü. PNG, `.blend` ve istenmişse GLB ver.

Betiğin hatasız bitmesi sonucun iyi olduğunu göstermez. Görüntüyü açmadan "bitti" deme.

## Başlangıç betiği

```python
import sys; sys.path.insert(0, "<beceri>/scripts")
import studyo as s

s.temiz_sahne()
vazo = s.donel("Vazo", [(0, 0), (.05, 0), (.07, .06), (.03, .16), (.04, .20), (.035, .20), (.025, .16), (.062, .06), (0, .01)])
s.ata(vazo, s.malzeme("Seramik", "#E9E1D4", puruz=.35, puruz_oynama=.08, kabartma=.05))
s.ata(s.fon([vazo]), s.malzeme("Fon", "#B9A48E", puruz=.8))
s.render_ayar(540, 675, 32)
s.studyo_isik([vazo], guc=2.0, dunya=.3)
s.kamera([vazo], netlik=5.6)
print(s.render("/tmp/cikti/vazo.png"))
```

`scripts/ornek_urun.py` cam şişe, metal kapak ve podyumla tam bir ürün sahnesi kurar; ürün işinde ondan başla.

| İşlev | İşi |
|---|---|
| `donel`, `kutu`, `silindir`, `fon` | Döndürülmüş gövde (şişe, bardak, kapak), pahlı kutu, silindir, köşesiz stüdyo fonu |
| `malzeme`, `cam`, `ata` | PBR malzeme, cam ve sıvı, nesneye atama |
| `studyo_isik`, `arka_isik` | Konunun boyutuna göre üç softbox; cam ve sıvının içini aydınlatan arka panel |
| `kamera` | Konuyu kadraja sığdırır; `netlik` arka planı bulanıklaştırır |
| `render`, `dort_aci`, `denetle` | Render ve ölçüm, dört yönden kontrol, ağ denetimi |
| `glb`, `donen_tabla`, `kaydet` | Web dosyası ve geri okuma, tam tur dönüş, `.blend` |

## İyi görünmesi için

- Jilet gibi kenar ucuz görünür. Sert yüzeylere 1 ile 3 mm pah ver.
- Düz renk yerine pürüz oynaması ve hafif kabartma kullan. Metalde pürüz 0,15 ile 0,35, sıvada 0,7 ile 0,9 iyi durur.
- Cam karanlıkta siyah çıkar. Arkasına `arka_isik` koy; koyu cam rengi yerine açık renk seç, renk kalınlıkla koyulaşır.
- Az nesne, tek renk ailesi, tek vurgu. 70 ile 100 mm mercek ürünü bozmaz.
- Başkasının marka, logo ya da karakterini modelleme.

## Blender 5 ile değişenler

Eski örneklerin çoğu burada hata verir.

| Eski | Blender 5.3'te |
|---|---|
| `BLENDER_EEVEE_NEXT` | `BLENDER_EEVEE` (burada zaten kullanılmaz) |
| `action.fcurves` | Yok; eylemler katmanlı. Anahtar kareyi `keyframe_insert` ile ekle |
| `scene.node_tree` | Yok; birleştirme için `scene.compositing_node_group` |
| Yeni malzemede `use_nodes = True` | Gerekmez, düğümler hazır gelir |
| Gökyüzünde `NISHITA` | `SINGLE_SCATTERING` ya da `MULTIPLE_SCATTERING` |

Emin olmadığın ad için internetteki örneğe değil, çalışan sürüme sor: `print(nesne.bl_rna.properties.keys())`.

## Teslim

- **Site deposunda:** denemeleri, `.blend` dosyalarını ve ara renderları depo dışında tut (`/tmp/cikti`). Depoya yalnızca sayfada kullanılacak son görseli ya da GLB'yi koy; kökteki dosyalar yayına çıkabilir.
- **Web:** GLB. 1 MB altı iyi, 3 MB üstünü sadeleştir. Kabartma ve pürüz oynaması düğümle yapıldığı için GLB'ye geçmez; gerekiyorsa düz değer ver ya da dokuya pişir. Cam, tarayıcıda Cycles'taki gibi görünmez.
- **Video:** kareleri PNG al, sonra `ffmpeg -framerate 24 -i k/%03d.png -c:v libx264 -crf 18 -pix_fmt yuv420p film.mp4`.
- **Baskı:** `bpy.ops.wm.stl_export`; önce `denetle` çıktısında açık kenar 0 olmalı.
- **Unreal:** `bpy.ops.export_scene.fbx`. Motorda denemediysen bunu söyle.
- Neyi ölçtüğünü, neyi deneyemediğini tek cümleyle yaz.

## Güvenlik

- Başkasından gelen `.blend` dosyasında betik çalıştırmayı açma (`use_scripts=False`).
- İnternetten bulunan Blender betiğini okumadan ve kullanıcıya sormadan çalıştırma.
- Ücretli 3B üretim servisi ya da API anahtarı isteyen yolu kullanıcı istemeden açma.
