# Otuz altıncı tur: seri sayfasında övgü sırası. "You got it!" yerine sondan bir önceki adımda
# "Almost there!" çıkar: ilk adımlar "Nice!", sondan bir önceki "Almost there!", son adım "Perfect!".
# Geri almak için patches.py'deki patches36 exec satırı çıkarılıp yeniden derlenir.

p("r36-praise", """      // Övgü sırası: son adımda "Perfect!", öncekilerde sırayla "Nice!" ve "You got it!"
      l = d ? (d >= a.length ? `Perfect!` : d % 2 ? `Nice!` : `You got it!`) : ``;""", """      // Övgü sırası: son adımda "Perfect!", sondan bir öncekinde "Almost there!", öncekilerde "Nice!"
      l = d ? (d >= a.length ? `Perfect!` : d === a.length - 1 ? `Almost there!` : `Nice!`) : ``;""")
