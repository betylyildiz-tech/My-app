# Elli ikinci turun metinleri: yeni çeviriler ve "kredi sayacı kalır" diyen eski metinlerin yerine geçenler.
# privacy.html içindeki aynı cümle de buradan güncellenir.
# Kullanım: python3 dev/l10n_round52.py   (tekrar çalıştırmak güvenlidir)
import json, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
K = [
    "Your personal data is gone. Adorn will start fresh.",
    "Your credits start over too.",
    "“Delete account” removes your personal data from this device and resets your credits.",
    "Your profile, bag, rituals, streak, chats and credits are stored on this device. “Delete account” removes all of it permanently.",
    "Permanently deletes your account and personal data.",
    "What Adorn remembers, and where, is explained under “How your information is used” and in the privacy policy under Data & privacy. “Clear everything” removes your personal data from this device at any time.",
    "Claim your welcome gift",
    "{n} more credits, on us.",
    "You now have {n} credits.",
    "Claim my gift",
    "Welcome gift",
    "Just once",
]
# "Her şeyi temizle" metni: eski çevirinin ilk ve son cümlesi kalır, ortadaki değişir
C_OLD = "This deletes your chats, profile, bag, rituals, streak, photo, API key and AI consent from this device. Your credit balance and today’s free-credit use are kept. This can’t be undone."
C_NEW = "This deletes your chats, profile, bag, rituals, streak, photo, API key and AI consent from this device. Your credits start over too. This can’t be undone."
OLD = [
    C_OLD,
    "Your personal data is gone. Only a small credit counter stays on this device to prevent misuse of free credits. Adorn will start fresh.",
    "A small credit counter (your balance and today’s free-credit use) stays on this device to prevent misuse of free credits, so deleting doesn’t reset it.",
    "“Delete account” removes your personal data. A small credit counter (your balance and today’s free-credit use) stays on this device to prevent misuse of free credits. It contains nothing about you.",
    "Your profile, bag, rituals, streak, chats and credits are stored on this device. “Delete account” removes all of it permanently, except a small credit counter that keeps the daily limits fair.",
    "Permanently deletes your account and personal data. A small credit counter stays on this device.",
    "What Adorn remembers, and where, is explained under “How your information is used” and in the privacy policy under Data & privacy. “Clear everything” removes your personal data from this device at any time; only the credit counter stays.",
]
T = {
    "tr": ["Kişisel verilerin silindi. Adorn baştan başlayacak.", "Kredilerin de baştan başlar.", "“Hesabı sil” kişisel verilerini bu cihazdan siler ve kredilerini sıfırlar.", "Profilin, çantan, ritüellerin, serin, sohbetlerin ve kredilerin bu cihazda saklanır. “Hesabı sil” hepsini kalıcı olarak siler.", "Hesabını ve kişisel verilerini kalıcı olarak siler.", "Adorn'un neyi nerede hatırladığı “Bilgilerin nasıl kullanılır” bölümünde ve Veri ve gizlilik altındaki gizlilik politikasında açıklanır. “Her şeyi temizle” kişisel verilerini istediğin an bu cihazdan siler.", "Hoş geldin ödülünü al", "{n} kredi daha, bizden hediye.", "Artık {n} kredin var.", "Ödülümü al", "Hoş geldin ödülü", "Tek seferlik"],
    "de": ["Deine persönlichen Daten sind gelöscht. Adorn startet neu.", "Auch deine Credits beginnen von vorn.", "„Konto löschen“ entfernt deine persönlichen Daten von diesem Gerät und setzt deine Credits zurück.", "Dein Profil, deine Tasche, Rituale, Serie, Chats und Credits werden auf diesem Gerät gespeichert. „Konto löschen“ entfernt alles dauerhaft.", "Löscht dein Konto und deine persönlichen Daten dauerhaft.", "Was Adorn sich wo merkt, steht unter „Wie deine Informationen verwendet werden“ und in der Datenschutzerklärung unter Daten & Datenschutz. „Alles löschen“ entfernt deine persönlichen Daten jederzeit von diesem Gerät.", "Hol dir dein Willkommensgeschenk", "{n} Credits extra, geschenkt.", "Du hast jetzt {n} Credits.", "Geschenk abholen", "Willkommensgeschenk", "Einmalig"],
    "es": ["Tus datos personales se han borrado. Adorn empezará de cero.", "Tus créditos también empiezan de cero.", "«Eliminar cuenta» borra tus datos personales de este dispositivo y restablece tus créditos.", "Tu perfil, neceser, rituales, racha, chats y créditos se guardan en este dispositivo. «Eliminar cuenta» lo borra todo para siempre.", "Elimina de forma permanente tu cuenta y tus datos personales.", "Qué recuerda Adorn, y dónde, se explica en «Cómo se usa tu información» y en la política de privacidad, en Datos y privacidad. «Borrar todo» elimina tus datos personales de este dispositivo cuando quieras.", "Recoge tu regalo de bienvenida", "{n} créditos más, de nuestra parte.", "Ahora tienes {n} créditos.", "Recoger mi regalo", "Regalo de bienvenida", "Solo una vez"],
    "fr": ["Tes données personnelles ont été effacées. Adorn va repartir de zéro.", "Tes crédits repartent aussi de zéro.", "« Supprimer le compte » efface tes données personnelles de cet appareil et réinitialise tes crédits.", "Ton profil, ta trousse, tes rituels, ta série, tes chats et tes crédits sont stockés sur cet appareil. « Supprimer le compte » efface tout définitivement.", "Supprime définitivement ton compte et tes données personnelles.", "Ce dont Adorn se souvient, et où, est expliqué dans « Comment tes informations sont utilisées » et dans la politique de confidentialité, sous Données et confidentialité. « Tout effacer » supprime tes données personnelles de cet appareil à tout moment.", "Récupère ton cadeau de bienvenue", "{n} crédits de plus, offerts.", "Tu as maintenant {n} crédits.", "Récupérer mon cadeau", "Cadeau de bienvenue", "Une seule fois"],
    "it": ["I tuoi dati personali sono stati eliminati. Adorn ripartirà da zero.", "Anche i tuoi crediti ripartono da zero.", "“Elimina account” rimuove i tuoi dati personali da questo dispositivo e azzera i tuoi crediti.", "Profilo, beauty case, rituali, serie, chat e crediti sono salvati su questo dispositivo. “Elimina account” cancella tutto per sempre.", "Elimina definitivamente il tuo account e i tuoi dati personali.", "Cosa ricorda Adorn, e dove, è spiegato in “Come vengono usate le tue informazioni” e nell’informativa sulla privacy, in Dati e privacy. “Cancella tutto” rimuove i tuoi dati personali da questo dispositivo in qualsiasi momento.", "Ritira il tuo regalo di benvenuto", "{n} crediti in più, li offriamo noi.", "Ora hai {n} crediti.", "Ritira il regalo", "Regalo di benvenuto", "Una sola volta"],
    "pt": ["Seus dados pessoais foram apagados. A Adorn vai recomeçar do zero.", "Seus créditos também recomeçam do zero.", "“Excluir conta” apaga seus dados pessoais deste dispositivo e reinicia seus créditos.", "Seu perfil, nécessaire, rituais, sequência, chats e créditos ficam salvos neste dispositivo. “Excluir conta” apaga tudo para sempre.", "Exclui permanentemente sua conta e seus dados pessoais.", "O que a Adorn lembra, e onde, está explicado em “Como suas informações são usadas” e na política de privacidade, em Dados e privacidade. “Limpar tudo” remove seus dados pessoais deste dispositivo a qualquer momento.", "Pegue seu presente de boas-vindas", "Mais {n} créditos, por nossa conta.", "Agora você tem {n} créditos.", "Pegar meu presente", "Presente de boas-vindas", "Só uma vez"],
    "ru": ["Твои личные данные удалены. Adorn начнёт с чистого листа.", "Кредиты тоже начнутся заново.", "«Удалить аккаунт» стирает твои личные данные с этого устройства и сбрасывает кредиты.", "Профиль, косметичка, ритуалы, серия, чаты и кредиты хранятся на этом устройстве. «Удалить аккаунт» стирает всё навсегда.", "Навсегда удаляет твой аккаунт и личные данные.", "Что и где запоминает Adorn, объяснено в разделе «Как используется твоя информация» и в политике конфиденциальности в разделе «Данные и конфиденциальность». «Очистить всё» в любой момент удаляет твои личные данные с этого устройства.", "Забери приветственный подарок", "Ещё {n} кредитов в подарок.", "Теперь кредитов у тебя: {n}.", "Забрать подарок", "Приветственный подарок", "Один раз"],
    "ar": ["تم حذف بياناتك الشخصية. سيبدأ Adorn من جديد.", "يبدأ رصيدك من جديد أيضًا.", "«حذف الحساب» يزيل بياناتك الشخصية من هذا الجهاز ويعيد ضبط رصيدك.", "يُحفظ ملفك الشخصي وحقيبتك وطقوسك وسلسلتك ومحادثاتك ورصيدك على هذا الجهاز. يحذف «حذف الحساب» كل ذلك نهائيًا.", "يحذف حسابك وبياناتك الشخصية نهائيًا.", "ما يتذكره Adorn وأين، موضّح في «كيف تُستخدم معلوماتك» وفي سياسة الخصوصية ضمن البيانات والخصوصية. يزيل «مسح كل شيء» بياناتك الشخصية من هذا الجهاز في أي وقت.", "استلم هدية الترحيب", "رصيد إضافي هدية منا: {n}", "رصيدك الآن: {n}", "استلام هديتي", "هدية الترحيب", "مرة واحدة فقط"],
    "zh": ["你的个人数据已删除。Adorn 将重新开始。", "你的积分也会重新开始。", "“删除账户”会从此设备删除你的个人数据并重置积分。", "你的个人资料、化妆包、仪式、连续天数、聊天和积分都保存在这台设备上。“删除账户”会永久删除全部内容。", "永久删除你的账户和个人数据。", "Adorn 记住了什么、保存在哪里，在“你的信息如何被使用”和“数据与隐私”下的隐私政策中有说明。“清除全部”可随时从这台设备删除你的个人数据。", "领取你的欢迎礼", "再送你 {n} 积分。", "你现在有 {n} 积分。", "领取礼物", "欢迎礼", "仅限一次"],
    "ja": ["個人データは削除されました。Adorn は最初から始まります。", "クレジットも最初からになります。", "「アカウントを削除」で、この端末の個人データが消去され、クレジットもリセットされます。", "プロフィール、ポーチ、リチュアル、連続記録、チャット、クレジットはこの端末に保存されます。「アカウントを削除」はすべてを完全に消去します。", "アカウントと個人データを完全に削除します。", "Adorn が何をどこに記憶しているかは、「情報の使われ方」と「データとプライバシー」内のプライバシーポリシーで説明しています。「すべて消去」でいつでもこの端末から個人データを削除できます。", "ウェルカムギフトを受け取ろう", "さらに {n} クレジットをプレゼント。", "クレジットは {n} になりました。", "ギフトを受け取る", "ウェルカムギフト", "1 回限り"],
    "ko": ["개인 데이터가 삭제되었어요. Adorn이 처음부터 시작해요.", "크레딧도 처음부터 다시 시작해요.", "“계정 삭제”는 이 기기에서 개인 데이터를 지우고 크레딧을 초기화해요.", "프로필, 파우치, 리추얼, 연속 기록, 채팅, 크레딧은 이 기기에 저장돼요. ‘계정 삭제’는 모두 영구 삭제해요.", "계정과 개인 데이터를 영구적으로 삭제합니다.", "Adorn이 무엇을 어디에 기억하는지는 ‘내 정보가 사용되는 방식’과 데이터 및 개인정보의 개인정보 처리방침에 설명돼 있어요. ‘모두 지우기’는 언제든 이 기기에서 개인 데이터를 지워요.", "환영 선물을 받으세요", "크레딧 {n}개를 더 드려요.", "이제 크레딧이 {n}개예요.", "선물 받기", "환영 선물", "한 번만"],
    "fi": ["Henkilötietosi on poistettu. Adorn aloittaa alusta.", "Myös krediittisi alkavat alusta.", "”Poista tili” poistaa henkilötietosi tältä laitteelta ja nollaa krediittisi.", "Profiilisi, meikkipussisi, rituaalisi, putkesi, keskustelusi ja krediittisi tallennetaan tälle laitteelle. ”Poista tili” poistaa kaiken pysyvästi.", "Poistaa tilisi ja henkilötietosi pysyvästi.", "Mitä Adorn muistaa ja missä, kerrotaan kohdassa ”Miten tietojasi käytetään” ja tietosuojakäytännössä kohdassa Tiedot ja yksityisyys. ”Tyhjennä kaikki” poistaa henkilötietosi tältä laitteelta milloin tahansa.", "Lunasta tervetulolahjasi", "{n} krediittiä lisää, meiltä sinulle.", "Sinulla on nyt {n} krediittiä.", "Lunasta lahja", "Tervetulolahja", "Vain kerran"],
    "sv": ["Dina personuppgifter är borta. Adorn börjar om från början.", "Dina krediter börjar också om.", "”Radera konto” tar bort dina personuppgifter från den här enheten och nollställer dina krediter.", "Din profil, necessär, ritualer, svit, chattar och krediter sparas på den här enheten. ”Radera konto” tar bort allt permanent.", "Raderar ditt konto och dina personuppgifter permanent.", "Vad Adorn kommer ihåg, och var, förklaras under ”Så används din information” och i integritetspolicyn under Data och integritet. ”Rensa allt” tar bort dina personuppgifter från den här enheten när du vill.", "Hämta din välkomstgåva", "{n} krediter till, från oss.", "Du har nu {n} krediter.", "Hämta min gåva", "Välkomstgåva", "Bara en gång"],
}
gizlilik = os.path.join(ROOT, "privacy.html")
sayfa = open(gizlilik, encoding="utf-8").read()
sayfa = sayfa.replace(f"<p>{OLD[3]}</p>", f"<p>{K[2]}</p>")
for lang, vals in T.items():
    assert len(vals) == len(K), lang
    path = os.path.join(ROOT, "l10n", f"{lang}.json")
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    if C_OLD in d:
        c = re.findall(r"[^。]+。|.+?\.(?:\s|$)", d[C_OLD])
        assert len(c) == 3, (lang, c)
        d[C_NEW] = c[0] + vals[1] + ("" if lang in ("zh", "ja") else " ") + c[2]
    if OLD[3] in d:
        eski = f"<p>{d[OLD[3]]}</p>"
        assert sayfa.count(eski) == 1, (lang, "privacy.html")
        sayfa = sayfa.replace(eski, f"<p>{vals[2]}</p>")
    for k in OLD:
        d.pop(k, None)
    d.update(zip(K, vals))
    with open(path, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, separators=(",", ":"))
open(gizlilik, "w", encoding="utf-8").write(sayfa)
print(f"{len(T)} dil, {len(K) + 1} metin")
