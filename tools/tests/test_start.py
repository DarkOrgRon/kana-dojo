"""Schriften in der App und Start bei schlechtem Netz (v41). Laeuft MIT Service Worker, eigener Server mit Stoerungen."""
from gemeinsam import *
import re, unicodedata
from urllib.parse import urlsplit
from fontTools.ttLib import TTFont
sys.path.insert(0, str(REPO / 'tools'))
import schriften_bauen

# --- Schriftdateien
html = (REPO / 'index.html').read_text(encoding='utf-8'); sw = (REPO / 'sw.js').read_text(encoding='utf-8')
noto, zen = (set(TTFont(REPO / 'fonts' / f'{n}.woff2').getBestCmap()) for n in ('noto-serif-jp', 'zen-antique-soft'))
kana = {ord(c) for c in html if 0x3041 <= ord(c) <= 0x30FF}
schrift = {ord(c) for c in html if unicodedata.category(c)[0] in 'LN' or 0x3000 <= ord(c) <= 0x9FFF}
ok('jedes Zeichen der App in Noto Serif JP', not schrift - noto, ''.join(map(chr, sorted(schrift - noto))))
ok('Kana und Latein in Zen Antique Soft', not (kana | {ord(c) for c in 'ABCXYZabcxyzÄÖÜäöüß0123456789'}) - zen, ''.join(map(chr, sorted(kana - zen))))
ok('keine Google-Fonts-Adresse mehr', not re.search(r'fonts\.(googleapis|gstatic)', html + sw))
core = re.findall(r"'(\./[^']*)'", sw.split('const CORE')[1].split(';')[0])
ok('alle CORE-Dateien vorhanden', all((REPO / c).exists() for c in core) and sum('fonts/' in c for c in core) == 2, len(core))

# --- Server mit Stoerungen, betrifft nur die Seite selbst
N = dict(modus='ok', version='A'); ende = threading.Event()
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        pfad = urlsplit(self.path).path; m = N['modus']
        if m == 'aus': self.close_connection = True; self.connection.close(); return
        if pfad == '/neu.html' or pfad == '/andere.html': return self.seite(f'<title>{pfad}</title>'.encode())
        if pfad not in ('/', '/index.html'): return super().do_GET()
        if m == '500': return self.seite(b'<title>Fehlerseite</title>', 500)
        if m == 'umzug': self.send_response(301); self.send_header('Location', '/neu.html'); self.send_header('Cache-Control', 'no-store'); self.end_headers(); return
        if m == 'langsam': ende.wait(5)
        self.seite(html.replace('<title>', f'<title>{N["version"]} ', 1).encode(), haenger=m == 'haenger')
    def seite(self, b, code=200, haenger=False):
        self.send_response(code); self.send_header('Content-Type', 'text/html; charset=utf-8'); self.send_header('Content-Length', str(len(b))); self.send_header('Cache-Control', 'no-store'); self.end_headers()
        try:
            if haenger: self.wfile.write(b[:2000]); self.wfile.flush(); ende.wait(20)
            else: self.wfile.write(b)
        except OSError: pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=str(REPO))); srv.daemon_threads = True
threading.Thread(target=srv.serve_forever, daemon=True).start()
U = f'http://127.0.0.1:{srv.server_port}/'

with sync_playwright() as p:
    br = p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
    cx = br.new_context(viewport={'width': 375, 'height': 812}, device_scale_factor=2)
    hosts = set(); cx.on('request', lambda r: hosts.add(urlsplit(r.url).netloc))
    pg = cx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    def start(modus, version=None):
        """Oeffnet die App neu, liefert (Sekunden bis bedienbar, Titel)."""
        N['modus'] = modus; N['version'] = version or N['version']
        t = time.time(); pg.goto(U, wait_until='domcontentloaded'); pg.wait_for_function("document.readyState!=='loading'"); return round(time.time() - t, 2), pg.title()
    gespeichert = lambda: pg.evaluate("caches.match('./index.html').then(r=>r.text()).then(t=>t.match(/<title>(.*?)</)[1])")
    start('ok'); pg.evaluate('navigator.serviceWorker.ready'); pg.wait_for_function('navigator.serviceWorker.controller')
    z = pg.evaluate("""async()=>{const t='あ漢ABC';const l=[['400','Noto Serif JP'],['700','Noto Serif JP'],['400','Zen Antique Soft']];
        for(const [w,f] of l) await document.fonts.load(w+' 20px "'+f+'"',t); return [...document.fonts].map(f=>f.family+' '+f.status)}""")
    ok('beide Schriften geladen', len(z) == 2 and all('loaded' in x for x in z), z)
    s, t = start('ok', 'B'); ok('gutes Netz: neue Fassung sofort', t.startswith('B') and s < 2, (s, t))
    s, t = start('langsam', 'C'); ok('Netz braucht 5 s: gespeicherte Fassung unter 3 s', t.startswith('B') and s < 3, (s, t))
    time.sleep(4); ok('neue Fassung im Hintergrund abgelegt', gespeichert().startswith('C'), gespeichert())
    s, t = start('haenger', 'D'); ok('Netz haengt mitten in der Seite: unter 3 s', t.startswith('C') and s < 3, (s, t))
    s, t = start('500'); ok('Serverfehler: App startet trotzdem', t.startswith('C') and s < 3, (s, t)); ok('Fehlerseite nicht gespeichert', gespeichert().startswith('C'))
    s, t = start('aus'); ok('ohne Netz unter 3 s', t.startswith('C') and s < 3, (s, t))
    ok('Schrift auch ohne Netz', pg.evaluate("document.fonts.load('400 20px \"Noto Serif JP\"','あ').then(f=>f.length===1&&f[0].status==='loaded')"))
    time.sleep(5); pg.screenshot(path=BILD('start_offline.png'))
    N['modus'] = 'ok'; pg.goto(U + 'andere.html'); ok('andere Seite wird nicht zur Startseite', pg.title() == '/andere.html' and gespeichert().startswith('C'), gespeichert())
    s, t = start('umzug'); ok('Weiterleitung (Domain-Umzug) kommt durch', t == '/neu.html', (pg.url, t))
    ok('kein Aufruf an fremde Server', hosts == {urlsplit(U).netloc}, hosts)
    ok('keine JS-Fehler', not errs, errs)
    ende.set()
fertig()
