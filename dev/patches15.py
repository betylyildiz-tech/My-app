# On beşinci JS turu (CSS: round17.css):
# - Ürün ekleme alanındaki kamera düğmesi, uygulamanın başka yerlerinde kullanılan imza
#   kamera simgesini (yc, name: camera — iç içe iki daire) kullanır.
# - Ürün adı yer tutucusu marka örneği vermez (sponsor gibi durmasın); yalnızca ürün adını ister.
# Geri almak için patches.py'deki patches15 exec satırı kaldırılıp yeniden derlenir.
# patches.py içinden exec ile çalışır.

p("r17-adder-camera", """              onClick: () => v.current?.click(),
              children: (0, R.jsx)(H, {}),""", """              onClick: () => v.current?.click(),
              children: (0, R.jsx)(yc, { name: `camera` }),""")

p("r17-placeholder-en", """"adder.placeholder": `e.g. Maybelline Lash Sensational`""", """"adder.placeholder": `Product name`""")
p("r17-placeholder-tr", """"adder.placeholder": `örn. Maybelline Lash Sensational`""", """"adder.placeholder": `Ürün adı`""")
p("r17-placeholder-fi", """"adder.placeholder": `esim. Maybelline Lash Sensational`""", """"adder.placeholder": `Tuotteen nimi`""")
p("r17-placeholder-sv", """"adder.placeholder": `t.ex. Maybelline Lash Sensational`""", """"adder.placeholder": `Produktnamn`""")
