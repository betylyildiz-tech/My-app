# On dördüncü tur: kredi panelindeki günlük ödül satırında "glow-up" yerine "streak".
# - "Finish today’s glow-up" → "Complete today’s streak" (Türkçe "Bugünkü serini tamamla").
# Seri sayfası başlığı ve program adları "Glow-up" olarak kalır.
# Geri almak için patches.py'deki patches14 exec satırı kaldırılıp yeniden derlenir.
# patches.py içinden exec ile çalışır.

p("r14-credit-streak", """          title: I(`Finish today’s glow-up`),""", """          title: I(`Complete today’s streak`),""")
