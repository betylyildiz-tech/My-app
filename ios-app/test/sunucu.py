#!/usr/bin/env python3
"""Simülatördeki gerçek Safari'de ana akışları dener (safaridriver gerekmez).

Kullanım: sunucu.py <kapı> <cihaz UDID | yerel> <çıktı klasörü>
Sayfaya oto.js eklenir; oto.js adımları uygular, sonucu buraya gönderir, ekran görüntüsünü simctl alır.
"""
import http.server, json, os, subprocess, sys, threading, time

KAPI, UDID, CIKTI = int(sys.argv[1]), sys.argv[2], os.path.abspath(sys.argv[3])
KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
ETIKET = sys.argv[4] if len(sys.argv) > 4 else 'x'
os.makedirs(CIKTI, exist_ok=True)
durum = {'kotu': 0, 'iyi': 0, 'bitti': False}



def cek(ad):
    try:
        subprocess.run(['xcrun', 'simctl', 'io', UDID, 'screenshot', f'{CIKTI}/{ETIKET}-{ad}.png'], capture_output=True, timeout=120)
    except subprocess.TimeoutExpired:
        print('görüntü alınamadı:', ETIKET, ad, flush=True)


class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=KOK, **k)

    def log_message(self, *a):
        pass

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()

    def do_GET(self):
        if self.path.split('?')[0] == '/deneme.html':
            s = open(os.path.join(KOK, 'index.html'), encoding='utf-8').read()
            s = s.replace('<head>', '<head><script src="ios-app/test/oto.js"></script>', 1).encode()
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(s)))
            self.end_headers()
            self.wfile.write(s)
        elif self.path == '/sw.js':
            self.send_error(404)
        else:
            super().do_GET()

    def do_POST(self):
        v = json.loads(self.rfile.read(int(self.headers.get('Content-Length', 0))) or '{}')
        if self.path == '/ekran' and UDID != 'yerel':
            cek(v['ad'])
        elif self.path == '/sonuc':
            durum['iyi' if v['iyi'] else 'kotu'] += 1
            print('✓' if v['iyi'] else '✗', ETIKET, v['ad'], v.get('not', ''), flush=True)
        elif self.path == '/bitti':
            durum['bitti'] = True
        self.send_response(204)
        self.end_headers()


srv = http.server.ThreadingHTTPServer(('127.0.0.1', KAPI), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()
if UDID != 'yerel':
    for i in range(2):  # kredi taşının çizilme biçimleri (karşılaştırma)
        subprocess.run(['xcrun', 'simctl', 'openurl', UDID, f'http://localhost:{KAPI}/ios-app/test/tas.html?{i}'], timeout=180)
        time.sleep(15)
        cek(f'tas-{i}')
    subprocess.run(['xcrun', 'simctl', 'openurl', UDID, f'http://localhost:{KAPI}/deneme.html'], timeout=180)
son = time.time() + 600
while time.time() < son and not durum['bitti']:
    time.sleep(1)
if not durum['bitti']:
    print('✗', ETIKET, 'deneme 10 dakikada bitmedi', flush=True)
    if UDID != 'yerel':
        cek('takildi')
print(f"{ETIKET}: {durum['iyi']} geçti, {durum['kotu']} kaldı", flush=True)
sys.exit(0 if durum['bitti'] and not durum['kotu'] and durum['iyi'] else 1)
