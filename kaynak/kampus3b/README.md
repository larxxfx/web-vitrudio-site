# 3B kampüs (Academy ana sayfası)

Kampüs Blender'da kuruldu, ışığı dokulara işlendi, sayfada Three.js ile döner. Yayınlanan dosyalar `academy/kampus3b/` içindedir; bu klasör yayınlanmaz.

- `acilis.js`, `acilis.css`: sayfadaki davranış ve yerleşim. Sayfa önce sabit görselle açılır, sahne sonra yüklenir. Az hareket ayarında, veri tasarrufunda, WebGL 2 olmayan ya da zayıf cihazda sabit görsel kalır.
- `kampus3b.js`: sahne. `derle.sh` tek dosyaya derler (three 0.170.0, gsap, esbuild). `yerlestir.sh DEPO` hepsini yerine koyar.
- `kampus.py`, `orgu.py`, `yapilar.py`, `malzeme.py`, `bitki_gercek.py`: Blender modeli (bpy 5.3.1). `zemin.py`, `agac.py`, `bina.py`: ışığı dokuya işler. `paketle.py`: web dosyalarını üretir. `dene.py`: tarayıcısız görüntü.

## Eski görsele dönmek
Bu değişikliği getiren PR'ı GitHub'da "Revert" ile geri alın. Emir'in görselleri `academy/img/kampus/`, yerleşimi `academy/kampus.css` içinde aynen duruyor.
