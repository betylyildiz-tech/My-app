# Elli ikinci tur: silince her şey sıfırlanır, alfabetik dil listesi.
# - "Hesabı sil" ve "Her şeyi temizle" kredileri de sıfırlar; bir sonraki açılış 12 krediyle başlar.
#   (Silip yeniden başlamak ücretsiz kredi verir; bunu ancak sunucu tarafı bakiye önler.)
# - Dil listesi harf sırasındadır: önce Latin harfliler A-Z, sonra Kiril, Arap ve Doğu Asya yazıları.
# Geri almak için patches.py'deki patches52 exec satırı çıkarılıp yeniden derlenir.

# ---------------------------------------------------------------- silince krediler de gider
p("r52-keep", """  // Kişisel olmayan kredi sayacı (bakiye + bugünkü haklar) silmede bilerek korunur;
  // yoksa silip yeniden başlamak sınırsız kredi verirdi. Kalıcı çözüm sunucu tarafı bakiyedir.
  var __KEEP = [`adorn:credits`];
""", """  // 52: silmek baştan başlamaktır, krediler de sıfırlanır. Kötüye kullanımı ancak sunucu tarafı bakiye önler.
""")
p("r52-keep2", """          (n.indexOf(`adorn`) === 0 || n === `hasSeenOnboarding`) &&
          !__KEEP.includes(n) &&
""", """          (n.indexOf(`adorn`) === 0 || n === `hasSeenOnboarding`) &&
""")
p("r52-t1", """`Your personal data is gone. Only a small credit counter stays on this device to prevent misuse of free credits. Adorn will start fresh.`""", """`Your personal data is gone. Adorn will start fresh.`""")
p("r52-t2", """`A small credit counter (your balance and today’s free-credit use) stays on this device to prevent misuse of free credits, so deleting doesn’t reset it.`""", """`Your credits start over too.`""")
p("r52-t3", """`“Delete account” removes your personal data. A small credit counter (your balance and today’s free-credit use) stays on this device to prevent misuse of free credits. It contains nothing about you.`""", """`“Delete account” removes your personal data from this device and resets your credits.`""")
p("r52-t4", """“Delete account” removes all of it permanently, except a small credit counter that keeps the daily limits fair.`""", """“Delete account” removes all of it permanently.`""")
p("r52-t5", """`Permanently deletes your account and personal data. A small credit counter stays on this device.`""", """`Permanently deletes your account and personal data.`""")
p("r52-t6", """removes your personal data from this device at any time; only the credit counter stays.`""", """removes your personal data from this device at any time.`""")
p("r52-t7", """from this device. Your credit balance and today’s free-credit use are kept. This can’t be undone.`""", """from this device. Your credits start over too. This can’t be undone.`""")

# ---------------------------------------------------------------- diller harf sırasında
p("r52-lang", """      { code: `en`, name: `English` },
      { code: `tr`, name: `Türkçe` },
      { code: `es`, name: `Español` },
      { code: `fr`, name: `Français` },
      { code: `de`, name: `Deutsch` },
      { code: `it`, name: `Italiano` },
      { code: `pt`, name: `Português` },
      { code: `ru`, name: `Русский` },
      { code: `ar`, name: `العربية` },
      { code: `zh`, name: `中文` },
      { code: `ja`, name: `日本語` },
      { code: `ko`, name: `한국어` },
      { code: `fi`, name: `Suomi` },
      { code: `sv`, name: `Svenska` },
""", """      { code: `de`, name: `Deutsch` },
      { code: `en`, name: `English` },
      { code: `es`, name: `Español` },
      { code: `fr`, name: `Français` },
      { code: `it`, name: `Italiano` },
      { code: `pt`, name: `Português` },
      { code: `fi`, name: `Suomi` },
      { code: `sv`, name: `Svenska` },
      { code: `tr`, name: `Türkçe` },
      { code: `ru`, name: `Русский` },
      { code: `ar`, name: `العربية` },
      { code: `zh`, name: `中文` },
      { code: `ja`, name: `日本語` },
      { code: `ko`, name: `한국어` },
""")
