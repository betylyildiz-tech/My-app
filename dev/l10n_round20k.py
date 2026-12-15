# 20. tur (k): çeviri düzeltmeleri ve 13 dilli yasal sayfalar.
# - Yeni metinler (hesap silme satırı, politika "seçeneklerin" cümlesi, yasal sayfa başlıkları) 13 dile eklenir.
# - Bağlamlı anahtarlar: eyefam:<aile> (göz sekmeleri), eye:<ton> (göz tonu), thick:<kalınlık> (saç teli).
#   Aynı İngilizce sözcük saçta ve gözde farklı çevrilir (ru Седой/Серые, pt Grisalho/Cinza).
# - pt: kalan Avrupa Portekizcesi dizeleri Brezilya Portekizcesine (você) çevrilir.
# - ar: hitap tek biçime (genel/eril emir kipi, uygulamanın geri kalanı gibi) getirilir; dişil emirler düzeltilir.
# - Son olarak privacy.html ve terms.html l10n/*.json'daki uygulama içi metinlerden 14 dilde yeniden üretilir.
# Kullanım: python3 dev/l10n_round20k.py   (tekrar çalıştırmak güvenlidir)
import html, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
L10N = os.path.join(HERE, "..", "l10n")
LANGS = ["tr", "de", "es", "fr", "it", "pt", "ru", "ar", "zh", "ja", "ko", "fi", "sv"]

# ---------------------------------------------------------------- yeni metinler
K_DEL = "Permanently deletes your account and personal data. A small credit counter stays on this device."
K_CHO = "You can withdraw your consent here, clear your data with “Clear everything”, or delete your account and personal data with “Delete account”."
K_CHO_WEB = "You can withdraw your consent in Settings → Data & privacy, clear your data with “Clear everything”, or delete your account and personal data with “Delete account”."
K_UPD = "Last updated: {date}"
K_WHAT = "What Adorn is"
K_DEV = "On your device"
K_SENT = "What is sent, and to whom"
K_CHOICES = "Your choices"
K_CTL = "Data controller and contact"
K_MAIL = "Contact: {email}"
K_INAPP = "For questions, privacy requests (GDPR Art. 15–22, KVKK Art. 11) and problems, use Settings → Data & privacy → Support in the app."
K_OPEN = "Open Adorn"
K_USING = "Using Adorn"
K_CREDITS = "Credits and payments"
K_FAIR = "Fair use"
K_CHANGES = "Changes"
K_RASH = "For a rash, a reaction, persistent acne or anything that worries you, see a dermatologist or another qualified professional."
K_PDESC = "What Adorn keeps on your device and what it shares."
K_TDESC = "The terms for using Adorn."
K_EYE_TIP = "For {eye} eyes, eyeshadow in {shadow} makes them stand out, and a {liner} liner looks softer than black."

NEW = {
    "tr": {
        K_DEL: "Hesabını ve kişisel verilerini kalıcı olarak siler. Küçük bir kredi sayacı bu cihazda kalır.",
        K_CHO: "Onayını buradan geri alabilir, verilerini “Her şeyi temizle” ile temizleyebilir ya da hesabını ve kişisel verilerini “Hesabı sil” ile silebilirsin.",
        K_CHO_WEB: "Onayını Ayarlar → Veri ve gizlilik bölümünden geri alabilir, verilerini “Her şeyi temizle” ile temizleyebilir ya da hesabını ve kişisel verilerini “Hesabı sil” ile silebilirsin.",
        K_UPD: "Son güncelleme: {date}",
        K_WHAT: "Adorn nedir",
        K_DEV: "Cihazında",
        K_SENT: "Ne gönderilir, kime",
        K_CHOICES: "Seçeneklerin",
        K_CTL: "Veri sorumlusu ve iletişim",
        K_MAIL: "İletişim: {email}",
        K_INAPP: "Sorular, gizlilik başvuruları (KVKK md. 11, GDPR md. 15–22) ve sorunlar için uygulamada Ayarlar → Veri ve gizlilik → Destek bölümünü kullan.",
        K_OPEN: "Adorn'u aç",
        K_USING: "Adorn'u kullanmak",
        K_CREDITS: "Krediler ve ödemeler",
        K_FAIR: "Adil kullanım",
        K_CHANGES: "Değişiklikler",
        K_RASH: "Kızarıklık, reaksiyon, geçmeyen sivilce ya da seni endişelendiren herhangi bir durumda bir dermatoloğa veya başka bir uzmana başvur.",
        K_PDESC: "Adorn'un cihazında neyi sakladığı ve neyi paylaştığı.",
        K_TDESC: "Adorn'u kullanma şartları.",
    },
    "de": {
        K_DEL: "Löscht dein Konto und deine persönlichen Daten dauerhaft. Ein kleiner Credit-Zähler bleibt auf diesem Gerät.",
        K_CHO: "Du kannst deine Einwilligung hier widerrufen, deine Daten mit „Alles löschen“ entfernen oder dein Konto und deine persönlichen Daten mit „Konto löschen“ löschen.",
        K_CHO_WEB: "Du kannst deine Einwilligung unter Einstellungen → Daten & Datenschutz widerrufen, deine Daten mit „Alles löschen“ entfernen oder dein Konto und deine persönlichen Daten mit „Konto löschen“ löschen.",
        K_UPD: "Zuletzt aktualisiert: {date}",
        K_WHAT: "Was Adorn ist",
        K_DEV: "Auf deinem Gerät",
        K_SENT: "Was gesendet wird und an wen",
        K_CHOICES: "Deine Wahlmöglichkeiten",
        K_CTL: "Verantwortlicher und Kontakt",
        K_MAIL: "Kontakt: {email}",
        K_INAPP: "Für Fragen, Datenschutzanfragen (DSGVO Art. 15–22, KVKK Art. 11) und Probleme nutze in der App Einstellungen → Daten & Datenschutz → Hilfe.",
        K_OPEN: "Adorn öffnen",
        K_USING: "Adorn nutzen",
        K_CREDITS: "Credits und Zahlungen",
        K_FAIR: "Faire Nutzung",
        K_CHANGES: "Änderungen",
        K_RASH: "Bei Ausschlag, einer Reaktion, hartnäckiger Akne oder allem, was dich beunruhigt, wende dich an eine Dermatologin, einen Dermatologen oder eine andere Fachperson.",
        K_PDESC: "Was Adorn auf deinem Gerät speichert und was es teilt.",
        K_TDESC: "Die Bedingungen für die Nutzung von Adorn.",
    },
    "es": {
        K_DEL: "Elimina de forma permanente tu cuenta y tus datos personales. Un pequeño contador de créditos se queda en este dispositivo.",
        K_CHO: "Puedes retirar tu consentimiento aquí, borrar tus datos con «Borrar todo» o eliminar tu cuenta y tus datos personales con «Eliminar cuenta».",
        K_CHO_WEB: "Puedes retirar tu consentimiento en Ajustes → Datos y privacidad, borrar tus datos con «Borrar todo» o eliminar tu cuenta y tus datos personales con «Eliminar cuenta».",
        K_UPD: "Última actualización: {date}",
        K_WHAT: "Qué es Adorn",
        K_DEV: "En tu dispositivo",
        K_SENT: "Qué se envía y a quién",
        K_CHOICES: "Tus opciones",
        K_CTL: "Responsable del tratamiento y contacto",
        K_MAIL: "Contacto: {email}",
        K_INAPP: "Para dudas, solicitudes de privacidad (RGPD art. 15–22, KVKK art. 11) y problemas, usa Ajustes → Datos y privacidad → Ayuda en la app.",
        K_OPEN: "Abrir Adorn",
        K_USING: "Uso de Adorn",
        K_CREDITS: "Créditos y pagos",
        K_FAIR: "Uso justo",
        K_CHANGES: "Cambios",
        K_RASH: "Ante un sarpullido, una reacción, un acné persistente o cualquier cosa que te preocupe, consulta a un dermatólogo u otro profesional cualificado.",
        K_PDESC: "Qué guarda Adorn en tu dispositivo y qué comparte.",
        K_TDESC: "Las condiciones para usar Adorn.",
    },
    "fr": {
        K_DEL: "Supprime définitivement ton compte et tes données personnelles. Un petit compteur de crédits reste sur cet appareil.",
        K_CHO: "Tu peux retirer ton consentement ici, effacer tes données avec « Tout effacer » ou supprimer ton compte et tes données personnelles avec « Supprimer le compte ».",
        K_CHO_WEB: "Tu peux retirer ton consentement dans Réglages → Données et confidentialité, effacer tes données avec « Tout effacer » ou supprimer ton compte et tes données personnelles avec « Supprimer le compte ».",
        K_UPD: "Dernière mise à jour : {date}",
        K_WHAT: "Ce qu’est Adorn",
        K_DEV: "Sur ton appareil",
        K_SENT: "Ce qui est envoyé, et à qui",
        K_CHOICES: "Tes choix",
        K_CTL: "Responsable du traitement et contact",
        K_MAIL: "Contact : {email}",
        K_INAPP: "Pour les questions, les demandes liées à la vie privée (RGPD art. 15 à 22, KVKK art. 11) et les problèmes, utilise Réglages → Données et confidentialité → Aide dans l’app.",
        K_OPEN: "Ouvrir Adorn",
        K_USING: "Utiliser Adorn",
        K_CREDITS: "Crédits et paiements",
        K_FAIR: "Usage loyal",
        K_CHANGES: "Modifications",
        K_RASH: "En cas d’éruption, de réaction, d’acné persistante ou de tout ce qui t’inquiète, consulte un dermatologue ou un autre professionnel qualifié.",
        K_PDESC: "Ce qu’Adorn garde sur ton appareil et ce qu’il partage.",
        K_TDESC: "Les conditions d’utilisation d’Adorn.",
    },
    "it": {
        K_DEL: "Elimina definitivamente il tuo account e i tuoi dati personali. Un piccolo contatore dei crediti resta su questo dispositivo.",
        K_CHO: "Puoi ritirare il consenso qui, cancellare i tuoi dati con “Cancella tutto” o eliminare il tuo account e i tuoi dati personali con “Elimina account”.",
        K_CHO_WEB: "Puoi ritirare il consenso in Impostazioni → Dati e privacy, cancellare i tuoi dati con “Cancella tutto” o eliminare il tuo account e i tuoi dati personali con “Elimina account”.",
        K_UPD: "Ultimo aggiornamento: {date}",
        K_WHAT: "Che cos’è Adorn",
        K_DEV: "Sul tuo dispositivo",
        K_SENT: "Cosa viene inviato e a chi",
        K_CHOICES: "Le tue scelte",
        K_CTL: "Titolare del trattamento e contatti",
        K_MAIL: "Contatto: {email}",
        K_INAPP: "Per domande, richieste sulla privacy (GDPR artt. 15–22, KVKK art. 11) e problemi, usa Impostazioni → Dati e privacy → Assistenza nell’app.",
        K_OPEN: "Apri Adorn",
        K_USING: "Usare Adorn",
        K_CREDITS: "Crediti e pagamenti",
        K_FAIR: "Uso corretto",
        K_CHANGES: "Modifiche",
        K_RASH: "In caso di eruzioni, reazioni, acne persistente o qualsiasi cosa ti preoccupi, rivolgiti a un dermatologo o a un altro professionista qualificato.",
        K_PDESC: "Cosa conserva Adorn sul tuo dispositivo e cosa condivide.",
        K_TDESC: "Le condizioni per usare Adorn.",
    },
    "pt": {
        K_DEL: "Exclui permanentemente sua conta e seus dados pessoais. Um pequeno contador de créditos fica neste dispositivo.",
        K_CHO: "Você pode retirar seu consentimento aqui, limpar seus dados com “Limpar tudo” ou excluir sua conta e seus dados pessoais com “Excluir conta”.",
        K_CHO_WEB: "Você pode retirar seu consentimento em Configurações → Dados e privacidade, limpar seus dados com “Limpar tudo” ou excluir sua conta e seus dados pessoais com “Excluir conta”.",
        K_UPD: "Última atualização: {date}",
        K_WHAT: "O que é a Adorn",
        K_DEV: "No seu dispositivo",
        K_SENT: "O que é enviado, e para quem",
        K_CHOICES: "Suas escolhas",
        K_CTL: "Controlador dos dados e contato",
        K_MAIL: "Contato: {email}",
        K_INAPP: "Para dúvidas, solicitações de privacidade (LGPD/GDPR arts. 15–22, KVKK art. 11) e problemas, use Configurações → Dados e privacidade → Suporte no app.",
        K_OPEN: "Abrir a Adorn",
        K_USING: "Como usar a Adorn",
        K_CREDITS: "Créditos e pagamentos",
        K_FAIR: "Uso justo",
        K_CHANGES: "Alterações",
        K_RASH: "Em caso de irritação na pele, reação, acne persistente ou qualquer coisa que preocupe você, procure um dermatologista ou outro profissional qualificado.",
        K_PDESC: "O que a Adorn guarda no seu dispositivo e o que compartilha.",
        K_TDESC: "Os termos para usar a Adorn.",
    },
    "ru": {
        K_DEL: "Навсегда удаляет твой аккаунт и личные данные. Небольшой счётчик кредитов остаётся на этом устройстве.",
        K_CHO: "Здесь можно отозвать согласие, очистить данные кнопкой «Очистить всё» или удалить аккаунт и личные данные через «Удалить аккаунт».",
        K_CHO_WEB: "Отозвать согласие можно в разделе Настройки → Данные и конфиденциальность, очистить данные — кнопкой «Очистить всё», а удалить аккаунт и личные данные — через «Удалить аккаунт».",
        K_UPD: "Последнее обновление: {date}",
        K_WHAT: "Что такое Adorn",
        K_DEV: "На твоём устройстве",
        K_SENT: "Что отправляется и кому",
        K_CHOICES: "Твой выбор",
        K_CTL: "Оператор данных и контакты",
        K_MAIL: "Контакт: {email}",
        K_INAPP: "С вопросами, запросами о данных (GDPR ст. 15–22, KVKK ст. 11) и проблемами обращайся в приложении: Настройки → Данные и конфиденциальность → Поддержка.",
        K_OPEN: "Открыть Adorn",
        K_USING: "Использование Adorn",
        K_CREDITS: "Кредиты и платежи",
        K_FAIR: "Добросовестное использование",
        K_CHANGES: "Изменения",
        K_RASH: "При сыпи, реакции, стойких высыпаниях или чём-то, что тебя беспокоит, обратись к дерматологу или другому специалисту.",
        K_PDESC: "Что Adorn хранит на твоём устройстве и чем делится.",
        K_TDESC: "Условия использования Adorn.",
    },
    "ar": {
        K_DEL: "يحذف حسابك وبياناتك الشخصية نهائيًا. يبقى عدّاد أرصدة صغير على هذا الجهاز.",
        K_CHO: "يمكنك سحب موافقتك من هنا، أو مسح بياناتك عبر «مسح كل شيء»، أو حذف حسابك وبياناتك الشخصية عبر «حذف الحساب».",
        K_CHO_WEB: "يمكنك سحب موافقتك من الإعدادات ← البيانات والخصوصية، أو مسح بياناتك عبر «مسح كل شيء»، أو حذف حسابك وبياناتك الشخصية عبر «حذف الحساب».",
        K_UPD: "آخر تحديث: {date}",
        K_WHAT: "ما هو Adorn",
        K_DEV: "على جهازك",
        K_SENT: "ما الذي يُرسل، وإلى من",
        K_CHOICES: "خياراتك",
        K_CTL: "المسؤول عن البيانات والتواصل",
        K_MAIL: "التواصل: {email}",
        K_INAPP: "للأسئلة وطلبات الخصوصية (اللائحة العامة لحماية البيانات المواد 15–22، وKVKK المادة 11) والمشكلات، استخدم في التطبيق: الإعدادات ← البيانات والخصوصية ← الدعم.",
        K_OPEN: "افتح Adorn",
        K_USING: "استخدام Adorn",
        K_CREDITS: "الأرصدة والمدفوعات",
        K_FAIR: "الاستخدام العادل",
        K_CHANGES: "التغييرات",
        K_RASH: "عند ظهور طفح أو تفاعل أو حب شباب مستمر أو أي شيء يقلقك، راجع طبيب جلدية أو مختصًا مؤهلًا آخر.",
        K_PDESC: "ما يحفظه Adorn على جهازك وما يشاركه.",
        K_TDESC: "شروط استخدام Adorn.",
    },
    "zh": {
        K_DEL: "永久删除你的账户和个人数据。一个小的积分计数器会保留在此设备上。",
        K_CHO: "你可以在这里撤回同意，用“清除全部”清除数据，或用“删除账户”删除你的账户和个人数据。",
        K_CHO_WEB: "你可以在 设置 → 数据与隐私 中撤回同意，用“清除全部”清除数据，或用“删除账户”删除你的账户和个人数据。",
        K_UPD: "最后更新：{date}",
        K_WHAT: "Adorn 是什么",
        K_DEV: "在你的设备上",
        K_SENT: "发送什么，发给谁",
        K_CHOICES: "你的选择",
        K_CTL: "数据控制者与联系方式",
        K_MAIL: "联系方式：{email}",
        K_INAPP: "如有疑问、隐私请求（GDPR 第 15–22 条，KVKK 第 11 条）或问题，请在应用中前往 设置 → 数据与隐私 → 支持。",
        K_OPEN: "打开 Adorn",
        K_USING: "使用 Adorn",
        K_CREDITS: "积分与付款",
        K_FAIR: "合理使用",
        K_CHANGES: "变更",
        K_RASH: "如出现皮疹、过敏反应、持续性痘痘或任何让你担心的情况，请咨询皮肤科医生或其他合格的专业人士。",
        K_PDESC: "Adorn 在你的设备上保存什么，以及分享什么。",
        K_TDESC: "使用 Adorn 的条款。",
    },
    "ja": {
        K_DEL: "アカウントと個人データを完全に削除します。小さなクレジットカウンターはこの端末に残ります。",
        K_CHO: "ここで同意を取り消したり、「すべて消去」でデータを消したり、「アカウントを削除」でアカウントと個人データを削除したりできます。",
        K_CHO_WEB: "設定 → データとプライバシーで同意を取り消したり、「すべて消去」でデータを消したり、「アカウントを削除」でアカウントと個人データを削除したりできます。",
        K_UPD: "最終更新日：{date}",
        K_WHAT: "Adornについて",
        K_DEV: "あなたの端末に保存されるもの",
        K_SENT: "送信される内容と送信先",
        K_CHOICES: "あなたが選べること",
        K_CTL: "データ管理者と連絡先",
        K_MAIL: "連絡先：{email}",
        K_INAPP: "ご質問、プライバシーに関する請求（GDPR第15〜22条、KVKK第11条）、不具合は、アプリの 設定 → データとプライバシー → サポート をご利用ください。",
        K_OPEN: "Adornを開く",
        K_USING: "Adornの利用",
        K_CREDITS: "クレジットと支払い",
        K_FAIR: "適正な利用",
        K_CHANGES: "変更",
        K_RASH: "発疹、かぶれ、長引くニキビなど気になることがあれば、皮膚科医や他の専門家に相談してください。",
        K_PDESC: "Adornが端末に保存するものと共有するもの。",
        K_TDESC: "Adornの利用条件。",
    },
    "ko": {
        K_DEL: "계정과 개인 데이터를 영구적으로 삭제합니다. 작은 크레딧 카운터는 이 기기에 남아요.",
        K_CHO: "여기서 동의를 철회하거나, ‘모두 지우기’로 데이터를 지우거나, ‘계정 삭제’로 계정과 개인 데이터를 삭제할 수 있어요.",
        K_CHO_WEB: "설정 → 데이터 및 개인정보에서 동의를 철회하거나, ‘모두 지우기’로 데이터를 지우거나, ‘계정 삭제’로 계정과 개인 데이터를 삭제할 수 있어요.",
        K_UPD: "최종 업데이트: {date}",
        K_WHAT: "Adorn이란",
        K_DEV: "기기에 저장되는 것",
        K_SENT: "무엇을 누구에게 보내나요",
        K_CHOICES: "선택할 수 있는 것",
        K_CTL: "개인정보 처리자 및 연락처",
        K_MAIL: "연락처: {email}",
        K_INAPP: "질문, 개인정보 요청(GDPR 제15–22조, KVKK 제11조), 문제는 앱의 설정 → 데이터 및 개인정보 → 지원을 이용하세요.",
        K_OPEN: "Adorn 열기",
        K_USING: "Adorn 이용",
        K_CREDITS: "크레딧 및 결제",
        K_FAIR: "공정한 이용",
        K_CHANGES: "변경 사항",
        K_RASH: "발진, 이상 반응, 계속되는 여드름 등 걱정되는 점이 있다면 피부과 전문의나 다른 전문가와 상담하세요.",
        K_PDESC: "Adorn이 기기에 저장하는 것과 공유하는 것.",
        K_TDESC: "Adorn 이용 조건.",
    },
    "fi": {
        K_DEL: "Poistaa tilisi ja henkilötietosi pysyvästi. Pieni krediittilaskuri jää tähän laitteeseen.",
        K_CHO: "Voit perua suostumuksesi täällä, tyhjentää tietosi kohdasta ”Tyhjennä kaikki” tai poistaa tilisi ja henkilötietosi kohdasta ”Poista tili”.",
        K_CHO_WEB: "Voit perua suostumuksesi kohdassa Asetukset → Tiedot ja yksityisyys, tyhjentää tietosi kohdasta ”Tyhjennä kaikki” tai poistaa tilisi ja henkilötietosi kohdasta ”Poista tili”.",
        K_UPD: "Päivitetty viimeksi: {date}",
        K_WHAT: "Mikä Adorn on",
        K_DEV: "Laitteellasi",
        K_SENT: "Mitä lähetetään ja kenelle",
        K_CHOICES: "Valintasi",
        K_CTL: "Rekisterinpitäjä ja yhteystiedot",
        K_MAIL: "Yhteystieto: {email}",
        K_INAPP: "Kysymyksiä, tietosuojapyyntöjä (GDPR 15–22 art., KVKK 11 art.) ja ongelmia varten käytä sovelluksessa kohtaa Asetukset → Tiedot ja yksityisyys → Tuki.",
        K_OPEN: "Avaa Adorn",
        K_USING: "Adornin käyttö",
        K_CREDITS: "Krediitit ja maksut",
        K_FAIR: "Asiallinen käyttö",
        K_CHANGES: "Muutokset",
        K_RASH: "Jos sinulla on ihottumaa, reaktio, pitkittynyt akne tai jokin muu huolestuttaa, käänny ihotautilääkärin tai muun asiantuntijan puoleen.",
        K_PDESC: "Mitä Adorn säilyttää laitteellasi ja mitä se jakaa.",
        K_TDESC: "Adornin käyttöehdot.",
    },
    "sv": {
        K_DEL: "Raderar ditt konto och dina personuppgifter permanent. En liten kreditmätare blir kvar på den här enheten.",
        K_CHO: "Du kan återkalla ditt samtycke här, rensa dina uppgifter med ”Rensa allt” eller radera ditt konto och dina personuppgifter med ”Radera konto”.",
        K_CHO_WEB: "Du kan återkalla ditt samtycke under Inställningar → Data och integritet, rensa dina uppgifter med ”Rensa allt” eller radera ditt konto och dina personuppgifter med ”Radera konto”.",
        K_UPD: "Senast uppdaterad: {date}",
        K_WHAT: "Vad Adorn är",
        K_DEV: "På din enhet",
        K_SENT: "Vad som skickas, och till vem",
        K_CHOICES: "Dina val",
        K_CTL: "Personuppgiftsansvarig och kontakt",
        K_MAIL: "Kontakt: {email}",
        K_INAPP: "För frågor, integritetsförfrågningar (GDPR art. 15–22, KVKK art. 11) och problem, använd Inställningar → Data och integritet → Support i appen.",
        K_OPEN: "Öppna Adorn",
        K_USING: "Att använda Adorn",
        K_CREDITS: "Krediter och betalningar",
        K_FAIR: "Skälig användning",
        K_CHANGES: "Ändringar",
        K_RASH: "Vid utslag, en reaktion, ihållande akne eller något annat som oroar dig, kontakta en hudläkare eller annan behörig specialist.",
        K_PDESC: "Vad Adorn sparar på din enhet och vad det delar.",
        K_TDESC: "Villkoren för att använda Adorn.",
    },
}

# ---------------------------------------------------------------- bağlamlı anahtarlar
# Göz aile sekmeleri (eyefam:<İngilizce>): göz için doğal biçim (ru çoğul sıfat: "Карие глаза").
EYEFAM = {
    "tr": ["Kahve", "Ela", "Yeşil", "Gri", "Mavi"],
    "de": ["Braun", "Haselnuss", "Grün", "Grau", "Blau"],
    "es": ["Marrón", "Avellana", "Verde", "Gris", "Azul"],
    "fr": ["Marron", "Noisette", "Vert", "Gris", "Bleu"],
    "it": ["Marrone", "Nocciola", "Verde", "Grigio", "Azzurro"],
    "pt": ["Castanho", "Avelã", "Verde", "Cinza", "Azul"],
    "ru": ["Карие", "Ореховые", "Зелёные", "Серые", "Голубые"],
    "ar": ["بني", "بندقي", "أخضر", "رمادي", "أزرق"],
    "zh": ["棕色", "榛色", "绿色", "灰色", "蓝色"],
    "ja": ["ブラウン", "ヘーゼル", "グリーン", "グレー", "ブルー"],
    "ko": ["갈색", "헤이즐", "그린", "그레이", "블루"],
    "fi": ["Ruskea", "Pähkinänruskea", "Vihreä", "Harmaa", "Sininen"],
    "sv": ["Brun", "Nötbrun", "Grön", "Grå", "Blå"],
}
FAMS = ["Brown", "Hazel", "Green", "Grey", "Blue"]
# Göz tonları (eye:<İngilizce>): yalnızca saçla çakışan ya da göz için farklı söylenen diller.
EYE = {
    "ru": {
        "Black brown": "Чёрно-карие", "Dark brown": "Тёмно-карие", "Chestnut": "Каштановые", "Brown": "Карие",
        "Light brown": "Светло-карие", "Green hazel": "Зелёно-ореховые", "Hazel": "Ореховые", "Amber": "Янтарные",
        "Honey": "Медовые", "Olive green": "Оливково-зелёные", "Green": "Зелёные", "Light green": "Светло-зелёные",
        "Grey green": "Серо-зелёные", "Blue grey": "Серо-голубые", "Grey": "Серые", "Steel blue": "Стально-синие",
        "Blue": "Синие", "Light blue": "Голубые",
    },
    "pt": {"Grey": "Cinza", "Blue grey": "Cinza-azulado", "Grey green": "Verde-acinzentado"},
    "fr": {"Brown": "Marron", "Dark brown": "Marron foncé", "Light brown": "Marron clair", "Black brown": "Brun noir"},
    "es": {"Grey": "Gris"},
    "it": {"Grey": "Grigio"},
}
# Saç teli kalınlığı (thick:<İngilizce>): "saç teli" eril/çoğul uyumu.
THICK = {
    "ru": {"Fine": "Тонкие", "Medium": "Средние", "Thick": "Толстые"},
    "pt": {"Fine": "Fino", "Medium": "Médio", "Thick": "Grosso"},
    "es": {"Fine": "Fino", "Medium": "Medio", "Thick": "Grueso"},
    "it": {"Fine": "Sottile", "Medium": "Medio", "Thick": "Spesso"},
    "fi": {"Fine": "Ohut", "Medium": "Keskipaksu", "Thick": "Paksu"},
    "ja": {"Fine": "細い", "Medium": "普通", "Thick": "太い"},
    "ko": {"Fine": "가늘어요", "Medium": "보통이에요", "Thick": "굵어요"},
}

# ---------------------------------------------------------------- doğrudan düzeltmeler
FIX = {
    # Rusça: göz rengi artık çoğul sıfat ("серые"), cümle buna göre
    "ru": {K_EYE_TIP: "Если у тебя {eye} глаза, тени оттенков {shadow} делают взгляд ярче, а подводка {liner} выглядит мягче чёрной."},
    # Brezilya Portekizcesi (você)
    "pt": {
        "Confirm your age to continue": "Confirme sua idade para continuar",
        "Saved": "Salvos",
        "This permanently deletes your Adorn account and your personal data. This can’t be undone.":
            "Isso exclui permanentemente sua conta Adorn e seus dados pessoais. Não é possível desfazer.",
        "Your personal data is gone. Only a small credit counter stays on this device to prevent misuse of free credits. Adorn will start fresh.":
            "Seus dados pessoais foram apagados. Fica neste dispositivo apenas um pequeno contador de créditos para evitar o abuso de créditos grátis. A Adorn vai recomeçar do zero.",
        "A small credit counter (your balance and today’s free-credit use) stays on this device to prevent misuse of free credits, so deleting doesn’t reset it.":
            "Um pequeno contador de créditos (seu saldo e o uso de créditos grátis de hoje) fica neste dispositivo para evitar o abuso de créditos grátis, por isso excluir não o zera.",
        "“Delete account” removes your personal data. A small credit counter (your balance and today’s free-credit use) stays on this device to prevent misuse of free credits. It contains nothing about you.":
            "“Excluir conta” apaga seus dados pessoais. Um pequeno contador de créditos (seu saldo e o uso de créditos grátis de hoje) fica neste dispositivo para evitar o abuso de créditos grátis. Ele não contém nada sobre você.",
        "Key saved. Replies stay sample replies until you turn on AI data sharing under Data & privacy.":
            "Chave salva. As respostas continuam sendo de exemplo até você ativar o compartilhamento de dados com IA em Dados e privacidade.",
        "For testing only: the key is kept in this browser. In the published app, the key lives on Adorn’s server.":
            "Apenas para testes: a chave fica salva neste navegador. No app publicado, a chave fica no servidor da Adorn.",
        "You prefer a {finish} finish and your skin is dry, so I put hydrating, luminous formulas first.":
            "Você prefere um acabamento {finish} e tem pele seca, por isso coloquei primeiro fórmulas hidratantes e luminosas.",
        "Choose a cream or milk cleanser that leaves skin soft, never tight.":
            "Escolha um limpador em creme ou leite que deixe a pele macia, nunca repuxada.",
    },
}
# pt: kelime düzeyinde Avrupa Portekizcesi → Brezilya
PT_WORDS = [
    (r"\bmaquilhagem\b", "maquiagem"), (r"\bMaquilhagem\b", "Maquiagem"),
    (r"\bmaquilhagens\b", "maquiagens"), (r"\bcontacto\b", "contato"), (r"\bcontactos\b", "contatos"),
    (r"Hipoalergénico", "Hipoalergênico"), (r"\bpus primeiro\b", "coloquei primeiro"), (r"\bpus\b", "coloquei"),
    (r"\bNa app\b", "No app"), (r"\bna app\b", "no app"), (r"\ba app\b", "o app"),
    (r"\becrã\b", "tela"), (r"\btelemóvel\b", "celular"),
]

# ar: dişil hitap → genel (eril) hitap. Uygulamanın geri kalanı ("استخدم", "اختر") bu biçimde.
# (anahtarın başı, [(eski, yeni), ...]); her eski parça o metinde bulunmak zorunda.
AR = [
    ("Why this order: cleanser clears", [("استخدمي", "استخدم"), ("وأعيدي", "وأعد"), ("بقيتِ", "بقيت")]),
    ("Why this order: makeup sits", [("امنحي", "امنح"), ("ضعي البرايمر حيث تحتاجينه", "ضع البرايمر حيث تحتاجه")]),
    ("How to keep it fresh", [("ابني", "ابنِ"), ("وأضيفي", "وأضف"), ("تريدين", "تريد")]),
    ("Why two steps", [("دلّكي", "دلّك"), ("واشطفي", "واشطف"), ("وجفّفي", "وجفّف"), ("ضعي", "ضع"), ("واختمي", "واختم"),
                       ("تجنّبي", "تجنّب"), ("تشعرين", "تشعر")]),
    ("How to treat it kindly", [("لتعامليه", "لتتعامل معه"), ("فكّي", "فكّ"), ("اشطفي", "اشطف"), ("واستخدمي", "واستخدم")]),
    ("Change your goal?", [("تريدين", "تريد")]),
    ("Delete and choose a new goal", [("احذفي واختاري", "احذف واختر")]),
    ("With makeup content off, this program", [("انتقلي", "انتقل"), ("أنهي", "أنهِ")]),
    ("Show Adorn your skin for", [("اعرضي", "اعرض")]),
    ("Do you often wear braids", [("ترتدين", "ترتدي")]),
    ("Pat the lid shade on", [("ربّتي", "ربّت"), ("ادمجي", "ادمج")]),
    ("Draw short dashes", [("ارسمي", "ارسم"), ("صِليها", "صِلها")]),
    ("Warm a little between", [("دفّئي", "دفّئ"), ("وضعيه", "وضعه"), ("وأضيفي", "وأضف"), ("تحتاجين", "تحتاج")]),
    ("Tap a little on the tops", [("ربّتي", "ربّت"), ("وزيدي", "وزِد")]),
    ("Press a small amount with a puff", [("اضغطي", "اضغط")]),
    ("A rice-grain amount", [("ربّتيها", "ربّتها")]),
    ("A liquid glow", [("تمزجينها", "تمزجها"), ("تربّتين", "تربّت")]),
    ("A classic soft-focus powder", [("اختاري", "اختر")]),
    ("look for a red or blue-red base", [("ابحثي", "ابحث")]),
    ("look for a golden or red base", [("ابحثي", "ابحث")]),
    ("On deep skin with a cool undertone", [("اختاري", "اختر"), ("وثبّتيه", "وثبّته")]),
    ("Retinol and niacinamide are generally", [("استخدميهما", "استخدمهما")]),
    ("Retinol and exfoliating acids", [("بدّلي", "بدّل")]),
    ("Vitamin C and niacinamide can be used", [("استخدمي", "استخدم")]),
    ("Vitamin C and exfoliating acids together", [("اتركي", "اترك")]),
    ("AHA and BHA can work together", [("ابدئي", "ابدأ")]),
    ("Start retinol slowly", [("ابدئي", "ابدأ"), ("زيدي", "زِد")]),
    ("AHAs such as glycolic", [("استخدميها", "استخدمها"), ("وتجنبيها", "وتجنّبها"), ("وضعي", "وضع")]),
    ("BHA (salicylic acid)", [("ابدئي", "ابدأ"), ("رطّبي", "رطّب")]),
    ("Benzoyl peroxide targets", [("ابدئي", "ابدأ"), ("وانتبهي", "وانتبه")]),
    ("Hyaluronic acid pairs", [("ضعيه", "ضعه"), ("واحبسيه", "واحبسه")]),
    ("If you're noticing irritation", [("لاحظتِ", "لاحظت"), ("أوقفي", "أوقف"), ("واستشيري", "واستشر")]),
    ("Patch test anything new", [("جرّبي", "جرّب"), ("وأضيفي", "وأضف"),
                                 ("إن كنتِ حاملًا أو مرضعًا أو تستخدمين علاجات بوصفة، فاسألي",
                                  "في حالة الحمل أو الرضاعة أو استخدام علاجات بوصفة، اسأل")]),
    ("For base: a thin layer", [("زيدي", "زِد"), ("تحتاجين", "تحتاج")]),
    ("A skin tint, BB or CC cream", [("ضعيه", "ضعه"), ("وأضيفي", "وأضف"), ("تحتاجين", "تحتاج")]),
    ("For concealer:", [("واضغطي", "واضغط")]),
    ("For blush:", [("ابدئي", "ابدأ"), ("زيدي", "زِد")]),
    ("For lips:", [("واختاري", "واختر")]),
    ("For mascara:", [("حرّكي", "حرّك"), ("وابقي الطبقات", "وأبقِ الطبقات")]),
    ("For eyeliner:", [("ابقي قريبة", "ابقَ قريبًا"), ("ووزّعي", "ووزّع"), ("أردتِ", "أردت")]),
    ("For highlighter:", [("ربّتيه", "ربّته")]),
    ("For powder: press", [("اضغطي", "اضغط"), ("حيث تلمعين", "حيث تلمع بشرتك")]),
    ("For the eye area:", [("ربّتي", "ربّت"), ("وضعي", "وضع")]),
    ("For fine lines, a gentle retinol", [("أبقيه", "أبقِه")]),
    ("If foundation settles", [("رطّبي", "رطّب"), ("واستخدمي", "واستخدم"), ("واضغطي", "واضغط"), ("حيث تلمعين", "حيث تلمع بشرتك")]),
    ("You prefer a {finish} finish and your skin", [("تفضّلين", "تفضّل")]),
    ("You prefer a {finish} finish, so", [("تفضّلين", "تفضّل")]),
    ("You mentioned {skin} skin", [("ذكرتِ", "ذكرت"), ("أضيفي", "أضف")]),
    ("For breakouts, keep it simple", [("اجعليه", "اجعله"), ("راجعي", "راجع")]),
    ("How to make it last for an event", [("حضّري", "حضّر"), ("واتركيها", "واتركها"), ("ابني", "ابنِ"), ("وثبّتي", "وثبّت"),
                                          ("واختاري", "واختر"), ("خذي", "خذ"), ("واختمي", "واختم")]),
    ("For a smoky eye:", [("ضعي", "ضع"), ("واضغطي", "واضغط"), ("ووزّعيها", "ووزّعها"), ("ثم وزّعي", "ثم وزّع"),
                          ("اختمي", "اختم"), ("وأبقي", "وأبقِ")]),
    ("Keep it quick:", [("اجعليه", "اجعله")]),
    ("I can’t look at photos here yet", [("استخدمي", "استخدم"), ("وأمسكي", "وأمسك")]),
    ("For a makeup photo", [("التقطي", "التقط")]),
    ("Choose a cream or milk cleanser", [("اختاري", "اختر")]),
    ("Learn how retinoids", [("تعرّفي", "تعرّف"), ("تبدئين", "تبدأ")]),
    ("See what peptides do", [("اكتشفي", "اكتشف")]),
    ("Seal in moisture tonight", [("احبسي", "احبس")]),
    ("Take every step down", [("مدّي", "مدّ")]),
    ("Tap a gentle eye cream", [("ربّتي على كريم عين لطيف", "ربّت كريم عين لطيفًا")]),
]


def load(lang):
    return json.load(open(os.path.join(L10N, f"{lang}.json"), encoding="utf-8"))


def save(lang, d):
    open(os.path.join(L10N, f"{lang}.json"), "w", encoding="utf-8").write(
        json.dumps(d, ensure_ascii=False, separators=(",", ":")))


for lang in LANGS:
    d = load(lang)
    for k, v in NEW[lang].items():
        d[k] = v
    # göz aile sekmeleri: önceki "eyefam.brown" anahtarı yerine bağlamlı "eyefam:Brown"
    for en, v in zip(FAMS, EYEFAM[lang]):
        d[f"eyefam:{en}"] = v
    for en, v in EYE.get(lang, {}).items():
        d[f"eye:{en}"] = v
    for en, v in THICK.get(lang, {}).items():
        d[f"thick:{en}"] = v
    for k, v in FIX.get(lang, {}).items():
        d[k] = v
    if lang == "pt":
        for k, v in list(d.items()):
            if isinstance(v, str):
                for a, b in PT_WORDS:
                    v = re.sub(a, b, v)
                d[k] = v
    if lang == "ar":
        for head, subs in AR:
            # aynı başlangıçlı birden çok anahtar olabilir: dişil biçimi taşıyanların hepsi düzeltilir
            ks = [k for k in d if k.startswith(head) and isinstance(d[k], str)]
            hit = [k for k in ks if any(a in d[k] for a, _ in subs)]
            if not hit and not any(all(b in d[k] for _, b in subs) for k in ks):
                raise SystemExit(f"ar: '{head}' bulunamadı")
            for k in hit:
                v = d[k]
                for a, b in subs:
                    v = v.replace(a, b)
                d[k] = v
    save(lang, d)
print(f"{len(LANGS)} dil güncellendi")

# ---------------------------------------------------------------- yasal sayfalar (14 dil)
NAMES = [("en", "English"), ("tr", "Türkçe"), ("de", "Deutsch"), ("es", "Español"), ("fr", "Français"),
         ("it", "Italiano"), ("pt", "Português"), ("ru", "Русский"), ("ar", "العربية"), ("zh", "中文"),
         ("ja", "日本語"), ("ko", "한국어"), ("fi", "Suomi"), ("sv", "Svenska")]
DICT = {lang: load(lang) for lang in LANGS}


def T(lang, key):
    if lang == "en":
        return key
    v = DICT[lang].get(key)
    if not isinstance(v, str):
        raise SystemExit(f"{lang}: yasal sayfa metni eksik: {key[:60]}")
    return v


def esc(s):
    return html.escape(s, quote=False)


def ctl_block(lang):
    a, _, b = T(lang, "Data controller: {name}").partition("{name}")
    c, _, e = T(lang, K_MAIL).partition("{email}")
    return (f'<h2>{esc(T(lang, K_CTL))}</h2>\n'
            f'<p class="ctl" hidden>{esc(a)}<span class="ctl-v"></span>{esc(b)}</p>\n'
            f'<p class="mail" hidden>{esc(c)}<a class="mail-v" href="#"></a>{esc(e)}</p>\n'
            f'<p class="inapp">{esc(T(lang, K_INAPP))}</p>')


PRIVACY = [
    ("h", K_WHAT),
    ("p", "Adorn is a beauty assistant. This policy explains what Adorn keeps and what it shares."),
    ("p", "Adorn is meant for people aged 16 and over."),
    ("h", K_DEV),
    ("p", "On this device: your profile, bag, rituals, streak, chats, photo, settings and credits are stored in this browser. Adorn does not sell them or use them for advertising."),
    ("h", K_SENT),
    ("p", "With live answers on and your consent given, your message, the conversation and the profile details Adorn uses, including health details such as allergies, are sent to Anthropic (Claude API) on servers in the United States to write the reply. Photos are sent only when you ask Adorn to look at one."),
    ("p", "Anthropic processes this data on servers in the United States, so it is transferred outside your country."),
    ("p", "Nothing is sent to Anthropic without your explicit consent. If you turn AI data sharing off, the assistant stays off until you agree again."),
    ("p", "Without live answers, nothing is sent: Adorn shows built-in sample replies."),
    ("p", "Voice input uses your browser’s speech service, which may process audio on its provider’s servers."),
    ("h", K_CHOICES),
    ("p", K_CHO_WEB),
    ("p", "“Delete account” removes your personal data. A small credit counter (your balance and today’s free-credit use) stays on this device to prevent misuse of free credits. It contains nothing about you."),
]
TERMS = [
    ("h", K_USING),
    ("p", "Adorn gives general beauty guidance for personal use. It is not medical advice and does not diagnose or treat any condition."),
    ("p", "AI replies can be wrong. Check product labels and patch-test new products before you use them."),
    ("p", K_RASH),
    ("h", K_CREDITS),
    ("p", "Credits have no cash value. Premium, sign-in and real ads aren’t available yet, and nothing is charged."),
    ("h", K_FAIR),
    ("p", "Please don’t use Adorn for anything unlawful or harmful, or to share other people’s personal data."),
    ("p", "Adorn is meant for people aged 16 and over."),
    ("h", K_CHANGES),
    ("p", "Adorn is provided as it is, and these terms may change as the app grows."),
]
UPDATED = "2026-12-14"
UPDATED_STATIC = {"en": "December 14, 2026", "tr": "14 Aralık 2026"}

STYLE = """:root{--bg:#fbf9f6;--card:rgba(255,255,255,.72);--ink:#1c1a18;--ink2:rgba(28,26,24,.74);--ink3:rgba(28,26,24,.6);--tint:#3c2a21;--gold:#8a6e5a;--hair:rgba(60,56,52,.14);color-scheme:light dark}
@media (prefers-color-scheme:dark){:root{--bg:#0f0d0c;--card:rgba(255,255,255,.06);--ink:#f1ebe3;--ink2:rgba(241,235,227,.74);--ink3:rgba(241,235,227,.6);--tint:#ead8c0;--gold:#d1bb9e;--hair:rgba(255,245,235,.12)}}
*{box-sizing:border-box}
html,body{margin:0;background:var(--bg);color:var(--ink)}
body{font:400 1rem/1.5 -apple-system,BlinkMacSystemFont,"SF Pro Text","Helvetica Neue","Hanken Grotesk",Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased;padding:max(24px,env(safe-area-inset-top)) 16px 48px}
main{max-width:640px;margin:0 auto}
header{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:28px}
.wordmark{font-size:1.5rem;font-weight:650;letter-spacing:-.04em;color:var(--tint);text-decoration:none}
.lang{position:relative;display:inline-flex;align-items:center;border-radius:999px;background:var(--card);box-shadow:inset 0 0 0 1px var(--hair)}
.lang select{appearance:none;-webkit-appearance:none;min-height:40px;padding:0 34px 0 16px;border:0;border-radius:999px;background:transparent;color:var(--tint);font:inherit;font-size:.875rem;font-weight:600;cursor:pointer}
.lang::after{content:"";position:absolute;inset-inline-end:15px;top:50%;width:6px;height:6px;margin-top:-5px;border-right:1.5px solid var(--tint);border-bottom:1.5px solid var(--tint);transform:rotate(45deg);pointer-events:none}
[dir=rtl] .lang select{padding:0 16px 0 34px}
.lang select:focus-visible{outline:2px solid var(--tint);outline-offset:2px}
h1{font-size:2rem;line-height:2.25rem;font-weight:650;letter-spacing:-.035em;margin:0 0 6px}
[lang=ar] h1,[lang=ja] h1,[lang=zh] h1,[lang=ko] h1{letter-spacing:0}
.updated{color:var(--ink3);font-size:.8125rem;margin:0 0 24px}
section{background:var(--card);border-radius:22px;padding:20px;box-shadow:inset 0 0 0 1px var(--hair);-webkit-backdrop-filter:blur(18px);backdrop-filter:blur(18px)}
h2{font-size:1.0625rem;font-weight:650;margin:22px 0 6px;color:var(--tint)}
h2:first-child{margin-top:0}
p,li{color:var(--ink2);margin:0 0 10px}
ul{padding-inline-start:20px;margin:0 0 10px}
a{color:var(--tint)}
footer{margin-top:24px;font-size:.8125rem;color:var(--ink3);display:flex;gap:16px;flex-wrap:wrap}
[hidden]{display:none!important}"""

SCRIPT = """<script>
// Bu sayfa l10n/*.json'daki uygulama içi metinlerden dev/l10n_round20k.py ile üretilir; elle düzenleme.
// Dil sırası: ?lang= → uygulamanın dili (localStorage adorn:lang) → cihaz dili → İngilizce.
// Veri sorumlusu ve iletişim config.js (legal) alanlarından okunur; boşken uygulama içi Destek'e yönlendirilir.
(function () {
  var SUP = %(sup)s, TITLES = %(titles)s, LANGLBL = %(langlbl)s;
  var L = (window.ADORN_CONFIG || {}).legal || {};
  var who = [L.controllerName, L.controllerAddress].filter(Boolean).join(', ');
  document.querySelectorAll('.ctl').forEach(function (p) { if (who) { p.hidden = false; p.querySelector('.ctl-v').textContent = who; } });
  document.querySelectorAll('.mail').forEach(function (p) {
    if (!L.supportEmail) return;
    var a = p.querySelector('.mail-v'); a.textContent = L.supportEmail; a.href = 'mailto:' + L.supportEmail; p.hidden = false;
  });
  function pick(x) { x = String(x || '').slice(0, 2).toLowerCase(); return SUP.indexOf(x) >= 0 ? x : null; }
  var sel = document.getElementById('lang');
  function set(l, push) {
    var root = document.documentElement;
    root.lang = l; root.dir = l === 'ar' ? 'rtl' : 'ltr';
    document.title = TITLES[l];
    sel.value = l; sel.setAttribute('aria-label', LANGLBL[l]);
    document.querySelectorAll('[data-l]').forEach(function (d) { d.hidden = d.getAttribute('data-l') !== l; });
    // Tarih cihazın biçiminde, seçilen dilde
    document.querySelectorAll('time[data-d]').forEach(function (t) {
      try { t.textContent = new Intl.DateTimeFormat(l, { year: 'numeric', month: 'long', day: 'numeric' }).format(new Date(t.getAttribute('datetime') + 'T12:00:00')); } catch (e) {}
    });
    // Sayfalar arası bağlantılar seçilen dili taşır
    document.querySelectorAll('a[data-k]').forEach(function (a) { a.href = a.getAttribute('data-k') + (a.getAttribute('data-k') === './' ? '' : '?lang=' + l); });
    if (push) try { history.replaceState(null, '', location.pathname + '?lang=' + l + location.hash); } catch (e) {}
  }
  var q = pick((location.search.match(/[?&]lang=([A-Za-z-]+)/) || [])[1]);
  var app = null;
  try { app = pick(localStorage.getItem('adorn:lang')); } catch (e) {}
  var dev = null;
  (navigator.languages || [navigator.language]).some(function (x) { dev = pick(x); return !!dev; });
  set(q || app || dev || 'en');
  sel.addEventListener('change', function () { set(sel.value, true); });
})();
</script>"""


def page(kind):
    items = PRIVACY if kind == "privacy" else TERMS
    title_key = "Privacy policy" if kind == "privacy" else "Terms of use"
    desc_key = K_PDESC if kind == "privacy" else K_TDESC
    langs = ["en"] + LANGS
    blocks = []
    for lang in langs:
        rtl = ' dir="rtl"' if lang == "ar" else ""
        body = []
        for t, k in items:
            body.append(f"<h2>{esc(T(lang, k))}</h2>" if t == "h" else f"<p>{esc(T(lang, k))}</p>")
        body.append(ctl_block(lang))
        upd_a, _, upd_b = T(lang, K_UPD).partition("{date}")
        date = UPDATED_STATIC.get(lang, UPDATED)
        hidden = "" if lang == "en" else " hidden"
        blocks.append(
            f'<div lang="{lang}"{rtl} data-l="{lang}"{hidden}>\n'
            f'<h1>{esc(T(lang, title_key))}</h1>\n'
            f'<p class="updated">{esc(upd_a)}<time data-d datetime="{UPDATED}">{date}</time>{esc(upd_b)}</p>\n'
            f'<section>\n' + "\n".join(body) + "\n</section>\n"
            f'<footer><a data-k="privacy.html" href="privacy.html?lang={lang}">{esc(T(lang, "Privacy policy"))}</a>'
            f'<a data-k="terms.html" href="terms.html?lang={lang}">{esc(T(lang, "Terms of use"))}</a>'
            f'<a data-k="./" href="./">{esc(T(lang, K_OPEN))}</a></footer></div>')
    opts = "".join(f'<option value="{c}" lang="{c}">{n}</option>' for c, n in NAMES)
    titles = {l: f"Adorn — {T(l, title_key)}" for l in langs}
    langlbl = {l: T(l, "Language") for l in langs}
    script = SCRIPT % {
        "sup": json.dumps(langs),
        "titles": json.dumps(titles, ensure_ascii=False),
        "langlbl": json.dumps(langlbl, ensure_ascii=False),
    }
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'" />
<title>Adorn — {esc(title_key[0].upper() + title_key[1:])}</title>
<meta name="description" content="{html.escape(desc_key)}" />
<link rel="icon" type="image/png" sizes="64x64" href="icons/favicon-64.png" />
<style>
{STYLE}
</style>
<script src="config.js"></script>
</head>
<body>
<main>
<header><a class="wordmark" href="./">adorn</a>
<label class="lang"><select id="lang" aria-label="Language">{opts}</select></label></header>
{chr(10).join(blocks)}
</main>
{script}
</body>
</html>
"""


for kind in ("privacy", "terms"):
    open(os.path.join(HERE, "..", f"{kind}.html"), "w", encoding="utf-8").write(page(kind))
print("privacy.html ve terms.html 14 dilde üretildi")
