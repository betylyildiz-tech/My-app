#!/usr/bin/env bash
# Uygulama paketine girecek web dosyalarını www/ içine kopyalar ve yayın ayarını yazar.
set -euo pipefail
cd "$(dirname "$0")"
rm -rf www && mkdir -p www
cp -r ../index.html ../config.js ../manifest.webmanifest ../privacy.html ../terms.html ../icons ../l10n www/
# Yayın modu: demo reklam, anahtar alanı ve bağlanmamış giriş / ödeme düğmeleri görünmez.
# (Servis çalışanı sw.js bilerek kopyalanmaz: dosyalar zaten paketin içindedir.)
python3 - <<'P'
s = open("www/config.js", encoding="utf-8").read()
for a, b in [("env: 'demo'", "env: 'production'"), ("deviceApiKey: true", "deviceApiKey: false")]:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open("www/config.js", "w", encoding="utf-8").write(s)
P
echo "www/ hazır (yayın modu)"
