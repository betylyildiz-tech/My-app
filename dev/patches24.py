# 24. tur — Krediler panelindeki uzun "kredi nasıl harcanır" metni oklu, tıklayınca açılan bir alana döner.
# patches.py içinden exec ile çalışır.
p("24-kredi-notu-katlanir", """                (0, R.jsx)(`p`, {
                  className: `credits-note`,
                  children: I(
                    `Live answers use 3 credits for a short message and up to 5 for a longer one; a quick hello or thanks uses 1. Sample replies are free. Each day your balance is topped back up to 12 if it is lower.`,
                  ),
                }),""", """                (0, R.jsxs)(`details`, {
                  className: `credits-fold`,
                  children: [
                    (0, R.jsx)(`summary`, { children: I(`How credits are used`) }),
                    (0, R.jsx)(`p`, {
                      className: `credits-note`,
                      children: I(
                        `Live answers use 3 credits for a short message and up to 5 for a longer one; a quick hello or thanks uses 1. Sample replies are free. Each day your balance is topped back up to 12 if it is lower.`,
                      ),
                    }),
                  ],
                }),""")
