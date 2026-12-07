# Altıncı tur: profil resmi cilt rengi yerine baş harf, profil fotoğrafı yükleme,
# Apple ve Google ile hesap oluşturma / oturum açma. patches.py içinden exec ile çalışır.

# ---------------------------------------------------------------- Profil resmi: baş harf ya da fotoğraf
p("avatar-initial", """  function El({ profile: e, size: t = 44 }) {
    let n = Rc(wc, e[`Skin tone`]),
      r = Rc(wc, e[`Second skin tone`]),
      i = Rc(Ec, e[`Hair color`]),
      a = n
        ? r
          ? `linear-gradient(115deg, ${n} 0 50%, ${r} 50% 100%)`
          : n
        : void 0;
    return (0, R.jsx)(`span`, {
      className: `profile-avatar ${a ? `` : `is-empty`}`,
      "aria-hidden": `true`,
      style: {
        width: t,
        height: t,
        ...(a ? { background: a } : {}),
        ...(i ? { boxShadow: `0 0 0 2px var(--card), 0 0 0 4px ${i}` } : {}),
      },
    });
  }""", """  function El({ profile: e, size: t = 44 }) {
    let { photo: n } = __useMe(),
      r = String(e?.Name ?? ``).trim(),
      i = r ? Array.from(r)[0].toLocaleUpperCase() : ``;
    return n
      ? (0, R.jsx)(`img`, {
          className: `profile-avatar has-photo`,
          src: n,
          alt: ``,
          referrerPolicy: `no-referrer`,
          draggable: !1,
          style: { width: t, height: t },
        })
      : (0, R.jsx)(`span`, {
          className: `profile-avatar ${i ? `has-initial` : `is-empty`}`,
          "aria-hidden": `true`,
          style: { width: t, height: t, fontSize: Math.round(t * 0.42) },
          children: i,
        });
  }""")

# ---------------------------------------------------------------- Profil düzenleyicinin başına hesap kartı
p("account-card", """      children: [
        (0, R.jsx)(`p`, {
          className: `dialog-description`,
          children: I(
            `Slide or tap to what fits you. Anything you leave empty stays unknown; Adorn never assumes it.`,
          ),
        }),""", """      children: [
        (0, R.jsx)(__AccountCard, { draft: e, onChange: t }),
        (0, R.jsx)(`p`, {
          className: `dialog-description`,
          children: I(
            `Slide or tap to what fits you. Anything you leave empty stays unknown; Adorn never assumes it.`,
          ),
        }),""")

ACCOUNT_JS = r'''  var __meL = new Set(),
    __scriptP = {},
    __APPLE_SVG = `<svg viewBox="0 0 384 512" aria-hidden="true"><path fill="currentColor" d="M318.7 268.7c-.2-36.7 16.4-64.4 50-84.8-18.8-26.9-47.2-41.7-84.7-44.6-35.5-2.8-74.3 20.7-88.5 20.7-15 0-49.4-19.7-76.4-19.7C63.3 141.2 4 184.8 4 273.5q0 39.3 14.4 81.2c12.8 36.7 59 126.7 107.2 125.2 25.2-.6 43-17.9 75.8-17.9 31.8 0 48.3 17.9 76.4 17.9 48.6-.7 90.4-82.5 102.6-119.3-65.2-30.7-61.7-90-61.7-91.9zm-56.6-164.2c27.3-32.4 24.8-61.9 24-72.5-24.1 1.4-52 16.4-67.9 34.9-17.5 19.8-27.8 44.3-25.6 71.9 26.1 2 49.9-11.4 69.5-34.3z"/></svg>`,
    __GOOGLE_SVG = `<svg viewBox="0 0 48 48" aria-hidden="true"><path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"/><path fill="#4285F4" d="M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"/><path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"/><path fill="#34A853" d="M24 48c6.48 0 11.93-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"/></svg>`;
  function __lsGet(e) {
    try {
      return localStorage.getItem(e);
    } catch (e) {
      return null;
    }
  }
  function __lsSet(e, t) {
    try {
      t == null ? localStorage.removeItem(e) : localStorage.setItem(e, t);
    } catch (e) {}
  }
  function __phSet(e) {
    __lsSet(`adorn:photo`, e || null), __meL.forEach((e) => e());
  }
  function __acGet() {
    try {
      return JSON.parse(__lsGet(`adorn:account`) || `null`);
    } catch (e) {
      return null;
    }
  }
  function __acSet(e) {
    __lsSet(`adorn:account`, e ? JSON.stringify(e) : null), __meL.forEach((e) => e());
  }
  function __useMe() {
    let [, e] = (0, y.useState)(0);
    return (
      (0, y.useEffect)(() => {
        let t = () => e((e) => e + 1);
        return __meL.add(t), () => __meL.delete(t);
      }, []),
      { photo: __lsGet(`adorn:photo`) || ``, account: __acGet() }
    );
  }
  function __authCfg() {
    return window.ADORN_AUTH || {};
  }
  function __loadScript(e) {
    return (
      __scriptP[e] ||
        (__scriptP[e] = new Promise((t, n) => {
          let r = document.createElement(`script`);
          (r.src = e),
            (r.async = !0),
            (r.onload = () => t()),
            (r.onerror = () => {
              delete __scriptP[e], n(Error(`load`));
            }),
            document.head.appendChild(r);
        })),
      __scriptP[e]
    );
  }
  var __GSI = `https://accounts.google.com/gsi/client`,
    __AJS = `https://appleid.cdn-apple.com/appleauth/static/jsapi/appleid/1/en_US/appleid.auth.js`;
  // Fotoğrafı ortadan kare kırp, 320 piksele küçült
  function __squarePhoto(e) {
    return new Promise((t, n) => {
      let r = URL.createObjectURL(e),
        i = new Image();
      (i.onload = () => {
        let e = Math.min(i.naturalWidth, i.naturalHeight),
          a = document.createElement(`canvas`);
        (a.width = a.height = 320),
          a.getContext(`2d`).drawImage(i, (i.naturalWidth - e) / 2, (i.naturalHeight - e) / 2, e, e, 0, 0, 320, 320),
          URL.revokeObjectURL(r),
          t(a.toDataURL(`image/jpeg`, 0.86));
      }),
        (i.onerror = () => {
          URL.revokeObjectURL(r), n(Error(`image`));
        }),
        (i.src = r);
    });
  }
  async function __googleSignIn() {
    let e = __authCfg().googleClientId;
    if (!e) throw Error(`config`);
    await __loadScript(__GSI);
    let t = await new Promise((t, n) => {
        window.google.accounts.oauth2
          .initTokenClient({
            client_id: e,
            scope: `openid email profile`,
            callback: (e) =>
              e.error ? n(Error(e.error === `access_denied` ? `cancel` : `google`)) : t(e.access_token),
            error_callback: (e) => n(Error(e?.type === `popup_closed` ? `cancel` : `google`)),
          })
          .requestAccessToken();
      }),
      n = await (
        await fetch(`https://www.googleapis.com/oauth2/v3/userinfo`, {
          headers: { Authorization: `Bearer ${t}` },
        })
      ).json();
    return {
      provider: `google`,
      id: n.sub || ``,
      name: n.given_name || n.name || ``,
      email: n.email || ``,
      picture: n.picture || ``,
    };
  }
  async function __appleSignIn() {
    let e = __authCfg();
    if (!e.appleClientId) throw Error(`config`);
    await __loadScript(__AJS),
      window.AppleID.auth.init({
        clientId: e.appleClientId,
        scope: `name email`,
        redirectURI: e.appleRedirectURI || location.origin + location.pathname,
        usePopup: !0,
      });
    let t;
    try {
      t = await window.AppleID.auth.signIn();
    } catch (e) {
      throw Error(/cancel|closed/.test(String(e?.error || ``)) ? `cancel` : `apple`);
    }
    let n = {};
    try {
      n = JSON.parse(atob(t.authorization.id_token.split(`.`)[1].replace(/-/g, `+`).replace(/_/g, `/`)));
    } catch (e) {}
    return {
      provider: `apple`,
      id: n.sub || ``,
      name: t.user?.name?.firstName || ``,
      email: t.user?.email || n.email || ``,
      picture: ``,
    };
  }
  function __AccountCard({ draft: e, onChange: t }) {
    let { photo: n, account: r } = __useMe(),
      i = (0, y.useRef)(null),
      [a, o] = (0, y.useState)(``),
      [s, c] = (0, y.useState)(``),
      l = String(e.Name ?? ``).trim();
    (0, y.useEffect)(() => {
      let e = __authCfg();
      e.googleClientId && __loadScript(__GSI).catch(() => {}),
        e.appleClientId && __loadScript(__AJS).catch(() => {});
    }, []);
    let u = async (e) => {
        let t = e.target.files?.[0];
        if (((e.target.value = ``), !t)) return;
        c(``);
        try {
          __phSet(await __squarePhoto(t)), to(`success`);
        } catch (e) {
          c(I(`This photo couldn’t be opened.`));
        }
      },
      d = async (n) => {
        c(``), o(n);
        try {
          let r = n === `google` ? await __googleSignIn() : await __appleSignIn();
          __acSet(r),
            r.picture && !__lsGet(`adorn:photo`) && __phSet(r.picture),
            r.name && !l && t({ ...e, Name: r.name.split(` `)[0] }),
            to(`success`);
        } catch (e) {
          e?.message === `cancel` ||
            c(
              e?.message === `config`
                ? I(`Sign-in isn’t switched on yet. It will open soon.`)
                : I(`Sign-in didn’t work. Please try again.`),
            );
        } finally {
          o(``);
        }
      },
      f = (e, t, n) =>
        (0, R.jsxs)(`button`, {
          type: `button`,
          className: `auth-btn auth-${e}`,
          disabled: !!a,
          "aria-busy": a === e,
          onClick: () => d(e),
          children: [
            (0, R.jsx)(`span`, { className: `auth-logo`, dangerouslySetInnerHTML: { __html: t } }),
            (0, R.jsx)(`span`, { children: n }),
          ],
        });
    return (0, R.jsxs)(`section`, {
      className: `account-card`,
      children: [
        (0, R.jsxs)(`div`, {
          className: `account-top`,
          children: [
            (0, R.jsxs)(`button`, {
              type: `button`,
              className: `account-avatar`,
              "aria-label": n ? I(`Change photo`) : I(`Add photo`),
              onClick: () => i.current?.click(),
              children: [
                (0, R.jsx)(El, { profile: { Name: l }, size: 76 }),
                (0, R.jsx)(`span`, {
                  className: `account-avatar-badge`,
                  children: (0, R.jsx)(yc, { name: `camera` }),
                }),
              ],
            }),
            (0, R.jsxs)(`div`, {
              className: `account-id`,
              children: [
                (0, R.jsx)(`strong`, { children: l || I(`Your profile`) }),
                (0, R.jsx)(`small`, {
                  children: r
                    ? [I(`Signed in with {p}`, { p: r.provider === `apple` ? `Apple` : `Google` }), r.email]
                        .filter(Boolean)
                        .join(` · `)
                    : I(`Not signed in`),
                }),
                (0, R.jsxs)(`span`, {
                  className: `account-photo-actions`,
                  children: [
                    (0, R.jsx)(`button`, {
                      type: `button`,
                      onClick: () => i.current?.click(),
                      children: n ? I(`Change photo`) : I(`Add photo`),
                    }),
                    n &&
                      (0, R.jsx)(`button`, {
                        type: `button`,
                        onClick: () => __phSet(null),
                        children: I(`Remove photo`),
                      }),
                  ],
                }),
              ],
            }),
          ],
        }),
        r
          ? (0, R.jsx)(`button`, {
              type: `button`,
              className: `account-signout`,
              onClick: () => __acSet(null),
              children: I(`Sign out`),
            })
          : (0, R.jsxs)(`div`, {
              className: `account-auth`,
              children: [
                (0, R.jsx)(`p`, { children: I(`Sign in to create your Adorn account.`) }),
                f(`apple`, __APPLE_SVG, I(`Continue with Apple`)),
                f(`google`, __GOOGLE_SVG, I(`Continue with Google`)),
              ],
            }),
        s && (0, R.jsx)(`p`, { className: `account-msg`, role: `status`, children: s }),
        (0, R.jsx)(`input`, {
          ref: i,
          type: `file`,
          accept: `image/*`,
          hidden: !0,
          onChange: u,
        }),
      ],
    });
  }
'''
p("account-comps", """  function __GlowCard(""", ACCOUNT_JS + """  function __GlowCard(""")
