# Sekizinci tur: App Store cilası. Tasarım (renk, logo, görseller, yerleşim) aynı kalır.
# - Onboarding ilk karede açılır (kayıtlı veri beklenmez), WebGL arka planı onboarding
#   sırasında hiç başlamaz, seçimden sonraki bekleme kısaldı, geçişler yönlü ve yaylı.
# - Onboarding arka planında paletle yavaşça akan sıvı ışık ve köşede küçük adorn logosu.
# - Ayarlar: "Veri ve gizlilik" bölümü, yapay zeka veri izni anahtarı, "Hesabı sil" akışı.
# - Asistan ilk kullanılmadan önce yapay zeka onay ekranı; izin yoksa hiçbir şey gönderilmez.
# - Gizli geliştirici seçenekleri ve sahte premium anahtarı kaldırıldı.
# - Canlı anahtar alanı merkezi yapılandırmaya (config.js) bağlandı.
# patches.py içinden exec ile çalışır.

# ---------------------------------------------------------------- Onboarding: ilk karede aç
# Kök neden: onboarding, kayıtlı alan ve sunucu yetenekleri yüklenene kadar (11 sn'ye kadar
# zaman aşımı) açılmıyordu; o sırada ana sayfa görünüp sonra onboarding üstüne geliyordu.
p("onb-instant-state", """    let [je, Me] = (0, y.useState)(!1),
      [__wlOpen, __wl] = (0, y.useState)(!1),""", """    let [je, Me] = (0, y.useState)(() => {
        try {
          let e = window.localStorage;
          return !(
            e.getItem(`hasSeenOnboarding`) === `true` || e.getItem(`adorn:seen`) === `1`
          );
        } catch {
          return !1;
        }
      }),
      [__wlOpen, __wl] = (0, y.useState)(!1),""")
p("onb-instant-load", """            Iu(!!o?.onboarded)
              ? o?.glowSeen !== ru() &&
                window.setTimeout(() => {""", """            Iu(!!o?.onboarded)
              ? (Me(!1), o?.glowSeen !== ru()) &&
                window.setTimeout(() => {""")

# Kök neden: WebGL arka planı (gölgelendirici derleme + saniyede 30 kare) onboarding'in
# arkasında da çalışıyor, ilk dokunuşlarda takılmaya yol açıyordu. Onboarding kendi
# hafif CSS sıvı ışığını kullanır; WebGL onboarding bittikten sonra başlar.
p("onb-no-webgl", """      Hn = at && !ut && zt.animatedBackground !== !1,""",
  """      Hn = at && !ut && !je && zt.animatedBackground !== !1,""")

# Seçim beklemesi 360 ms → 90 ms; geçiş yönü (ileri / geri) bölüm sınıfına yazılır
p("onb-pick-delay", """              (u.current = !1), l(null), t();
            },
            hp() ? 0 : 360,
          ));
      },""", """              (u.current = !1), l(null), (__dir.current = 1), t();
            },
            hp() ? 0 : 90,
          ));
      },""")
p("onb-dir-ref", """      [c, l] = (0, y.useState)(null),
      u = (0, y.useRef)(!1),
      d = (t, n = {}) => {
        let r = n.level ?? i;""", """      [c, l] = (0, y.useState)(null),
      u = (0, y.useRef)(!1),
      __dir = (0, y.useRef)(1),
      __sc = (e) => `onboarding-step ${e} ${__dir.current < 0 ? `is-back` : `is-forward`}`,
      d = (t, n = {}) => {
        let r = n.level ?? i;""")
p("onb-back-dir", """                    className: `onboarding-back`,
                    onClick: () => r(n - 1),""", """                    className: `onboarding-back`,
                    onClick: () => {
                      (__dir.current = -1), to(`tap`), r(n - 1);
                    },""")
p("onb-s0-class", """              className: `onboarding-step onboarding-hello`,""", """              className: __sc(`onboarding-hello`),""")
# Adım 1–3 bölümleri aynı sınıfı taşır; her biri anahtarıyla ayrı eşleşir
p("onb-s1-class", """          n === 1 &&
            (0, R.jsxs)(`section`, {
              className: `onboarding-step`,""", """          n === 1 &&
            (0, R.jsxs)(`section`, {
              className: __sc(``),""")
p("onb-s2-class", """          n === 2 &&
            (0, R.jsxs)(`section`, {
              className: `onboarding-step`,""", """          n === 2 &&
            (0, R.jsxs)(`section`, {
              className: __sc(``),""")
p("onb-s3-class", """          n === 3 &&
            (0, R.jsxs)(`section`, {
              className: `onboarding-step`,""", """          n === 3 &&
            (0, R.jsxs)(`section`, {
              className: __sc(``),""")

# Sıvı ışık zemini ve köşedeki logo
p("onb-liquid-open", """    return (0, R.jsx)(`div`, {
      className: `onboarding`,
      role: `dialog`,
      "aria-modal": `true`,
      "aria-label": I(`Set up Adorn`),
      children: (0, R.jsxs)(`div`, {
        className: `onboarding-inner`,""", """    return (0, R.jsxs)(`div`, {
      className: `onboarding has-liquid`,
      role: `dialog`,
      "aria-modal": `true`,
      "aria-label": I(`Set up Adorn`),
      children: [
        (0, R.jsx)(__Liquid, {}),
        n > 0 &&
          (0, R.jsx)(`span`, {
            className: `wordmark onboarding-mark`,
            "aria-hidden": `true`,
            children: `adorn`,
          }),
        (0, R.jsxs)(`div`, {
        className: `onboarding-inner`,""")
p("onb-liquid-close", """            }, `s3`),
        ],
      }),
    });
  }""", """            }, `s3`),
        ],
      }),
      ],
    });
  }""")

# ---------------------------------------------------------------- Geliştirici seçenekleri kaldırıldı
p("dev-off-effect", """    (0, y.useEffect)(() => {
      o(Wu());
    }, []);""", """    (0, y.useEffect)(() => {
      try {
        window.localStorage.removeItem(`adorn:devOptions`);
      } catch {}
    }, []);""")
p("dev-off-premium", """              i(!!o.premium)),""", """              i(!1)),""")
p("dev-off-settings", """                              (0, R.jsx)(__Policies, {}),
                              a &&
                                (0, R.jsx)(Ku, {
                                  onLock: () => o(!1),
                                  onResetOnboarding: () => {
                                    Ru(),
                                      We(null),
                                      window.setTimeout(() => Me(!0), 250);
                                  },
                                }),
                              (0, R.jsx)(Gu, { onUnlock: () => o(!0) }),""", """                              (0, R.jsx)(__Policies, {}),
                              (0, R.jsx)(__PrivacyGroup, {}),
                              (0, R.jsx)(`div`, {
                                className: `app-version`,
                                children: (0, R.jsx)(`span`, {
                                  children: `Adorn ${zu}`,
                                }),
                              }),""")

# ---------------------------------------------------------------- Canlı anahtar alanı yapılandırmaya bağlı
# Sunucu adresi (config.js → api.baseUrl) girildiğinde ya da deviceApiKey kapatıldığında
# cihazda anahtar yapıştırma alanı görünmez; anahtar sunucuda durur.
p("key-config", """                                  (0, R.jsx)(__ClaudeKey, {}),""", """                                  __cfg().features?.deviceApiKey !== !1 &&
                                    !__cfg().api?.baseUrl &&
                                    (0, R.jsx)(__ClaudeKey, {}),""")

# ---------------------------------------------------------------- Hesap silme paneli kök düzeyde açılır
# Ayarlar bir modal çekmece (Radix/vaul): açıkken gövdeye pointer-events: none koyar ve dışarıya
# dokunulunca kapanır. Panel bu yüzden çekmecenin içinden değil, çekmece kapatılıp kökten açılır.
p("delete-listener", """    (0, y.useEffect)(() => {
      let e = (e) => {
        ce(null), N(!1), __cro(e.detail || {});
      };""", """    (0, y.useEffect)(() => {
      let e = () => {
        We(null), ce(null), N(!1), __setDel(!0);
      };
      return (
        window.addEventListener(`adorn:delete-account`, e),
        () => window.removeEventListener(`adorn:delete-account`, e)
      );
    }, []);
    (0, y.useEffect)(() => {
      let e = (e) => {
        ce(null), N(!1), __cro(e.detail || {});
      };""")

# Hata: Ayarlar'daki "Premium'a geç" kredi panelini açık çekmecenin arkasında açıyordu; çekmece
# gövdeye pointer-events: none koyduğu için paneldeki hiçbir düğmeye dokunulamıyordu.
# Kredi paneli açılırken çekmece kapanır (seri sayfası çekmece değildir, açık kalır).
p("credits-close-drawer", """      let e = (e) => {
        ce(null), N(!1), __cro(e.detail || {});
      };""", """      let e = (e) => {
        We((e) => (e === `glow` ? e : null)), ce(null), N(!1), __cro(e.detail || {});
      };""")

# ---------------------------------------------------------------- Yapay zeka onayı: sohbet ve fotoğraf
p("consent-state", """      [__crOpen, __cro] = (0, y.useState)(null),""", """      [__crOpen, __cro] = (0, y.useState)(null),
      [__askAi, __setAskAi] = (0, y.useState)(null),
      [__delOpen, __setDel] = (0, y.useState)(!1),""")
p("consent-chat", """    function yn(e) {
      let t = tl(e, J.message);
      if (!t || Gt) return;""", """    function yn(e) {
      let t = tl(e, J.message);
      if (!t || Gt) return;
      if (!__aiOk()) {
        __setAskAi({ run: () => yn(e) });
        return;
      }""")
p("consent-photo", """      let t = e ?? f;
      if (!v || !t || Gt) return;""", """      let t = e ?? f;
      if (!v || !t || Gt) return;
      if (!__aiOk()) {
        __setAskAi({ run: () => bn(e, __note) });
        return;
      }""")
p("consent-render", """              __crOpen &&
                (0, R.jsx)(__Credits, {""", """              __delOpen &&
                (0, R.jsx)(__DeleteAccount, {
                  onClose: () => {
                    __setDel(!1), rn(`settings`);
                  },
                  onWipe: En,
                }),
              __askAi &&
                (0, R.jsx)(__AiConsent, {
                  onAccept: () => {
                    let e = __askAi.run;
                    __aiSet(!0), __setAskAi(null), window.setTimeout(e, 0);
                  },
                  onDecline: () => __setAskAi(null),
                }),
              __crOpen &&
                (0, R.jsx)(__Credits, {""")

# ---------------------------------------------------------------- "Claude API" ibaresi korunur
# 4. turda tüm "Claude" ibareleri "Adorn" yapılıyordu. Gizlilik ve onay metninde işleme ortağı
# dürüstçe "Anthropic (Claude API)" olarak görünmeli; yalnızca bu ifade olduğu gibi kalır.
p("nc-claude-api", "e.replace(/Claude/g, `Adorn`)", "e.replace(/Claude(?! API)/g, `Adorn`)")

# ---------------------------------------------------------------- Bileşenler
POLISH_JS = r'''  function __cfg() {
    return (typeof window < `u` && window.ADORN_CONFIG) || {};
  }
  var __AI_KEY = `adorn:ai-consent`,
    __aiL = new Set();
  function __aiOk() {
    try {
      let e = JSON.parse(localStorage.getItem(__AI_KEY) || `null`);
      return !!(e && e.v === 1 && e.ok === !0);
    } catch {
      return !1;
    }
  }
  function __aiSet(e) {
    try {
      e
        ? localStorage.setItem(__AI_KEY, JSON.stringify({ v: 1, ok: !0, at: new Date().toISOString() }))
        : localStorage.removeItem(__AI_KEY);
    } catch {}
    __aiL.forEach((e) => e());
  }
  function __useAiOk() {
    let [e, t] = (0, y.useState)(__aiOk);
    return (
      (0, y.useEffect)(() => {
        let e = () => t(__aiOk());
        return __aiL.add(e), () => __aiL.delete(e);
      }, []),
      e
    );
  }
  var __AI_LINE = `To provide the chat and assistant experience, the messages you write and related context data are securely sent to the servers of Anthropic (Claude API), our AI processing partner.`;
  function __Liquid() {
    return (0, R.jsxs)(`div`, {
      className: `adorn-liquid`,
      "aria-hidden": `true`,
      children: [
        (0, R.jsx)(`i`, { className: `lq lq-1` }),
        (0, R.jsx)(`i`, { className: `lq lq-2` }),
        (0, R.jsx)(`i`, { className: `lq lq-3` }),
        (0, R.jsx)(`i`, { className: `lq lq-4` }),
      ],
    });
  }
  function __Sheet({ label: e, onClose: t, children: n, tone: r = `` }) {
    let i = (0, y.useRef)(null);
    (0, y.useEffect)(() => {
      let e = document.activeElement,
        n = (e) => {
          e.key === `Escape` && (e.stopPropagation(), t());
        };
      document.addEventListener(`keydown`, n, !0);
      let r = window.requestAnimationFrame(() => {
        i.current?.focus({ preventScroll: !0 });
      });
      return () => {
        document.removeEventListener(`keydown`, n, !0),
          window.cancelAnimationFrame(r),
          e?.focus?.({ preventScroll: !0 });
      };
    }, []);
    return rt.createPortal(
      (0, R.jsx)(`div`, {
        className: `adorn-sheet-scrim`,
        onClick: (e) => {
          e.target === e.currentTarget && t();
        },
        children: (0, R.jsx)(`div`, {
          ref: i,
          tabIndex: -1,
          className: `adorn-sheet ${r}`,
          role: `dialog`,
          "aria-modal": `true`,
          "aria-label": e,
          children: n,
        }),
      }),
      document.body,
    );
  }
  function __AiConsent({ onAccept: e, onDecline: t }) {
    return (0, R.jsxs)(__Sheet, {
      label: I(`Before you chat with Adorn`),
      onClose: t,
      tone: `is-consent`,
      children: [
        (0, R.jsx)(`span`, { className: `wordmark adorn-sheet-mark`, children: `adorn` }),
        (0, R.jsx)(`h2`, { children: I(`Before you chat with Adorn`) }),
        (0, R.jsx)(`p`, { className: `adorn-sheet-lead`, children: I(__AI_LINE) }),
        (0, R.jsxs)(`ul`, {
          className: `adorn-sheet-list`,
          children: [
            (0, R.jsx)(`li`, {
              children: I(
                `What is sent: your message, the conversation so far, and the profile, bag and preference details Adorn uses to tailor the reply. Photos only when you ask Adorn to look at one.`,
              ),
            }),
            (0, R.jsx)(`li`, {
              children: I(`Nothing is sent until you agree.`),
            }),
            (0, R.jsx)(`li`, {
              children: I(`You can withdraw your consent any time in Settings → Data & privacy.`),
            }),
          ],
        }),
        (0, R.jsxs)(`div`, {
          className: `adorn-sheet-actions`,
          children: [
            (0, R.jsx)(q, {
              onClick: () => {
                to(`success`), e();
              },
              children: I(`Agree and continue`),
            }),
            (0, R.jsx)(q, { variant: `ghost`, onClick: t, children: I(`Not now`) }),
          ],
        }),
      ],
    });
  }
  function __wipeLocal() {
    try {
      let e = [];
      for (let t = 0; t < localStorage.length; t++) {
        let n = localStorage.key(t);
        n && (n.indexOf(`adorn`) === 0 || n === `hasSeenOnboarding`) && e.push(n);
      }
      e.forEach((e) => localStorage.removeItem(e));
    } catch {}
    try {
      let e = [];
      for (let t = 0; t < sessionStorage.length; t++) {
        let n = sessionStorage.key(t);
        n && n.indexOf(`adorn`) === 0 && e.push(n);
      }
      e.forEach((e) => sessionStorage.removeItem(e));
    } catch {}
    try {
      window.google?.accounts?.id?.disableAutoSelect?.();
    } catch {}
  }
  async function __deleteRemote() {
    let e = __cfg().api || {};
    if (!e.baseUrl || !e.deleteAccount) return;
    let t = await fetch(e.baseUrl.replace(/\/$/, ``) + e.deleteAccount, {
      method: `DELETE`,
      credentials: `include`,
    });
    if (!t.ok) throw Error(`delete_failed`);
  }
  function __DeleteAccount({ onClose: e, onWipe: t }) {
    let [n, r] = (0, y.useState)(`ask`);
    return (0, R.jsx)(__Sheet, {
      label: I(`Delete account`),
      onClose: n === `done` ? () => location.reload() : n === `busy` ? () => {} : e,
      tone: `is-delete`,
      children:
        n === `done`
          ? (0, R.jsxs)(R.Fragment, {
              children: [
                (0, R.jsx)(`h2`, { children: I(`Your account has been deleted`) }),
                (0, R.jsx)(`p`, {
                  className: `adorn-sheet-lead`,
                  children: I(`All of your Adorn data is gone. Adorn will start fresh.`),
                }),
                (0, R.jsx)(`div`, {
                  className: `adorn-sheet-actions`,
                  children: (0, R.jsx)(q, {
                    onClick: () => {
                      __wipeLocal(), location.reload();
                    },
                    children: I(`Done`),
                  }),
                }),
              ],
            })
          : (0, R.jsxs)(R.Fragment, {
              children: [
                (0, R.jsx)(`h2`, { children: I(`Delete your account?`) }),
                (0, R.jsx)(`p`, {
                  className: `adorn-sheet-lead`,
                  children: I(
                    `This permanently deletes your Adorn account and all of its data. This can’t be undone.`,
                  ),
                }),
                (0, R.jsxs)(`ul`, {
                  className: `adorn-sheet-list`,
                  children: [
                    (0, R.jsx)(`li`, { children: I(`Your profile, photo and face scan results`) }),
                    (0, R.jsx)(`li`, { children: I(`Your bag, rituals, glow-up streak and credits`) }),
                    (0, R.jsx)(`li`, { children: I(`All chats, settings and your AI consent`) }),
                    (0, R.jsx)(`li`, { children: I(`The link to your Apple or Google sign-in`) }),
                  ],
                }),
                n === `error` &&
                  (0, R.jsx)(`p`, {
                    className: `adorn-sheet-error`,
                    role: `alert`,
                    children: I(`Your account couldn’t be deleted right now. Check your connection and try again.`),
                  }),
                (0, R.jsxs)(`div`, {
                  className: `adorn-sheet-actions`,
                  children: [
                    (0, R.jsx)(q, {
                      className: `adorn-danger`,
                      disabled: n === `busy`,
                      onClick: async () => {
                        r(`busy`);
                        try {
                          await __deleteRemote();
                        } catch {
                          r(`error`);
                          return;
                        }
                        t(), __wipeLocal(), to(`success`), r(`done`);
                      },
                      children: n === `busy` ? I(`Deleting…`) : I(`Delete account permanently`),
                    }),
                    (0, R.jsx)(q, {
                      variant: `ghost`,
                      disabled: n === `busy`,
                      onClick: e,
                      children: I(`Cancel`),
                    }),
                  ],
                }),
              ],
            }),
    });
  }
  function __PrivacyGroup() {
    let t = __useAiOk(),
      i = __cfg().legal || {};
    return (0, R.jsxs)(`section`, {
      className: `settings-group settings-data-privacy`,
      "aria-label": I(`Data & privacy`),
      children: [
        (0, R.jsx)(`h3`, { children: I(`Data & privacy`) }),
        (0, R.jsxs)(`details`, {
          className: `settings-privacy policy-item`,
          children: [
            (0, R.jsx)(`summary`, { children: I(`Privacy & data policy`) }),
            (0, R.jsx)(`p`, { className: `notice`, children: I(__AI_LINE) }),
            (0, R.jsx)(`p`, {
              className: `notice`,
              children: I(
                `What is sent: your message, the conversation so far, and the profile, bag and preference details Adorn uses to tailor the reply. Photos only when you ask Adorn to look at one.`,
              ),
            }),
            (0, R.jsx)(`p`, {
              className: `notice`,
              children: I(
                `Nothing is sent to Anthropic without your explicit consent. If you turn AI data sharing off, the assistant stays off until you agree again.`,
              ),
            }),
            (0, R.jsx)(`p`, {
              className: `notice`,
              children: I(
                `Your profile, bag, rituals, streak, chats and credits are stored on this device. “Delete account” removes all of it permanently.`,
              ),
            }),
            i.privacyPolicyUrl &&
              (0, R.jsx)(`p`, {
                className: `notice`,
                children: (0, R.jsx)(`a`, {
                  href: i.privacyPolicyUrl,
                  target: `_blank`,
                  rel: `noopener noreferrer`,
                  children: I(`Read the full privacy policy`),
                }),
              }),
          ],
        }),
        (0, R.jsxs)(`label`, {
          className: `settings-row`,
          children: [
            (0, R.jsxs)(`span`, {
              className: `settings-label`,
              children: [
                I(`AI data sharing`),
                (0, R.jsx)(`small`, {
                  children: t
                    ? I(`On. Your messages are sent to Anthropic (Claude API) to write replies.`)
                    : I(`Off. The assistant asks for your consent before anything is sent.`),
                }),
              ],
            }),
            (0, R.jsx)(`input`, {
              type: `checkbox`,
              checked: t,
              onChange: (e) => __aiSet(e.target.checked),
            }),
          ],
        }),
        (0, R.jsxs)(`div`, {
          className: `settings-row`,
          children: [
            (0, R.jsxs)(`span`, {
              className: `settings-label`,
              children: [
                I(`Delete account`),
                (0, R.jsx)(`small`, {
                  children: I(`Permanently deletes your account and all of its data.`),
                }),
              ],
            }),
            (0, R.jsx)(q, {
              variant: `ghost`,
              size: `sm`,
              className: `adorn-danger-text`,
              onClick: () => {
                to(`tap`), window.dispatchEvent(new CustomEvent(`adorn:delete-account`));
              },
              children: I(`Delete`),
            }),
          ],
        }),
      ],
    });
  }
'''
p("polish-comps", """  function __Policies() {""", POLISH_JS + """  function __Policies() {""")
