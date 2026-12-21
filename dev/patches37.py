# Otuz yedinci tur: "Seni özledim" hatırlatıcısı (yerel bildirim, sunucusuz).
# - Yalnızca App Store sürümünde (Capacitor + @capacitor/local-notifications eklentisi) çalışır;
#   web/PWA'da hiçbir şey yapmaz.
# - Her açılışta ve uygulamaya her dönüşte eski hatırlatıcılar iptal edilir, yenileri kurulur:
#   ertesi gün ve üç gün sonra saat 19:00. Kullanıcı o gün girerse bildirim hiç gelmez,
#   çünkü giriş yeni planı kurarken eskisini siler.
# - Bildirim izni bağlam içinde, seri sayfası ilk açıldığında istenir.
# Geri almak için patches.py'deki patches37 exec satırı çıkarılıp yeniden derlenir.

p("r37-miss", """    document.addEventListener(`visibilitychange`, () => {
      document.visibilityState === `visible` && __stkRead();
    }));""", """    document.addEventListener(`visibilitychange`, () => {
      document.visibilityState === `visible` && __stkRead();
    }));
  // 37: "Seni özledim" yerel bildirimi. Yalnızca yerel (App Store) sürümde eklenti varsa çalışır.
  const __MISS_IDS = [3701, 3703];
  function __missPlugin() {
    try {
      let e = typeof window < `u` && window.Capacitor;
      return e && e.isNativePlatform && e.isNativePlatform() && e.Plugins && e.Plugins.LocalNotifications
        ? e.Plugins.LocalNotifications
        : null;
    } catch {
      return null;
    }
  }
  async function __missSchedule(__ask) {
    let e = __missPlugin();
    if (!e) return;
    try {
      let t = (await e.checkPermissions()).display;
      if (t !== `granted` && __ask && t !== `denied`) t = (await e.requestPermissions()).display;
      await e.cancel({ notifications: __MISS_IDS.map((e) => ({ id: e })) });
      if (t !== `granted`) return;
      let n = new Date();
      await e.schedule({
        notifications: [1, 3].map((r, i) => ({
          id: __MISS_IDS[i],
          title: I(`I miss you`),
          body: I(`Your streak is waiting. Come back for today's ritual.`),
          schedule: { at: new Date(n.getFullYear(), n.getMonth(), n.getDate() + r, 19, 0, 0), allowWhileIdle: !0 },
        })),
      });
    } catch {}
  }
  typeof window < `u` &&
    (setTimeout(() => __missSchedule(!1), 1500),
    document.addEventListener(`visibilitychange`, () => {
      document.visibilityState === `visible` && __missSchedule(!1);
    }));""")

p("r37-ask", """  function __StreakPage({ onAsk: __ask }) {
    let [t, n] = (0, y.useState)(__stkRead),""", """  function __StreakPage({ onAsk: __ask }) {
    // 37: bildirim iznini bağlam içinde, seri sayfasında iste
    (0, y.useEffect)(() => {
      __missSchedule(!0);
    }, []);
    let [t, n] = (0, y.useState)(__stkRead),""")
