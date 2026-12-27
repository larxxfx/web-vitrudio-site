# Rehberler: arşiv salonu

`/content-studio` sayfası kubbeli bir arşiv salonudur. Salon Blender'da kuruldu (`salon.py`), tabelalar ve ciltler sayfanın gerçek bağlantılarıdır; `uret.py` içindeki `arsiv_sayfa()` yazar.

- Yeni yazı `icerik.json` içine girince cildi kendiliğinden gelir. Cilt rengi konusundan (`KAPAK`), altın ipler `ilgili` listesinden gelir.
- Kaydedilenler ve okuma ilerlemesi yalnız ziyaretçinin cihazında tutulur (`localStorage`, `vitrudio-arsiv`).
- Salon: `python salon.py salon.png genis 2080 40`, `python salon.py dar.png dar 940 36`; ardından `yerlestir_arsiv.sh DEPO KLASOR`.
- `salon.py`, `kaynak/oda/oda.py` malzemelerini ve `kaynak/vitrin/eser.py` yerküresini kullanır.

Eski sayfaya dönmek için `uret.py` sonunda `arsiv_sayfa()` yerine `ana_sayfa()` yazın ve çalıştırın. Işıklı açılış, beş dizi, paylaşım kartları, "Yazıların arasında yürüyün" salonu ve takvim orada duruyor (aynı yazıları tekrar ettikleri için yeni sayfada yoklar).
