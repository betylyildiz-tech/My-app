# 45. tur: hitabı uygulama kendisi belirler. Profildeki "Güzellik / Yakışıklı / Sadece adım" seçimi (43. tur) kalkar.
# Adorn, profildeki ilk addan cinsiyeti tahmin eder (yaygın Türkçe ve uluslararası adlar listesi); listede olmayan
# ya da her iki cinsiyette kullanılan adlarda (Deniz, Umut değil Ümit, Evren, Alex, Sam…) yalnızca adla seslenir.
# Hitap sürpriz anlarda gelir: ikinci girişte "Hoş geldin, güzellik", sonraki girişlerin yaklaşık beşte birinde
# selamlamada ve kapanış cevaplarında ara sıra.
# Geri almak için patches.py'deki patches45 exec satırı çıkarılıp yeniden derlenir.

# --- profildeki hitap seçimi kalkar
p("r45-prof", """        // 43: sıcak hitap (isteğe bağlı; seçilmezse yalnızca ad). Hitap sözcüğü çevrilmemiş dilde gizli.
        __addrOk() &&
          (0, R.jsxs)(`div`, {
            className: `profile-address`,
            children: [
              (0, R.jsx)(__Sub, { children: I(`A warm word now and then`) }),
              (0, R.jsx)(Cl, {
                label: I(`A warm word now and then`),
                options: [`Beautiful`, `Handsome`, `Just my name`],
                value: e.Address ?? ``,
                onPick: s(`Address`),
              }),
            ],
          }),
""", "")

# --- hitap addan; ziyaret sayacı ve sürpriz anı
p("r45-word", """  function __addrWord(e) {
    let a = String(e?.Address ?? ``),
      w = a === `Beautiful` ? `beautiful` : a === `Handsome` ? `handsome` : ``;""", """  // 45: ilk addan tahmini cinsiyet; emin olunmayan adda boş (yalnızca ad kullanılır)
  var __NAMES_F = new Set(
      `ayse fatma zeynep elif emine hatice merve busra esra ozlem sevgi selin ceren gizem derya asli aslihan aselya ebru ece ecem eda ela elcin elvan emel esin eylul fadime feride filiz gamze gul gulsen gulsum hande hacer havva hilal ipek irem kubra leyla meltem melek melike meryem mine nazli neslihan nur nurcan nursel ozge pinar rabia reyhan seda sedef selma sema semra serap sevda sibel songul sude sule tugba tulay tuba yasemin yeliz yesim zehra zuhal beyza berna betul burcu buket cansu damla defne didem dilara dilek duygu dilan esma gonca gulay hulya kader lale mehtap melis nil nilay nihan oya pelin sena serpil seyma simge sinem tuana yaren yagmur zerrin nisa azra ecrin asya miray nehir eslem duru beren hira elifnaz ayla aylin aysun banu birsen cigdem dicle ezgi fulya gulizar hanife iclal jale kevser lamia mujgan nesrin nermin perihan saadet sevim sermin tulin ulku vildan yonca zeliha anna maria mary emma olivia sophia sophie isabella mia emily ella grace chloe lily lucy laura sarah sara julia elena anastasia natalia olga tatiana irina svetlana ana ines lucia carmen sofia valentina giulia francesca chiara alessia martina camille lea manon amelie hannah lena lisa katharina sofie ingrid astrid elsa freja saga maja aino emilia yuki sakura yui aiko mei fatima aisha mariam noor layla amira yasmin salma jessica jennifer ashley amanda nicole rachel rebecca megan zoe ava charlotte amelia harper evelyn abigail scarlett victoria natasha monica claudia isabel beatriz mariana gabriela larissa juliana fernanda patricia daniela paula marta helena eva nina alina daria polina ksenia yulia ekaterina`.split(` `),
    ),
    __NAMES_M = new Set(
      `mehmet mustafa ahmet ali huseyin hasan ibrahim ismail osman yusuf murat omer ramazan halil suleyman abdullah mahmut recep salih fatih kadir emre hakan burak serkan cem can mert kerem baris tolga tuncay volkan oguz onur ozan selim serdar sinan tarik ugur yasin yunus berk berkay eren efe emir enes furkan kaan kemal levent metin necati orhan riza sedat taner tamer tayfun yigit alp arda batuhan bora cagri erkan ersin erdem gokhan gorkem ilker koray mesut nihat oktay ozgur sami sefa semih sercan tugay yavuz zafer doruk aras alparslan bulent cengiz cihan erol ferhat gurkan hayri ilhan kenan mithat nevzat okan polat rasim sabri tahsin turgut vedat yilmaz john james michael david robert william thomas daniel matthew joseph christopher andrew joshua ryan jacob ethan noah liam lucas mason logan oliver jack harry george charlie leo max paul peter mark luke adam ben benjamin samuel henry lars erik anders johan nils mikko matti pierre louis hugo antoine marco luca giuseppe francesco alessandro lorenzo matteo carlos jose juan miguel pablo diego javier antonio joao pedro rafael ivan dmitri sergei alexei mikhail andrei vladimir hiroshi takeshi kenji haruto mohammed muhammad ahmed omar khalid hassan youssef karim tariq hamza`.split(` `),
    );
  function __nameGender(e) {
    let n = String(e ?? ``)
      .trim()
      .split(/\\s+/)[0]
      .toLocaleLowerCase(`tr`)
      .replace(/ı/g, `i`)
      .normalize(`NFD`)
      .replace(/[\\u0300-\\u036f]/g, ``);
    return __NAMES_F.has(n) ? `f` : __NAMES_M.has(n) ? `m` : ``;
  }
  // 45: giriş sayacı (oturum başına bir kez) ve bu açılışın sürpriz anı olup olmadığı
  var __visits = (() => {
      try {
        let n = +localStorage.getItem(`adorn:visits`) || 0;
        sessionStorage.getItem(`adorn:visit-counted`) ||
          ((n += 1), localStorage.setItem(`adorn:visits`, String(n)), sessionStorage.setItem(`adorn:visit-counted`, `1`));
        return n;
      } catch {
        return 1;
      }
    })(),
    __surprise = __visits === 2 || (__visits > 2 && Math.random() < 0.2);
  function __addrWord(e) {
    let g = __nameGender(e?.Name),
      w = g === `f` ? `beautiful` : g === `m` ? `handsome` : ``;""")

p("r45-greetwho", """  function __greetWho(e, n) {
    let w = __addrWord(e);
    if (!w) return n;
    let d = Math.floor((Date.now() - new Date().getTimezoneOffset() * 6e4) / 864e5);
    return d % 2 || !n ? w : n;
  }""", """  // 45: ana sayfa selamlaması: sürpriz anında hitap, diğer zamanlarda ad
  function __greetWho(e, n) {
    let w = __addrWord(e);
    return __surprise && w ? w : n;
  }
  // 45: ikinci girişte "Hoş geldin, güzellik"
  function __greetWelcome(e) {
    return __visits === 2 && !!__addrWord(e);
  }""")

p("r45-greet", """                                  ? __greetBr(I(`{greeting}, {name}`, { greeting: L(Ve), name: __greetWho(St, wt) }), __greetWho(St, wt))""", """                                  ? __greetBr(
                                      I(__greetWelcome(St) ? `Welcome back, {name}` : `{greeting}, {name}`, {
                                        greeting: L(Ve),
                                        name: __greetWho(St, wt),
                                      }),
                                      __greetWho(St, wt),
                                    )""")

# --- kapanış cevabında hitap yalnızca sürpriz anlarında; ad ise ara sıra
p("r45-who", """    let s = w && n ? (r < 0.65 ? w : n) : w || n;""", """    let s = w && __surprise ? w : n;""")
