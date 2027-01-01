#!/usr/bin/env bash
# index.html'i prototip + yamalardan yeniden üretir.
# Kullanım: dev/build.sh            (index.html'i yeniden yazar)
#           dev/build.sh --check    (yalnızca index.html güncel mi diye bakar)
set -euo pipefail
cd "$(dirname "$0")"

if [ ! -x tools/node_modules/.bin/esbuild ] || [ ! -x tools/node_modules/.bin/prettier ]; then
  npm i --silent --prefix tools prettier@3.3.3 esbuild@0.23.1
fi

python3 - <<'PY'
s = open("prototip.html", encoding="utf-8").read()
b = s.index("<body>"); a = s.index("<script>", b) + 8; e = s.rindex("</script>")
open("app.js", "w", encoding="utf-8").write(s[a:e])
PY
tools/node_modules/.bin/prettier --parser babel app.js > app.pretty.js
python3 patches.py app.pretty.js app.patched.js

CSS=additions.css,face.css,round4.css,round5.css,round6.css,round7.css,round8.css,round9.css,round10.css,round11.css,round12.css,round13.css,round15.css,round16.css,round17.css,round18a.css,round18b.css,round18c.css,round18d.css,round18e.css,round19f.css,round19g.css,round19h.css,round19i.css,round20j.css,round20k.css,round20l.css,round21m.css,round22n.css,round23.css,round24.css,round25.css,round26p.css,round26.css,round27.css,round27b.css,round28.css,round29.css,round29b.css,round30.css,round31.css,round32.css,round33.css,round34.css,round35.css,round38.css,round40.css,round41.css,round42.css,round46.css,round47.css,round48.css,round49.css,round50.css,round51.css,round53.css,round55.css,round56.css
if [ "${1:-}" = "--check" ]; then
  tmp=$(mktemp)
  python3 build.py prototip.html app.patched.js "$CSS" pwa-head.html "$tmp" >/dev/null
  if cmp -s "$tmp" ../index.html; then echo "index.html güncel"; rm -f "$tmp"; else echo "index.html GÜNCEL DEĞİL: dev/build.sh çalıştırın"; rm -f "$tmp"; exit 1; fi
else
  python3 build.py prototip.html app.patched.js "$CSS" pwa-head.html ../index.html
  echo "Not: yayına çıkmadan önce sw.js içindeki CACHE sürümünü bir artırın."
fi
