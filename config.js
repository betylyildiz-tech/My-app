/*
 * Adorn — merkezi yapılandırma (uygulamanın tek ayar dosyası)
 *
 * ÖNEMLİ: Bu dosya uygulamayla birlikte herkese açık olarak yayınlanır (repo da herkese açık).
 * Buraya YALNIZCA herkese açık değerler yazılır: istemci kimlikleri, "publishable" anahtarlar,
 * ürün kimlikleri ve sunucu adresi.
 *
 * Buraya ASLA yazılmayacaklar (sunucudaki .env dosyasında durur, bkz. .env.example):
 *   - Anthropic API anahtarı (sk-ant-…)
 *   - Stripe gizli anahtarı (sk_live_…) ve webhook sırrı
 *   - Paddle API anahtarı, App Store Connect / Sign in with Apple özel anahtarları
 *   - Banka bilgileri (bunlar Stripe / Paddle / App Store Connect panelinde girilir, kodda hiç yer almaz)
 *
 * Canlıya geçiş adımları: docs/CANLIYA-GECIS.md
 */
window.ADORN_CONFIG = {
  // 'demo': sunucusuz çalışır, demo kullanıcı cihazda tutulur. 'production': sunucu adresiyle çalışır.
  env: 'demo',

  api: {
    // Kendi sunucunun adresi, ör. 'https://api.adorn.app'. Boşken uygulama sunucusuz (demo) çalışır.
    // Doluyken tüm /api istekleri buraya gider; Anthropic anahtarı sunucuda durur ve
    // Ayarlar'daki "anahtar yapıştır" alanı kendiliğinden gizlenir.
    baseUrl: '',
    // Sunucudaki uç noktalar (baseUrl'e eklenir)
    chat: '/api/chat',
    capabilities: '/api/capabilities',
    // Ürün fotoğrafı sunucusu (server/), ör. 'https://adorn-urun-foto.<hesap>.workers.dev'. Sohbet sunucusundan
    // bağımsızdır, tek başına açılabilir. Boşken yalnızca gömülü fotoğraflar ve Open Beauty Facts kullanılır.
    // Kurulum: docs/URUN-FOTOGRAFLARI.md
    productImageUrl: '',
    deleteAccount: '/api/account', // DELETE: hesabı ve sunucudaki tüm verileri siler
    // Sunucusuz demo modunda kullanılan Claude modeli
    model: 'claude-opus-5-5'
  },

  auth: {
    // Google Cloud Console > OAuth istemci kimliği (Web). Yetkili kaynak: sitenin adresi
    googleClientId: '',
    // Apple Developer > Services ID ve Apple'a kayıtlı dönüş adresi
    appleClientId: '',
    appleRedirectURI: 'https://betylyildiz-tech.github.io/My-app/'
  },

  payments: {
    // 'none' | 'stripe' | 'paddle' | 'storekit'. 'none' iken "Abone ol" düğmesi "yakında" der.
    provider: 'none',
    priceLabel: '€6',
    // Stripe: yalnızca yayınlanabilir anahtar (pk_live_… / pk_test_…) ve fiyat kimliği
    stripePublishableKey: '',
    stripePriceIdMonthly: '',
    // Paddle: istemci belirteci (client-side token) ve fiyat kimliği
    paddleClientToken: '',
    paddlePriceIdMonthly: '',
    paddleEnvironment: 'sandbox', // 'sandbox' | 'production'
    // App Store (StoreKit): App Store Connect'te oluşturulan abonelik ürün kimliği
    storeKitProductIdMonthly: 'app.adorn.premium.monthly'
  },

  legal: {
    // App Store, gizlilik politikası ve destek için herkese açık bir adres ister.
    // privacy.html / terms.html bu config'i okur; aşağıdaki alanlar boşken "uygulama içi Destek"e yönlendirir.
    privacyPolicyUrl: 'https://betylyildiz-tech.github.io/My-app/privacy.html',
    termsUrl: 'https://betylyildiz-tech.github.io/My-app/terms.html',
    // Veri sorumlusunun adı ve adresi (KVKK / GDPR). Doluyken politika sayfalarında ve uygulamada gösterilir.
    controllerName: '',
    controllerAddress: '',
    // Gizlilik başvuruları ve destek için e-posta
    supportEmail: ''
  },

  features: {
    // Sunucu yokken Ayarlar'da kişisel Anthropic anahtarı yapıştırma alanını gösterir (yalnızca demo/test).
    // Yayında false yapın ya da api.baseUrl'i doldurun.
    deviceApiKey: true
  }
};

// Eski kod için: giriş ayarları window.ADORN_AUTH adıyla da okunur
window.ADORN_AUTH = window.ADORN_CONFIG.auth;
