# Geliştirme notları

Yayındaki `index.html`, yüklenen prototipten (`prototip.html`) üretilir. Prototipin tasarımı, renkleri, fontları, ikonları ve logosu olduğu gibi kalır. Üzerine yalnızca `patches.py` içindeki değişiklikler uygulanır. Her yama tam olarak bir kez eşleşmek zorundadır; eşleşmezse derleme durur.

## Yeniden üretmek

```bash
cd dev
npm i --prefix tools prettier@3.3.3 esbuild@0.23.1
python3 - <<'PY'
s = open("prototip.html", encoding="utf-8").read()
b = s.index("<body>"); a = s.index("<script>", b) + 8; e = s.rindex("</script>")
open("app.js", "w", encoding="utf-8").write(s[a:e])
PY
tools/node_modules/.bin/prettier --parser babel app.js > app.pretty.js
python3 patches.py app.pretty.js app.patched.js
python3 build.py prototip.html app.patched.js additions.css,face.css,round4.css,round5.css,round6.css,round7.css,round8.css,round9.css,round10.css,round11.css,round12.css,round13.css,round15.css,round16.css,round17.css pwa-head.html ../index.html
```

Bu işlem `index.html` dosyasını yeniden yazar. Ardından `sw.js` içindeki `CACHE` sürümünü bir artırın.

## Dosyalar

- `patches.py`: Prototipe uygulanan değişiklikler; her birinin başında Türkçe açıklaması var.
- `patches2.py`: İkinci tur: seri programları, alev halkası, şarj olan görevler, Claude bağlantısı ayarı, titreşimler (`patches.py` tarafından çalıştırılır).
- `patches3.py`: Üçüncü tur: varsayılan İngilizce, profilde yüz taraması (`patches.py` tarafından çalıştırılır).
- `patches4.py`: Dördüncü tur: logo ile yeni sohbet, menüde seri, çoklu bütçe, tanıtım turu, kullanım politikaları, medikal uyarı, alev parıltıları (`patches.py` tarafından çalıştırılır).
- `round4.css`: Dördüncü turun stilleri.
- `patches5.py`: Beşinci tur: Enter ile gönderme, mesaj kredileri (altın para), kredi kazanma görevleri, Premium (aylık 6 €), seri paylaşım kartı (`patches.py` tarafından çalıştırılır).
- `round5.css`: Beşinci turun stilleri.
- `patches6.py`: Altıncı tur: baş harfli profil resmi, profil fotoğrafı, Apple / Google ile giriş (`patches.py` tarafından çalıştırılır).
- `round6.css`: Altıncı turun stilleri.
- `patches7.py`: Yedinci tur: sohbet cevapları kısa bir girişle, rakamlarla ve ürün uygunluk çizelgesiyle başlar; uzun açıklama "+" düğmesiyle açılır (`patches.py` tarafından çalıştırılır).
- `round7.css`: Yedinci turun stilleri.
- `patches8.py`: Sekizinci tur: onboarding ilk karede açılır, WebGL arka planı onboarding sırasında başlamaz, yönlü yaylı geçişler, sıvı ışık zemin ve köşe logosu, yapay zeka onay paneli, Ayarlar → Veri ve gizlilik, hesap silme, geliştirici seçeneklerinin kaldırılması (`patches.py` tarafından çalıştırılır).
- `round8.css`: Sekizinci turun stilleri: HIG tipografi ritmi, yaylı basma tepkileri, cam kenar ışığı, sıvı ışık, alt paneller.
- `l10n_round8.py`: Sekizinci turun yeni metinlerini 13 dile ekler.
- `patches9.py`: Dokuzuncu tur: derin profil alanları (cilt endişeleri, saç teli, saç derisi, işlemler, göz-dudak hassasiyeti), her analiz kartında "Bilmiyorum" ve kart içi mini testler, cilt taramasında ışık rehberi bandı, yeni kredi dengesi (reklam 4, glow-up 2, günlük giriş 2, seri paylaşımı ödülsüz), "Ürün ekle" klavye düzeltmesi (`patches.py` tarafından çalıştırılır).
- `round9.css`: Dokuzuncu turun stilleri: "Bilmiyorum" paneli ve test adımları, tarama ışık bandı, klavyeye oturan çekmece.
- `l10n_round9.py`: Dokuzuncu turun yeni metinlerini 13 dile ekler (Türkçede Curly/Coily → Kıvırcık/Afro).
- `patches10.py` + `round10.css` + `l10n_round10.py`: Onuncu tur: seri ekranı (kalın kahve-altın halka, ışıldayan alev, rozet hapı, 30 günlük kapsül takvim, görev kartlarında kare ikon ve "Sor" kapsülü) ve kredi panelinde ince kapsül düğmeler. Geri almak için `patches.py` içindeki patches10 satırı ve `build.sh` içindeki round10.css çıkarılıp yeniden derlenir.
- `patches11.py` + `round11.css` + `l10n_round11.py`: On birinci tur: saç renginde önce aile sekmesi (siyah, kahve, sarı, kızıl, gri), sonra o ailenin koyudan açığa üç tonluk büyük kaydırıcısı; "Bilmiyorum" önündeki soru işareti kaldırıldı; ölçü ve simetri geçişi. Metin renkleri tek sıcak tona (ana metin, %74 ve %60 ikincil) çekildi; yazı boyutları 11/13/15/17/22 ölçeğine, satır aralıkları 16/18/20/22 değerlerine oturtuldu; ana sayfa dipnotu kart kenarıyla hizalandı. Geri almak için `patches.py` içindeki patches11 satırı ve `build.sh` içindeki round11.css çıkarılıp yeniden derlenir.
- `patches12.py` + `round12.css` + `l10n_round12.py`: On ikinci tur: göz rengine de aile + ton seçicisi (kahve, ela, yeşil, gri, mavi); "Bilmiyorum" testleri ait oldukları sorunun hemen altına taşındı (saç ve saç derisi testleri ikiye bölündü, makyaj kartına alt başlıklar eklendi); seri rozetindeki yıldız yumuşak, ortalı bir SVG oldu. Geri almak için `patches.py` içindeki patches12 satırı ve `build.sh` içindeki round12.css çıkarılıp yeniden derlenir.
- `patches13.py` + `round13.css` + `l10n_round13.py`: On üçüncü tur: kredi ödülleri gerçek koşula bağlandı. Davet yalnızca Web Share başarılı dönerse, günlük giriş son alımdan tam 24 saat sonra (`adorn:checkin-at`), reklam 15 sn sayfa görünürken izlenirse, glow-up tıklama anında yeniden denetlenince kredi verir. Reklam kutusuna ilerleme çubuğu eklendi. Geri almak için `patches.py` içindeki patches13 satırı ve `build.sh` içindeki round13.css çıkarılıp yeniden derlenir.
- `patches14.py` + `l10n_round14.py`: On dördüncü tur: kredi panelindeki günlük ödül satırı "Finish today’s glow-up" yerine "Complete today’s streak". Geri almak için `patches.py` içindeki patches14 satırı çıkarılıp yeniden derlenir.
- `round15.css`: On beşinci tur (yalnızca CSS): kredi parası ortalandı ve kalınlığı inceltildi, "a" harfi gömülü sabit yazı tipiyle ("Adorn Num", Nunito ExtraBold, SIL OFL, birkaç karaktere indirilmiş); kredi ve seri rakamları kahve tonunda, yarı kalın. Geri almak için `build.sh` içindeki round15.css çıkarılıp yeniden derlenir.
- `round16.css`: On altıncı tur (yalnızca CSS): "Referans" görsellerinin stili, uygulamanın kendi renkleriyle. Palet değişmez; buzlu cam kartlar, 22 px köşeler, kapsül kredi düğmeleri (koyu temada beyaz), Premium kartında yuvarlak ok, hafif arka plan ışığı, cümle düzeninde bölüm başlıkları. Geri almak için `build.sh` içindeki round16.css çıkarılıp yeniden derlenir.
- `patches15.py` + `round17.css` + `l10n_round17.py`: On yedinci tur: üst çubuktaki ok tepsisi sürüklenirken veya açıkken kredi parası (`.coin-chip`) tamamen gizlenir, üst üste binme olmaz; ürün ekleme alanındaki kamera düğmesi imza kamera simgesini (`yc`, `camera`) kullanır; ürün adı yer tutucusu marka örneği yerine yalnızca "Product name". Geri almak için `patches.py` içindeki patches15 satırı ve `build.sh` içindeki round17.css çıkarılıp yeniden derlenir.
- `patches18a.py`…`patches18e.py` + `round18a.css`…`round18e.css` + `l10n_round18a.py`…`l10n_round18e.py`: On sekizinci tur, 100 sanal kullanıcı testinin düzeltmeleri, beş alanda. (a) Cihaz dili algılama, onboarding'de dil seçici, bağlamlı ten tonu çevirileri, sen hitabı, `Intl.ListFormat` ile liste bağlacı, Arapça RTL düzeltmeleri, çevirilerin çevrimdışı önbelleği. (b) Seri: görev anında kayıt, "Hedefi değiştir" onayı, takvim ile gün sayacının birliği, kaydırırken yanlış tamamlama yok + "Geri al", makyaj kapatılınca program geçişi, glow ödülünün gün kaydı. (c) Sohbet konu eşlemesi (makyaj kelimeleri 13 dilde), profil kapatılırken "Kaydet / Vazgeç", alt ton testi ve koyu ten, kıvırcık/afro saç seçenekleri, göz rengine göre far önerisi, çanta ve bütçe mantığı, seçici kırpılmaları. (d) Örnek cevaplar ücretsiz ve etiketli, başarısız istekte iade, kredi metinleri ve uyarıları, kredi deposu doğrulaması (sekmeler arası, saat geri alma), "Her şeyi temizle" onayı ve tam silme, sağlık verisi ve 16+ onayı, uygulama içi gizlilik politikası / kullanım şartları / destek, ödeme-giriş-reklam için dürüst "yakında"/"demo" ibareleri. (e) Küçük/yatay ekran ve büyük yazı yerleşimi, yazıların rem'e çevrilmesi ve Ayarlar'da yazı boyutu, "Sistem" teması, 44 pt dokunma alanları ve kontrast, Escape/odak tuzağı/odak dönüşü, sohbetin yeni cevaba kayması. Geri almak için `patches.py` içindeki ilgili patches18 satırı ve `build.sh` içindeki round18 CSS'i çıkarılıp yeniden derlenir.
- `patches19f.py`…`patches19i.py` + `round19f.css`…`round19i.css` + `l10n_round19f.py`…`l10n_round19i.py`: On dokuzuncu tur, ikinci test turunda memnun kalmayanların takıldığı yerler, dört alanda. (f) Sohbet: göz kırışıklığı ve skin tint doğru konuya gider, içerik sorularına kısa içerik cevabı, soruya göre değişen cevap gövdesi, aydınlatıcı ve pudra ürünleri, hassas göz/lens, kuru cilde ışıltılı fondöten, koyu-soğuk ten, bütçe kademesi metni, profilsiz sivilce sorusu, Türkçe cümle düzeni, İngilizce a/an, örnek modda fotoğraf gönderme. (g) Profil ve çeviri: virgüllü seçenekler (`__msplit`), saç rengi sekmeleri, "Değişiklikleri sil", `Intl.DisplayNames` ile ülke adları, Rusça sen hitabı, Brezilya Portekizcesi, Arapça çoğul, selamlama şablonu, Almanca noktalama, Ayarlar düğmelerinin kırpılmaması, RTL glow başlığı. (h) Erişilebilirlik: yaş onay kutusu alt çubukta ve uyarılı, menü simge etiketleri, cevap duyurusu (aria-live), kaydet sorusunda odak tuzağı, 44 pt profil hapları, %200 yazıda yazma çubuğu, tek el kapsülü, bildirim çakışmaları. (i) Kökte `privacy.html` / `terms.html` ve `config.js` `legal` alanları, CSP meta etiketi (`pwa-head.html`), canlı cevap durumunun dürüst gösterimi, hesap silme metni, kredi kaydının imzası, ana ekranda seri çipi, "Sıkı ve canlı cilt" programı. Geri almak için `patches.py` içindeki ilgili patches19 satırı ve `build.sh` içindeki round19 CSS'i çıkarılıp yeniden derlenir.
- Giriş kimlikleri, sunucu adresi ve ödeme kimlikleri kökteki `config.js` dosyasında. Gizli anahtarlar oraya yazılmaz; bkz. `../docs/CANLIYA-GECIS.md`.
- `face.css`: Yüz tarama ekranı, premium altın hüzme ve dokunuşlardaki yumuşak geçişler. Prototipin görünümünü değiştirmez.
- `additions.css`: Yeni parçaların stilleri. Prototipin kendi renk değişkenlerini (`--tint`, `--paper`, `--ink-2` vb.) kullanır.
- `pwa-head.html`: `<head>` içine eklenen manifest, ikon ve servis çalışanı satırları. Ayrıca GitHub Pages'te `/api` sunucusu olmadığı için bu istekleri ağa göndermeden "kullanılamıyor" olarak yanıtlayan küçük kod.
- `../l10n/*.json`: 13 dilin hazır çevirileri (İngilizce metin → çeviri).
