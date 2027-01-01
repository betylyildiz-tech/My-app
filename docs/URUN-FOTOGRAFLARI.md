# Her ürüne fotoğraf: sunucuyu açma

Uygulama fotoğrafı şu sırayla bulur: gömülü fotoğraflar (`icons/urun/`) → cihazdaki önbellek → **fotoğraf sunucusu** → Open Beauty Facts → marka harfi. Sunucu kapalıyken o adım atlanır.

Sunucu (`server/`), ürünü 100 milyondan fazla ürünlük [Channel3](https://channel3.ai/developers) kataloğunda arar ve zemini temizlenmiş ana fotoğrafı verir.

## Açmak için
1. Channel3'te hesap açıp bir API anahtarı alın. Ayda 1.000 arama ücretsiz, sonrası arama başına 0,007 $ ([fiyatlar](https://channel3.ai/docs/pricing.md), Ocak 2027).
2. Ücretsiz bir Cloudflare hesabıyla, `server/` klasöründe:
   ```bash
   npx wrangler login
   npx wrangler kv namespace create URUN     # verdiği kimliği wrangler.toml'daki id'ye yazın
   npx wrangler secret put CHANNEL3_API_KEY  # anahtarı burada yapıştırın, dosyaya yazmayın
   npx wrangler deploy
   ```
3. Çıkan adresi `config.js` → `api.productImageUrl` alanına yazın, `dev/build.sh` çalıştırın, `sw.js` `CACHE` sürümünü artırın ve yayınlayın.

## Maliyet
- Eşleşen ürünün kimliği kalıcı saklanır; aynı ürün için ikinci kez arama ödenmez. Fotoğrafın kendisini almak ücretsizdir.
- `GUNLUK_ARAMA = 30` ayda en çok yaklaşık 930 yeni ürün demektir ve ücretsiz sınırın içinde kalır. Büyütürseniz ücret başlar.

## Doğruluk
- Kurallar `server/urun-esles.mjs` içinde; uygulama da aynı dosyayı kullanır. Marka, ayırt edici sözcükler, sayılar (%, SPF, No.) ve ürün türü tutmazsa fotoğraf gösterilmez.
- `node --test server/test.mjs`: gerçek mağaza başlıkları ve katalogdaki tüm ürünlerin birbiriyle karşılaştırılması.
- Yanlış çıkan bir ürünü düzeltmek için `test.mjs`'ye örneğini ekleyin, sonra kuralı değiştirin. KV'deki `urun:marka|ad` kaydı silinince ürün yeniden aranır.

## Koşullar
- Channel3 fotoğrafların uzun süre saklanmamasını ister; sunucu fotoğrafı en çok 6 saat tutar, kalıcı olarak yalnızca ürün kimliğini saklar.
- Channel3 fotoğraf hakları için güvence vermez; haklar mağaza ve markalardadır.
- Sunucuya yalnızca marka, ad ve tür gider.
