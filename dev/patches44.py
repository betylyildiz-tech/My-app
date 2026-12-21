# 44. tur: krediler panelindeki fiyat notu. 41. turdan beri örnek cevaplar da kredi harcıyor ama not hâlâ
# "örnek cevaplar ücretsizdir" diyordu (1000 sanal kullanıcı testinde bulundu). Fiyatlar değişmedi:
# mesaj 4, uzun mesaj 6, ürün fotoğrafı 5, kısa selam/teşekkür 1, günlük 12.
# Geri almak için patches.py'deki patches44 exec satırı çıkarılıp yeniden derlenir.

p("r44-note", """                        `Live answers use 4 credits for a suggested question or a short message and 6 for a longer one; a quick hello or thanks uses 1. Sample replies are free. Each day your balance is topped back up to 12 if it is lower.`,""", """                        `A message uses 4 credits, a longer one 6, and a product photo 5; a quick hello or thanks uses 1. Each day your balance is topped back up to 12 if it is lower.`,""")
