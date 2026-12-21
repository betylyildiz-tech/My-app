# 44. tur: kredi fiyatları. 1000 sanal kullanıcı testinde kişilerin çoğu 2-3 sorudan sonra krediyi bitirdi
# ve uygulamanın ana vaadi olan ürün taramasını yapamadı. Günlük 12 kredi aynı kalır; mesaj 2 (uzun mesaj 3),
# fotoğraf/tarama 3, kısa selam ve teşekkür 1 kredi. Krediler panelindeki "örnek cevaplar ücretsiz" notu
# 41. turdan beri yanlıştı; artık gerçek fiyatları söyler.
# Geri almak için patches.py'deki patches44 exec satırı çıkarılıp yeniden derlenir.

p("r44-cost", """    // 26: uygulamanın hazır soruları 4; kendi yazdığın kısa mesaj 4, uzun mesaj (120+ karakter) 6
    if (__preset) return 4;
    return t.length <= 120 ? 4 : 6;""", """    // 44: hazır sorular ve kısa mesaj 2, uzun mesaj (120+ karakter) 3
    if (__preset) return 2;
    return t.length <= 120 ? 2 : 3;""")

p("r44-photo-live", """      if (!__spend(5)) return;
      let __paid = __adornPremium ? 0 : 5;""", """      if (!__spend(3)) return;
      let __paid = __adornPremium ? 0 : 3;""")

p("r44-photo-demo", """      // 41: demoda fotoğraf da canlıdaki gibi 5 kredi
      if (!__spend(5)) return;""", """      // 41/44: demoda fotoğraf da canlıdaki gibi 3 kredi
      if (!__spend(3)) return;""")

p("r44-note", """                        `Live answers use 4 credits for a suggested question or a short message and 6 for a longer one; a quick hello or thanks uses 1. Sample replies are free. Each day your balance is topped back up to 12 if it is lower.`,""", """                        `A message uses 2 credits, a longer one 3, and a product photo 3; a quick hello or thanks uses 1. Each day your balance is topped back up to 12 if it is lower.`,""")
