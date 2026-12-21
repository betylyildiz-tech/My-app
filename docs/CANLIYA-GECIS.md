# Canlıya geçiş rehberi

Uygulamanın gövdesi hazır. Canlıya geçerken yalnızca anahtarlar ve hesaplar eklenir. Kodu değiştirmek gerekmez.

## İki yer, iki kural

| Nerede | Ne yazılır | Kim görür |
|---|---|---|
| `config.js` (repo kökünde) | Herkese açık değerler: sunucu adresi, Google/Apple istemci kimlikleri, Stripe **yayınlanabilir** anahtarı (`pk_…`), Paddle istemci belirteci, StoreKit ürün kimliği, gizlilik politikası adresi | Uygulamayı açan herkes |
| Sunucudaki `.env` (şablon: `.env.example`) | Gizli değerler: Anthropic API anahtarı, Stripe gizli anahtarı (`sk_…`) ve webhook sırrı, Paddle API anahtarı, App Store ve Sign in with Apple özel anahtarları | Yalnızca sunucu |

Repo herkese açık ve uygulama statik bir sayfa. Bu yüzden `config.js` içine yazılan her şey internette görünür. Gizli bir anahtar oraya yazılırsa herkes kopyalayıp sizin hesabınızdan harcama yapabilir.

Banka bilgileri hiçbir dosyaya yazılmaz. Stripe, Paddle ya da App Store Connect panelinde "ödeme alınacak hesap" olarak girilir.

## Adımlar

1. **Sunucu:** Küçük bir sunucu (ör. Cloudflare Workers, Vercel, Render) kurun. Sunucunun karşılaması gereken uç noktalar:
   - `POST /api/chat`: uygulamanın gönderdiği mesajları Anthropic'e iletir. Anahtar `.env`'deki `ANTHROPIC_API_KEY`'dir.
   - `GET /api/capabilities`: `{"chat": true}` döner.
   - `DELETE /api/account`: kullanıcının sunucudaki tüm verisini siler. Apple ile giriş yapılmışsa Apple belirtecini de iptal eder (App Store kuralı).
2. **`config.js` → `api.baseUrl`:** Sunucunun adresini yazın. Bundan sonra:
   - Tüm `/api` istekleri sunucuya gider.
   - Ayarlar'daki "anahtar yapıştır" alanı kendiliğinden gizlenir.
   - "Hesabı sil" önce sunucuya `DELETE` gönderir, sonra cihazdaki verileri siler.
3. **Giriş:** `config.js` → `auth` içine Google istemci kimliğini ve Apple Services ID'yi yazın.
4. **Ödeme:** `config.js` → `payments.provider` değerini `stripe`, `paddle` ya da `storekit` yapın ve ilgili herkese açık kimlikleri doldurun. Gizli anahtarları sunucunun `.env` dosyasına yazın. Ödeme düğmesinin sağlayıcıya bağlanması ayrı bir iştir; şimdilik düğme "yakında" der.
5. **Yasal:** `config.js` → `legal.privacyPolicyUrl` ve `supportEmail` alanlarını doldurun. App Store bunları ister. Gizlilik politikası adresi doluysa Ayarlar → Veri ve gizlilik bölümünde bağlantı olarak görünür.
6. **Yayın:** `config.js` → `features.deviceApiKey` değerini `false` yapın ve `env` değerini `production` yapın.

`config.js` dosyası servis çalışanı tarafından önbelleğe alınır. Değiştirdikten sonra telefonda uygulama bir kez açılıp kapatılınca yeni değerler gelir.

## Uygulamada hazır olanlar

- **Yapay zeka onayı:** Asistan ilk kullanılmadan önce onay ekranı çıkar. Onay yoksa hiçbir mesaj ya da fotoğraf gönderilmez. Bu engel hem arayüzde hem ağ katmanında (`dev/pwa-head.html`) vardır. Onay, Ayarlar → Veri ve gizlilik → "Yapay zeka veri paylaşımı" anahtarıyla geri alınabilir.
- **Hesap silme:** Ayarlar → Veri ve gizlilik → "Hesabı sil". Ne silineceği gösterilir, onay istenir, sonra kalıcı olarak silinir ve uygulama sıfırdan açılır.
- **Demo kullanıcı:** Sunucu yokken hesap ve veriler yalnızca cihazda tutulur.

## "Seni özledim" bildirimi (App Store sürümü)

Hatırlatıcı yerel bildirimle çalışır, sunucu gerekmez. Uygulama Capacitor ile paketlenirken
`@capacitor/local-notifications` eklentisi kurulmalıdır (`npm i @capacitor/local-notifications && npx cap sync`).
Eklenti yoksa ya da uygulama web/PWA olarak açılmışsa kod hiçbir şey yapmaz. İzin, seri sayfası ilk açıldığında istenir.
