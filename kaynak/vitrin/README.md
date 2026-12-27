# 3B Galeri vitrini

Ana sayfadaki "3B Galeri" bölümü ve `/gallery/modeller` sayfası. Beş eser Blender'da kuruldu, tarayıcıda gerçek zamanlı döner.

- `eser.py` modeller (`python eser.py KLASOR`): her eser için `.blend`, `.glb` ve siteye giden `.bin` (50-120 KB; konum, normal, köşe gölgesi, gzip)
- `afis.py` küçük resimler ve duran afiş; `dunya_web.py` yerkürenin üç haritası
- `eserler.json` adlar, yazılar, malzemeler, parçaların nereye ayrılacağı, işaretli noktalar
- `vitrin3b.js` sahne, `vitrin.js` sayfa tarafı, `vitrin.css` görünüm; `yerlestir_vitrin.sh DEPO KLASOR` hepsini `academy/kampus3b/` içine derler. three.js kampüsle ortak `parca-*.js` dosyasındadır, ana sayfada ikinci kez inmez.
- `sayfa.py` `/gallery/modeller` sayfasını yazar, ardından `python3 kaynak/evren/uret.py` çalıştırılır.

Yeni eser: `eser.py` içine işlev, `eserler.json` ve `kaynak/evren/atlas.py` içindeki `ESER` listesine satır.
Eski bölüme dönmek için `atlas.py` içinde `vitrin(L)` yerine `lab(L)` yazın.
