# Adorn — çalışma notları

Kullanıcıyla Türkçe konuş. Commit mesajları ve kod yorumları da Türkçe.

## Uygulamanın amacı (her değişiklikte dikkate al)
Adorn; looksmaxing, "glow up", onlarca adımlı güzellik ritüelleri ve gereksiz bakım alışverişi çılgınlığını azaltmak için var. İnsanlar ihtiyaçları olmayan ürünleri alıp kendilerine zarar veriyor; bundan yararlanan uygulamalar (ör. Umax) çıktı. Adorn kişiyi değiştirmeye ya da kötü hissettirmeye çalışmaz; olduğu gibi kabul eder ve en iyi versiyonuna yönlendirir.

- **Soru sormaz, hatırlar:** Kişiselleştirilmiş profil sayesinde gerçekten gerekmedikçe soru sormaz; bir kez öğrendiğini (saç yapısı, boya vb.) tekrar sormaz. Marketteki çalışan kişiyi tanımaz, ChatGPT ise her üründe aynı soruları sorup dakikalarca yazıştırır; Adorn bunun tersidir.
- **Tek fotoğraf yeter:** Alışverişte ürünün fotoğrafı çekilir, Adorn kişiye uyumunu hemen özetler (puan değil: uygunluk, neden al / neden alma, diğer kullanıcıların görüşleri).
- **Gereksiz alışverişe itmez:** Çantadaki ürünleri bilir, aynı ürünü tekrar tekrar önermez; az ve gerekli olanı öne çıkarır.
- **Öğretir:** Sosyal medyadaki rutin ve tutorial'ların yerine makyaj kursları; sıfırdan ilk çantayı oluşturmaktan profesyonel tavsiyelere kadar, kibar ve sade anlatım.
- **Seriler:** Glow up, ama kişiye en uygun ve sağlıklı ölçüde; baskı değil, küçük adımlar.
- **Sıcak ton:** Küçük övgüler. Bazen adıyla, bazen (cinsiyete göre) "günaydın güzellik" / "yakışıklı" gibi hitaplar; özellikle "teşekkürler", "hallettim" gibi kapanış mesajlarında. Abartmadan, ara sıra.
- **Gelir:** Şimdilik abonelik ve reklam. Reklam kredilerle, kullanıcının isteğiyle izlenir; birden çıkan rahatsız edici reklam yok. İleride önerilerde marka işbirlikleri olabilir; öneriler yine kişiye uygunluğa göre kalmalı.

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
