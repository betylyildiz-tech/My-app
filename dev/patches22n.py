# 22. tur (n) — görünüm 17. turdaki haline döner; 18–21. turların teknik düzeltmeleri kalır.
# patches.py içinden exec ile çalışır.
# Uygulamanın sahibi 18–21. turların görünümü değiştirdiğini söyledi; o turlar yalnızca teknik sorunlar
# için yapılmıştı. Estetik eklemeler kendi tur dosyalarından doğrudan çıkarıldı (her birinde "22n" notu var):
#  - Ana ekran: selamlamanın yanındaki seri çipi (19i) ve "Explore beauty areas" kapsülü (19h) yok.
#  - Tepsi tutamacı yine 17. turdaki ok; üç nokta / × ve History / Add / Hide etiketleri yok (19h, 20l, 21m).
#  - Menü altı: Courses / Saved / Settings etiketleri ve "Credits" kısayolu yok (19h, 20l, 21m).
#  - Ayarlar: "Yazı boyutu" ve "Sistem" teması yok; tema seçici ve varsayılan tema Açık / Koyu (18e);
#    "yalnızca test için" anahtar notu yok (19i); düğme boyları 17. turdaki gibi (round19g.css).
#  - Onboarding dil seçici yok (18a); dil cihazdan algılanır, Ayarlar'dan değişir.
#  - Profil: "Clear" bağlantısı yok, çipe yeniden dokunmak seçimi siler (18c); Kaydet düğmeleri yapışkan
#    çubukta değil formun sonunda (round18c.css); haplar arası boşluk 17. turdaki gibi (round19h.css);
#    giriş düğmeleri "Soon" rozetsiz (18d; dokununca "henüz açık değil" notu çıkar).
#  - Sohbet: "Sample reply" kapsülü yalnızca ekran okuyucuya (18d); ürün çizelgesinin altındaki ipucu yok (18c).
#  - Premium paneli 17. turdaki gibi (18d); "ödemeler henüz açık değil" notu düğmeye basınca çıkar.
#  - Onay panelinde yaş kutusu kalır; altına yazılan ipucu satırı yok (19h).
#  - Menü kataloğu satır aralığı ve başlık yeri 17. turdaki gibi (round18e.css, round20l.css); "Not medical
#    advice" ve ödül rakamlarının koyulaştırılmış rengi 17. turdaki gibi (round18e.css).
# ---------------------------------------------------------------- eski ayar kayıtları
# Kaldırılan yazı boyutu ve tema tercihi kayıtları cihazda kalmasın.
p("22n-eski-kayitlar", """  try {
    __remify();
  } catch {}""", """  try {
    __remify();
  } catch {}
  try {
    localStorage.removeItem(`adorn:text-size`), localStorage.removeItem(`adorn:theme-pref`);
  } catch {}""")
