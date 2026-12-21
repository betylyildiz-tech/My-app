# 44. tur: krediler biraz daha ulaşılabilir. 1000 sanal kullanıcı testinde krediler 3. işlemde bitiyordu;
# artık günlük 12 kredi 4. mesajda biter: hazır soru ve kısa mesaj 3, uzun mesaj 5, ürün fotoğrafı 4,
# kısa selam/teşekkür 1. Krediler panelindeki "örnek cevaplar ücretsizdir" notu (41. turdan beri yanlıştı)
# gerçek fiyatları söyler.
# Geri almak için patches.py'deki patches44 exec satırı çıkarılıp yeniden derlenir.

p("r44-note", """                        `Live answers use 4 credits for a suggested question or a short message and 6 for a longer one; a quick hello or thanks uses 1. Sample replies are free. Each day your balance is topped back up to 12 if it is lower.`,""", """                        `A message uses 3 credits, a longer one 5, and a product photo 4; a quick hello or thanks uses 1. Each day your balance is topped back up to 12 if it is lower.`,""")

p("r44-cost", """    // 26: uygulamanın hazır soruları 4; kendi yazdığın kısa mesaj 4, uzun mesaj (120+ karakter) 6
    if (__preset) return 4;
    return t.length <= 120 ? 4 : 6;""", """    // 44: hazır sorular ve kısa mesaj 3, uzun mesaj (120+ karakter) 5; 12 kredi 4. mesajda biter
    if (__preset) return 3;
    return t.length <= 120 ? 3 : 5;""")

p("r44-photo-live", """      if (!__spend(5)) return;
      let __paid = __adornPremium ? 0 : 5;""", """      if (!__spend(4)) return;
      let __paid = __adornPremium ? 0 : 4;""")

p("r44-photo-demo", """      // 41: demoda fotoğraf da canlıdaki gibi 5 kredi
      if (!__spend(5)) return;""", """      // 41/44: demoda fotoğraf da canlıdaki gibi 4 kredi
      if (!__spend(4)) return;""")
