# Adorn — çalışma notları

Kullanıcıyla Türkçe konuş. Commit mesajları ve kod yorumları da Türkçe.

## Yapı
- `index.html` derlenmiş çıktıdır; **elle düzenleme**. Kaynak: `dev/prototip.html` + `dev/patches*.py` + `dev/*.css` + `dev/pwa-head.html`.
- `dev/prototip.html` özgün prototiptir; tasarımı (renkler, fontlar, ikonlar, logo) olduğu gibi kalır, düzenlenmez.
- JS değişiklikleri: prettier'dan geçmiş `dev/app.pretty.js` üzerinde tam metin eşleşmeli yamalar (`p(ad, eski, yeni)`). Her yama tam bir kez eşleşmeli; zincirdeki önceki yamaların çıktısına göre yazılır.
- Yeni bir tur: `dev/patchesN.py` (+ gerekirse `dev/roundN.css`) ekle, `patches.py` sonundaki `exec` satırlarına ekle, CSS'i `dev/build.sh` içindeki `CSS=` listesine ekle, `dev/README.md` dosya listesini ve kök `README.md`'yi güncelle.
- Kullanıcıya görünen yeni İngilizce metinlerin çevirileri `l10n/*.json` içine (İngilizce metin → çeviri) eklenir.

## Derleme
```bash
dev/build.sh          # index.html'i yeniden üretir (araçları ilk seferde kurar)
dev/build.sh --check  # index.html kaynaklarla uyumlu mu
```
Değişiklik yayına gidecekse `sw.js` içindeki `CACHE` sürümünü bir artır.

## Yayın
`main`'e push → `.github/workflows/pages.yml` siteyi `gh-pages` dalına kopyalar → https://betylyildiz-tech.github.io/My-app/
