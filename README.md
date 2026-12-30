# Adorn — Beauty that understands you

Adorn prototipinin telefona kurulabilen (PWA) sürümü. Derleme adımı gerektirmez; GitHub Pages'te statik dosya olarak yayınlanır.

**Canlı adres:** https://betylyildiz-tech.github.io/My-app/

## Prototipe eklenenler

Tasarım, renkler, fontlar, ikonlar ve logo prototipteki gibi kaldı. Eklenen ve değişenler:

- **İki yol:** Açılışta "Makyajla ilgileniyor musun?" sorusu sorulur.
  - **Evet:** Kısa sorularla klasik moda geçilir.
  - **Hayır:** Sorular atlanır. Makyaj alanları, kurslar, makyaj glow-up'ı, profildeki makyaj bölümü ve makyaj önerileri gizlenir; uygulama cilt ve saç bakımına odaklanır. Bu tercih sonradan Ayarlar → "Makyaj içeriği" ile değiştirilebilir.
- **Akıcı sorular:** Onay butonu yok; seçeneğe dokununca bir sonraki soruya geçilir. Seçilen hafifçe büyür, diğerleri solar. Seçenekler yuvarlak hap biçimindedir.
- **Tek seferlik karşılama:** "Hoş geldin! Ben Adorn, kişisel asistanınım. Birbirimizi tanıyalım mı?" Ardından Profil açılır. "Güzellik profili" başlığı "Profil" oldu.
- **Ana sayfa:** "Odaklı sohbet" başlığı ve özet çipleri kaldırıldı. Konu seçilince yalnızca "Adorn sohbeti bu konuya odaklı tutacaktır." yazar.
- **Seri:** Menüde (iki çizgi simgesi) kataloğun altında, profilin üstünde bir kart olarak durur; dokununca tüm ekranı kaplayan kendi sayfasında açılır.
  - **Programlar:** Genel bir şablon yerine belirli hedefler: Sivilcesiz cilt, Cam cilt, Hassas cilde huzur, Güçlü saçlar (makyaj yolunda ayrıca Makyaj glow-up'ı). Her biri 30 günlük, günde üç görevli.
  - **Alev halkası:** Ortada alev biçiminde bir gösterge var. Günün görevleri tamamlandıkça alev alttan yukarı kahve tonlarında dolar; dolarken kısa bir titreme ve çevresinde yumuşak parıltılar olur. Çevresindeki açık tonlu halka 30 günlük ilerlemeyi gösterir.
  - **Görevler:** Dokununca kutu şarj gibi dolar, tok bir titreşim gelir. Parmak ekrandan kalkınca görev kaybolur.
- **Gerçek yapay zeka:** Ayarlar → Rehberlik → "Canlı cevaplar" alanına bir Anthropic API anahtarı girilince sohbet ve fotoğraf yorumu Claude'dan canlı gelir (model: Claude Opus 5.5). Anahtar yalnızca o cihazda saklanır ve doğrudan Anthropic'e gönderilir. Anahtar yoksa uygulama yerleşik örnek yanıtlarla çalışır.
- **Görünüm:** Yazma çubuğu tam yuvarlak ve yarı saydam. Satırlar, düğmeler ve sohbet balonları yumuşak, esnek animasyonlarla tepki verir. Sohbet ve seride dokunuşlara kısa bir titreşim eşlik eder. Palet beyaz, bej, siyah ve kahvedir; turuncu tonlar kaldırıldı.
- **Üst düğmeler:** Geçmiş ve + (ürün ekle) düğmeleri kapalı tepside durur; ok işaretine dokununca ya da kaydırınca belirir.
- **Logo:** Sol üstteki adorn yazısına dokununca her zaman yeni, konusuz bir sohbet (Good morning sayfası) açılır. Bir konu seçildiğinde konunun adı logonun yanında ince yazıyla görünür.
- **Menü:** Konu kataloğu ekranın üst yarısında, düz bir çark gibi aşağı yukarı döner; satırlar yana kaymaz. Üstteki ve alttaki seçenekler yarı saydam görünür. Altındaki seri kartı yalnızca gün sayısını gösterir.
- **Onboarding:** Seçilen seçenekte çerçeve yoktur; seçenek açık bej olur, hafifçe yukarı kalkar ve altı gölgelenir.
- **Profil:** Bütçede birden fazla seçenek seçilebilir.
- **Çanta bildirimi:** "Çantana eklendi" bildirimine dokununca çanta açılır.
- **Tanıtım turu:** İlk açılışta dört adımlık kısa bir tur gösterilir; "Atla" ile geçilebilir.
- **Medikal uyarı:** Yazma çubuğunun altında kısa "Tıbbi tavsiye değildir" yazar; dokununca açıklaması açılır.
- **Kullanım politikaları:** Ayarlar'da yapay zekanın nasıl çalıştığı, tıbbi tavsiye olmadığı ve verilerin nasıl tutulduğu anlatılır. Uygulama içinde "Claude" ibaresi geçmez; yalnızca politika metni, mesajların gönderildiği sağlayıcı olarak Anthropic'i belirtir.
- **Hayır yolu profilinde** göz rengi bölümü gösterilmez.
- **14 dil:** İngilizce, Türkçe, İspanyolca, Fransızca, Almanca, İtalyanca, Portekizce, Rusça, Arapça, Çince, Japonca, Korece, Fince, İsveççe. Çeviriler `l10n/` içinde hazır durur; sunucu veya internet olmadan çalışır. Örnek sohbet yanıtları da çevrilir.
- **Akıcılık:** Eski mesajlar okunurken üst çubuk ve yazma çubuğu ekranda kalır. Kaydırılan kartlardaki gereksiz bulanıklık efekti kaldırıldı; örnek yanıt beklemesi kısaldı. Telefonda alttan açılan paneller tam genişlikte açılır.
- **PWA:** Ana ekrana kurulur, kendi penceresinde açılır, internetsiz de çalışır.
- **Varsayılan dil İngilizce:** Kayıtlı bir tercih yoksa uygulama İngilizce açılır; dil Ayarlar → Görünüm → Dil'den değiştirilir.
- **Yüz taraması (Profil → "Cildini tara"):** Ön kamera, oval yüz kılavuzu ve tarama ışığıyla fotoğraf çekilir (ya da galeriden seçilir) ve cilt sorunları ile makyaj hakkında yorum için yapay zekaya gönderilir. Canlı cevaplar kapalıysa Ayarlar'a yönlendirir.
- **Premium altın hüzme:** Premium açıkken satır ve ana düğmelere basınca altından altın bir ışık yükselir, kenarında ince bir parıltı dolaşır.
- **Enter ile gönderme:** Klavyedeki satır atlama tuşu mesajı gönderir (bilgisayarda Shift+Enter yeni satır açar).
- **Krediler:** Kısa mesaj 3, uzun mesaj 5 kredi; fotoğraf analizi 5 kredi. Her gün 12 ücretsiz kredi. Krediler üst çubukta küçük "a" harfli altın para olarak görünür; bitince kredi paneli açılır.
- **Kredi kazanma görevleri:** Kısa reklam izle (+4, günde 3 kez; her izlemeden sonra kalan hak gösterilir), günlük giriş (+2, son alımdan tam 24 saat sonra), arkadaşını davet et (+10, yalnızca paylaşım menüsünden gerçekten paylaşılınca), bugünün glow-up görevlerini bitir (+2). Seri paylaşmak artık kredi vermez.
- **Premium (aylık 6 €):** Sınırsız mesaj. "Premium'a geç" kredi panelinde ve Ayarlar'da; fiyat ekranı açılır. Ödeme henüz bağlı değil.
- **Premium mesaj çubuğu (46. tur):** Altın çizgi çubuğun iki ucunda parlar, ortaya doğru kaybolur; gönder düğmesi ince bir altın halkadır. Kalın dış halka kalktı, altının tonu ve altın "adorn" yazısı aynı.
- **Seri paylaşım kartı:** Seri sayfasındaki Paylaş düğmesi Adorn logolu, seri günü ve programı yazan bir görsel kart oluşturur.
- **Profil resmi:** Cilt rengi yerine adın baş harfi görünür; Profil'de fotoğraf eklenebilir, değiştirilebilir, kaldırılabilir.
- **Apple / Google ile giriş:** Profil'in başında "Apple ile devam et" ve "Google ile devam et" düğmeleri. Çalışması için `config.js` içindeki `auth` bölümüne Google istemci kimliği ve Apple Services ID yazılmalı.
- **Kısa cevaplar, "+" ile ayrıntı:** Sohbet cevabı önce yalnızca kısa bir giriş, rakamlar (ürün incelemesinde uygunluk puanı) ve ürünlerin uygunluk yüzdesini gösteren bir çizelgeyle gelir. Neden ve nasıl anlatan orta/uzun açıklama, ritüel adımları, yüz haritası ve ayrıntılı ürün kartları "Cevabın tamamını oku" (+) düğmesine basınca açılır. Canlı cevaplarda Claude kısa girişi ve uzun açıklamayı ayrı yazar; örnek cevaplar da aynı düzende.

- **App Store cilası (8. tur):** Renk, logo, görseller ve yerleşim aynı kaldı. Yazı boyutları, satır yükseklikleri ve harf aralıkları Apple HIG ölçeğine göre dengelendi. Düğmeler basınca hızlıca küçülür, bırakınca yay gibi yerine oturur. Cam yüzeylerin üst kenarında ince bir ışık var.
- **Onboarding:** İlk karede açılır; kayıtlı veri ya da sunucu beklenmez. Arka planda sabit buğulu görüntü yerine paletin tonlarıyla çok yavaş akan bir sıvı ışık var (yalnızca CSS, WebGL yok). WebGL arka planı onboarding bitince başlar. Sorular arası geçiş yönlüdür (ileri sağdan, geri soldan) ve yaylıdır. Sorular sırasında sol altta küçük, soluk bir adorn logosu durur.
- **Yapay zeka onayı:** Asistan ilk kullanılmadan önce bir onay paneli çıkar: "Sohbet ve asistan deneyimini sunabilmek için yazdığınız mesajlar ve ilgili bağlam verileri, yapay zeka işleme ortağı olarak Anthropic (Claude API) sunucularına güvenli şekilde iletilmektedir." Onay verilmeden hiçbir mesaj ya da fotoğraf gönderilmez (arayüzde ve ağ katmanında engellenir).
- **Ayarlar → Veri ve gizlilik:** Gizlilik ve veri politikası, "Yapay zeka veri paylaşımı" anahtarı ve "Hesabı sil". Hesap silme ne silineceğini gösterir, onay ister, tüm verileri kalıcı olarak siler ve uygulamayı sıfırdan açar.
- **Temizlik:** Gizli geliştirici seçenekleri ve sahte premium anahtarı kaldırıldı. Ayarlar'daki "Premium'a geç" artık kredi panelini çekmecenin arkasında açmıyor (önceden paneldeki düğmelere dokunulamıyordu).
- **Seri ekranı yenilemesi (10. tur):** Kahveden altına geçen kalın ilerleme halkası, hafif ışıldayan alev ve büyük gün sayısı; "Sonraki" yazısı ilerleme çubuklu bir rozet hapı; kesik çizgili zincir yerine 30 günlük kapsül takvim (zincir ancak tamamlanmış halka varsa görünür); görev kartlarında yuvarlatılmış kare ikon ve "Adorn'a sor" kapsülü. Kredi panelinde düğmeler daha ince, alınan ödülde soluk ✓.
- **Ölçü ve simetri geçişi (11. tur):** Metin renkleri tek sıcak tona çekildi (ana metin ve iki ikincil kademe); yazı boyutları 11/13/15/17/22 ölçeğine, satır aralıkları 16/18/20/22 değerlerine oturtuldu; profil, kredi, seri ve menü kartlarında başlık ve açıklama boyutları eşitlendi, ana sayfa dipnotu kart kenarıyla hizalandı. Saç renginde önce aile sekmesi (siyah, kahve, sarı, kızıl, gri) seçiliyor, ardından o ailenin koyudan açığa büyük kaydırıcısıyla ton ayarlanıyor; "Bilmiyorum" yalın yazı olarak duruyor.
- **Göz rengi ve testlerin yeri (12. tur):** Göz rengi de saç rengi gibi önce aile (kahve, ela, yeşil, gri, mavi), sonra koyudan açığa tonla seçiliyor. Her "Bilmiyorum" testi sorduğu sorunun hemen altında: saç yapısı, tel kalınlığı, saç derisi, işlemler ve makyaj bitişi ayrı ayrı. Makyaj kartında alt başlıklar var. Seri rozetindeki yıldız yumuşatıldı, ortalandı ve büyütüldü.
- **Ödüller gerçek koşula bağlı (13. tur):** Kredi yalnızca koşul sağlanınca verilir. Davet: tarayıcının paylaşım menüsü başarıyla dönmeli; iptal ederse ya da paylaşım menüsü yoksa (bağlantı kopyalanır) kredi yok. Günlük giriş: son alımdan itibaren tam 24 saat geçmeli, kalan süre görünür. Reklam: 15 saniye sayfa açıkken izlenmeli; uygulama arka plana alınınca sayaç durur, erken kapatılırsa kredi yok; reklam kutusunda ince bir ilerleme çubuğu var. Glow-up: dokunma anında bugünün tüm görevlerinin bitip bitmediği yeniden denetlenir.
- **Günlük ödülde "streak" (14. tur):** Kredi panelindeki günlük ödül satırı artık "Complete today’s streak" (Türkçe "Bugünkü serini tamamla"). Seri sayfası başlığı ve program adları "Glow-up" olarak kaldı.
- **Para ve rakamlar (15. tur):** Kredi parasının kalınlığı yalnızca alta düştüğü için para yumurta gibi ve yanındaki rakamdan aşağıda görünüyordu; kalınlık inceltildi, para ortalandı. Paradaki "a" artık her cihazda aynı yuvarlak harf. Kredi ve seri rakamları siyah ve kalın yerine sıcak kahve tonunda ve yarı kalın.
- **Referansların stili (16. tur):** Renk paleti aynı kaldı (kahve, bej, mürekkep, altın para). Referanslardan yalnızca stil alındı: kartlar buzlu cam (yarı saydam, bulanık arka plan, üstte ince ışık kenarı, yumuşak geniş gölge) ve daha yuvarlak; kredi düğmeleri kapsül (açıkta kahve, koyuda beyaz); Premium kartında beyaz yuvarlak ok; arkada uygulamanın kendi tonunda çok hafif bir ışık; "QUICK START" gibi büyük harfli küçük etiketler cümle düzeninde, daha büyük başlıklar; ana sayfa selamı büyüdü.
- **Üst çubuk ve ürün ekleme (17. tur):** Sağ üstteki ok tepsisi çekilince ya da dokununca kredi parası artık saydam düğmelerin altında kalmıyor, tamamen gizleniyor; tepsi kapanınca geri geliyor. Ürün ekleme alanındaki kamera düğmesi, mesaj çubuğundaki imza kamera simgesiyle aynı. Ürün adı alanı marka örneği vermiyor, yalnızca "Product name" / "Ürün adı" yazıyor (13 dil).
- **100 sanal kullanıcı testinin düzeltmeleri (18. tur):** Uygulama telefonun dilinde ve temasında açılır; onboarding'de dil seçici var. Seride son görev anında kaydedilir, hedef değiştirmek onay ister, yanlışlıkla tamamlanan görev geri alınabilir. Sohbet makyaj sorularını doğru rutine gönderir ve göz rengine göre far önerir. Profil kaydedilmeden kapatılırken sorar. Örnek cevaplar kredi harcamaz ve etiketlidir. Ayarlar'da yazı boyutu, gizlilik politikası, kullanım şartları ve destek sayfaları var. Küçük ekranda ve büyük yazıda düğmeler ekranda kalır; klavye ve ekran okuyucu desteği iyileşti. Ödeme, giriş ve reklam için arayüz dürüstçe "yakında" / "demo" der.
- **İkinci test turunun düzeltmeleri (19. tur):** Sohbet içerik sorularını, kırışıklık ve skin tint sorularını doğru yanıtlar; cevaplar soruya göre değişir, hassas göz ve kuru cilt profili öneriye yansır. Örnek modda fotoğraf gönderilebilir. Ülke adları uygulama dilinde, Rusça/Portekizce/Arapça/Almanca metinler düzeltildi. Yaş onayı her ekranda görünür, menü simgelerinin etiketi var, cevaplar ekran okuyucuya duyurulur. Gizlilik politikası ve kullanım şartları `privacy.html` / `terms.html` olarak herkese açık; içerik güvenliği politikası (CSP) eklendi; ana ekranda seri çipi ve olgun cilt programı var.
- **Üçüncü test turunun düzeltmeleri (20. tur):** Örnek cevaplar soruya ve profile göre değişir (etkinlik hedefi, alerji, hassas dudak, vitiligo, örgü); "sırada ne almalıyım" çantaya bakar. Gizlilik politikası ve kullanım şartları 14 dilde. Göz rengi, Portekizce ve Arapça çeviriler düzeltildi. Menüde krediler kısayolu ve etiketli tepsi düğmeleri var; tanıtım turu yazmayı engellemez; dar ekranda ve büyük yazıda düğmeler kırpılmaz.
- **Dördüncü test turunun düzeltmeleri (21. tur):** Tepsi ve menü kısayolları uzun dillerde ve dar ekranda çakışmaz; tanıtım turu kapanırken istemeden soru göndermez; örnek cevapların açılışı soruya uyar; ruj önerisi alt tona, sakal sorusu sakal bakımına göre cevaplanır.
- **Görünüm 17. turdaki haline döndü (22. tur):** 18–21. turların teknik düzeltmeleri (mantık, kayıt, çeviriler, erişilebilirlik) kaldı; görünümü değiştiren eklemeler geri alındı. Ana ekranda seri çipi ve "Explore beauty areas" kapsülü yok; tepsi tutamacı yine ok, tepsi ve menü simgelerinin altında yazı yok, menüde "Credits" kısayolu yok; onboarding'de dil seçici yok (dil telefondan algılanır, Ayarlar'dan değişir); Ayarlar'da yazı boyutu ve "Sistem" teması yok (Açık / Koyu); profil kaydet düğmeleri formun sonunda, "Clear" bağlantısı ve "Soon" rozetleri yok; Premium paneli ve sohbet çizelgesi ipucu satırı olmadan; "Örnek cevap" etiketi yalnızca ekran okuyucuya. Onay panelindeki yaş kutusu kalır.
- **Kredi taşı (23. tur):** Kredinin simgesi altın para yerine açık mavi, yontulmuş bir taş. Üst çubukta, kredi panelinde ve ödül satırlarında aynı taş görünür.
- **Katlanır kredi notu (24. tur):** Krediler panelindeki "kredi nasıl harcanır" açıklaması Premium kartının altına indi ve varsayılan olarak kapalı; aşağı oklu başlığa dokununca açılır.
- **Çantam listesi (25. tur):** "Çantam" sekmesinde özet grafiği kalktı; her ürün satırında solda ürünün resmi ambalaj fotoğrafı (Open Beauty Facts, CC BY-SA; yalnız marka ve ad eşleşirse ve zemin beyazsa, yoksa baş harf), üstte marka, ortada ad, altta tür ve puan; listenin sonunda "Add a product" satırı. Ürün eklerken yazı alanının içindeki kare odak çizgisi kaldırıldı.
- **Sohbet ürün çizelgesi (26. tur):** Profil yokken her satırda tekrar eden "Profil yok" yazısı kalktı; yerine o ürünün resmi ambalaj fotoğrafı geliyor (25. turdaki aynı kaynak ve beyaz zemin süzgeci, bulunamazsa baş harf). Hiçbir üründe puan yoksa "Sana uygunluk" başlığı gösterilmez.
- **Ürün adı ve fotoğrafı otomatik düzelir (26. tur):** Ürün eklerken arama kutusu gibi canlı öneriler çıkar: 278 popüler ürünlük yerel katalogda yazım hatası toleranslı arama ("mabeline newyork mascara" → Maybelline New York Lash Sensational Sky High Mascara). Seçilince resmi marka ve ürün adı, varsa gözle denetlenmiş resmi fotoğrafı eklenir. Katalogda olmayan üründe marka adı yine düzeltilir; kameradan okunan ürün de aynı katalogdan geçer. Kredi: hazır sorular 4, kısa mesaj 4, uzun mesaj 6 (kısa selam 1), günlük bakiye 12.
- **Sohbette tarama düğmesi (27. tur):** "Ask Adorn" çubuğunun üstünde, sağ üstünde siyah yuvarlak düğme; içinde imza kamera simgesi. Dokununca arka kamera açılır, ürün okunup çantaya eklenir. Yazma çubuğundaki kamera düğmesi ve açılıştaki "Share only what you’re comfortable with…" dipnotu kaldırıldı. Genel sohbet açılışında "Quick start" hazır soruları gösterilmez; yalnızca bir kategori (ör. Haircare) seçilince o kategorinin soruları çıkar; selamlama üst kısımda, sola yaslı üç ayrı satır olarak durur (tarih, tek satırlık büyük başlık, soru). Profilde ad varsa selamlamada alt satıra geçer ("Good morning," / "Aselya"); Apple/Google girişinde ad gelmezse e-posta adresinden bulunur (aselya.yildiz@… → Aselya), profilde her zaman değiştirilebilir. Kişiselleştirmede Adorn "Sana nasıl hitap edeyim?" diye sorar.
- **Sadeleştirme ve ışık (27b):** Tarama düğmesinin altında beyaz bir ampul varmış gibi soğuk beyaz bir ışık. "Your beauty bag" ve "Your beauty rituals" başlıkları "Your bag" ve "Your rituals" oldu; boş çantadaki kare simge, ritüeller açıklaması, ritüel satırlarındaki simgeler ve alan etiketleri, menüdeki kategori simgeleri ve profil düğmesindeki "Tell Adorn about you" satırı kaldırıldı. Boş çantadaki "A little space for your favorites." yazısı da kalktı; ritüel listesindeki dakikalar daha büyük ve belirgin.
- **Seri kartı (28):** Menüde "Start a glow-up" kartının yerinde bir seri kartı (koyu temada siyah, açık temada beyaz): mavi alev ve gün sayısı, "N / 365", parlayan çubuk ve haftanın günleri. Uygulamayı açtığın ilk gün serinin ilk günüdür.
- **Seri sayfası (29):** Seri kartına dokununca açılır: mavi sıvı alev ve gün sayısı, dokununca yukarı süzülüp kaybolan günlük adımlar ve her adımda sırayla büyük bir övgü (Güzel!, Kaptın!, Mükemmel!), aşağıda yılın gün ızgarası. Alev her ay yeni bir efekt kazanır. Bu sayfadaki yazılar yuvarlak hatlı (Nunito).
- **Sade sohbet kutusu (30):** Yazı kutusuna dokununca çıkan siyah/beyaz odak çerçeveleri kaldırıldı; hızlı başlangıç satırlarında halka ikonları yok; tarama düğmesi biraz yukarıda, koyu temada ışığı biraz kısık. Seri sayfasındaki yıl ızgarası GitHub gibi tonlu: girilen gün açık, adımların bir kısmı orta, hepsi koyu mavi.
- **Koyu tema sohbet rengi (31):** Koyu temada kullanıcı balonu, ürün harf rozetleri ve artı butonu bej yerine açık mavimsi gri; tarama ışığıyla uyumlu.
- **Sohbette sade tarama (32):** Sohbet açıkken büyük parlayan tarama düğmesi aynı yerde hafif gri bir dairede küçük, soluk bir kamera ikonuna döner; ana sayfada eski haline gelir.
- **Seri sayfası yenilemesi (33):** Adımlar çizgisiz, hafif gölgeli hap butonlar; gün sayısı DM Sans ile daha keskin; yıl kartının altından lamba gibi yayılan, yavaşça dönen mavi-beyaz ışık.
- **Tek seri mavisi (34):** Menüdeki seri kartı ve seri sayfası aynı orta mavi ailesini kullanır; yıl kartı ışığı iOS'ta köşeli kesilmez.
- **Parlak alev (35):** Seri sayfasındaki alev içinden ışık veren bir lamba gibi parlar; yıl çizelgesi ilk ekranda görünmez, aşağı kaydırınca çıkar.
- **Övgü sırası (36):** Seri sayfasında sondan bir önceki adımda "You got it!" yerine "Almost there!" (Az kaldı!) çıkar.
- **"Seni özledim" hatırlatıcısı (37):** App Store sürümünde, girmediğin gün akşam 19:00'da yerel bildirim gelir (ertesi gün ve üç gün sonra). Her açılış planı yeniler; web sürümünde bir şey yapmaz.
- **Net adımlar (38):** Seri sayfasında ritüeller ne yapılacağını söyler ("Temizle, nemlendir, SPF ile bitir"); günün dersinin yanında Adorn'a soran "i" düğmesi var. Gün sayısı kahve, "gün" kum rengi (koyu temada keten ve bej).
- **Tarama sohbete (39):** Ana ekrandaki kamera düğmesi artık ürün ekleme yerine kamerayı açar ve fotoğrafı "Bu ürün bana uygun mu?" notuyla sohbete gönderir.
- **Ürün uyum özeti (40):** Ürün kartı puan vermez; "Sana uygunluğu" etiketi ve kısa özeti, kişiye özel "Neden almalısın / Neden almamalısın", ardından diğer kullanıcıların görüşleri ve öne çıkan içerikler. Demoda örnek kart gösterilir.
- **Krediler, seri, onboarding (41):** Krediler demo modda da harcanır (mesaj 1-6, fotoğraf 5). Seride yapılan görevler listenin altında soluk durur; yıllık kartlara kısa bir kaydırmayla ulaşılır, sayfa yana kaymaz. Açılışta makyaj sorusuna evet de hayır da doğrudan uygulamayı açar. Bütçe seçenekleri aralıklı.
- **Alevin yıldızları (42):** Seri sayfasında alevin çevresinde yumuşak, yuvarlak köşeli yıldızlar yavaşça belirip yükselerek söner.
- **1000 sanal kullanıcı testi düzeltmeleri (43):** "Teşekkürler", "tamam hallettim" gibi kapanış mesajları ürün listesi yerine kısa ve sıcak bir cevap alır; ara sıra adıyla ya da profilde seçilen hitapla ("güzellik" / "yakışıklı") seslenir. "Sen kimsin" sorusu Adorn'u tanıtır. Profilde adın altında isteğe bağlı hitap seçimi; seçildiyse ana sayfa selamlaması gün aşırı onu kullanır. Çantaya eklenen ürünün türü ve alanı artık çevriliyor. Alt pencerelerin ekran okuyucu açıklaması pencerenin kendisi.
- **Krediler (44):** Günlük 12 kredi 4. mesajda biter: mesaj 3, uzun mesaj 5, ürün fotoğrafı 4, kısa selam/teşekkür 1. Krediler panelindeki "örnek cevaplar ücretsiz" yanlış notu yerine gerçek fiyatlar.
- **Hitabı Adorn belirler (45):** Profildeki "Güzellik / Yakışıklı" seçimi kalktı. Adorn ilk addan cinsiyeti tahmin eder; emin olmadığı adlarda (Deniz gibi) yalnızca adla seslenir. Hitap sürpriz anlarda gelir: ikinci girişte "Hoş geldin, güzellik", sonra girişlerin yaklaşık beşte birinde selamlamada ve kapanış cevaplarında.
- **Tanıtımda kamera, seride akıcı kaydırma (47):** Tanıtım turu kamera düğmesini de anlatır; turu önceden bitirenler yalnızca bu adımı bir kez görür. Seri sayfası ilk dokunuşta kayar, ışık ve gölgeler ekranın kenarında kesilmez.
- **30 günlük seriler ve kutlama (48):** Seri sayfasında görevlerin altında serinin hedefi, ilerleme çubuğu ve kalan gün yazar. 30. günün son görevi bitince mavi alev büyüyüp ekranı doldurur, telefon titrer, Adorn tebrik eder ve işe yarayıp yaramadığını sorar; verilen cevaba göre neyi öğrendiğimizi dürüstçe söyler. Sonra alev uçarak sayfanın altındaki "Serilerin" koleksiyonuna yerleşir. Soru sonraya bırakılabilir.
- **Menüde Kurslar (49):** Makyaj kurslarının menüde, serinin hemen altında kepli kendi kartı var. Profil düğmesinde yalnızca "Profil" yazar; yazma çubuğundaki mikrofon ortalandı.
- **Uyumlu renkler (50):** Kahve ve bej çıktı. Ana sayfa kar beyazı; menü, kurslar ve seri serin granit; Premium buz mavisi; mesaj balonu açık granit ve gece tonu. Seri kartına sol üstten sağ alta hafif bir renk püskürtüldü (açık temada buz mavisi, koyuda kuzey ışığı); dolu gökyüzü Kurslar'da.
- **Merkezi yapılandırma:** `config.js` tüm herkese açık ayarları (sunucu adresi, giriş kimlikleri, ödeme kimlikleri, gizlilik politikası adresi) tek yerde tutar. Gizli anahtarlar sunucudaki `.env` dosyasına yazılır (şablon: `.env.example`). Adımlar: `docs/CANLIYA-GECIS.md`.
- **Derin profil (9. tur):** Profil'e cilt endişeleri (akne, leke, gözenek, kuruluk, kızarıklık, ince çizgiler), saç teli kalınlığı, saç derisi (çabuk yağlanan / normal / kuru-kepekli), saç işlemleri (boyalı, açıcı/röfle, ısı yıpranması, doğal) ve göz-dudak hassasiyeti eklendi. Türkçede saç yapısı Düz / Dalgalı / Kıvırcık / Afro. Seçilen her şey asistanın profil bağlamına girer.
- **"Bilmiyorum":** Cilt tonu, cilt tipi, cilt endişeleri, saç, saç derisi, makyaj ve göz-dudak kartlarının altında. Dokununca "Hiç sorun değil, haydi teste başlayalım!" yumuşakça açılır; kartın içinde 2–6 soruluk mini test çözülür ve sonuç profile yazılır (kaydetmek için "Profili kaydet").
- **Cilt taraması ışık bandı:** Kamera açıkken altta yarı saydam bir bant: "Asistanının seni daha iyi analiz edebilmesi için yüzünü gün ışığında veya beyaz ışıkta paylaş."
- **Ürün ekle ve klavye:** Telefonda klavye açılınca ekleme çubuğu klavyenin hemen üstüne oturur, son eklenenler çubuğun üstünde görünür. Çekmece yalnızca GPU ile kayar; eski yeniden boyutlandırma (ekranın tepesine kaçma ve takılma) kaldırıldı.

## Dosyalar

```
index.html             Uygulama (prototip + değişiklikler, tek dosya)
config.js              Merkezi yapılandırma: yalnızca herkese açık değerler
.env.example           Sunucu sırları için şablon (gerçek .env repoya girmez)
docs/                  Canlıya geçiş rehberi
l10n/                  13 dilin hazır çevirileri
manifest.webmanifest   Uygulama adı, ikonlar, görünüm
sw.js                  Servis çalışanı: önbellek, internetsiz açılış
icons/                 Ana ekran ikonları (prototipteki "adorn" yazısı)
dev/                   Prototip, yamalar ve yeniden üretme araçları (bkz. dev/README.md)
.claude/skills/        Claude Code yetenekleri (lisanslar klasörlerinde): Nutlope/hallmark,
                       alirezarezvani/claude-skills (10), multica-ai/andrej-karpathy-skills,
                       davila7/claude-code-templates (4), Jeffallan/claude-skills (3)
```

## Yayınlama

`main` dalına yapılan her gönderimde `.github/workflows/pages.yml` siteyi `gh-pages` dalına yayınlar. Pages ayarı: **Settings → Pages → Deploy from a branch → `gh-pages` / `(root)`**.

## Telefona kurulum

- **iPhone (Safari):** Paylaş → **Ana Ekrana Ekle**
- **Android (Chrome):** Menü → **Uygulamayı yükle**
