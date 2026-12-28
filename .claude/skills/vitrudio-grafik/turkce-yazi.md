# Türkçe dizgi

- **Büyük harf:** i → İ, ı → I. HTML'de `lang="tr"` olmadan `text-transform: uppercase` yanlış çevirir. En güvenlisi büyük harfi elle yazmak: VİTRUDİO, ZEYTİNYAĞI.
- **Yazı tipi sınaması:** seçmeden önce şunu diz ve bak: `İĞŞÇÖÜ ığşçöü 4.900 TL ₺`. Ğ'nin yayı, Ş ve Ç'nin çengeli yazının geri kalanıyla aynı kalınlıkta olmalı.
- **Satır aralığı:** büyük harfli çok satırlı başlıkta İ ve Ğ üst satıra, Ş ve Ç alt satıra değer. 0,95'in altına inme; inersen satırları değiştir, harfler çarpışmasın.
- **Bitişik harf:** fi birleşimi noktayı yutar, "fı" ile karışır. `lang="tr"` çoğu yazı tipinde bunu düzeltir; başlıkta gözle bak, gerekirse `font-variant-ligatures: no-common-ligatures`.
- **Tırnak:** “böyle”, içteki ‘böyle’. Kesme işareti ’: Mut’ta, Arif’in.
- **Sayı:** 4.900 TL, 12,5 cm, %20 (işaret önde, boşluksuz). Sayı ile birim ayrı satıra düşmesin (`&nbsp;`).
- **Saat ve aralık:** 09.00–20.00, Salı–Cumartesi.
- **Satır bölme:** başlığı anlamına göre böl. "Mut’ta bir / bahçe" değil, "Mut’ta / bir bahçe".
- **Heceleme:** `lang="tr"` ile `hyphens: auto`. Başlıkta heceleme olmaz.
