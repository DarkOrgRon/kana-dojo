"""Gemeinsame Helfer der Browser-Tests. Aufruf siehe alle.py."""
import functools, http.server, json, os, pathlib, sys, tempfile, threading, time
import datetime as D
from playwright.sync_api import sync_playwright

REPO = pathlib.Path(__file__).resolve().parents[2]
BILDER = pathlib.Path(os.environ.get('KANA_BILDER') or tempfile.mkdtemp(prefix='kana-tests-'))
BILDER.mkdir(parents=True, exist_ok=True)
BILD = lambda name: str(BILDER / name)
# Vorhandenes Chrome nutzen, sonst das von Playwright installierte Chromium
CHROME = os.environ.get('KANA_CHROME') or next((p for p in ('/usr/bin/google-chrome', '/usr/bin/chromium') if os.path.exists(p)), None)

class _Leise(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
_server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(_Leise, directory=str(REPO)))
threading.Thread(target=_server.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{_server.server_port}/index.html'

res = []
def ok(n, c, x=''):
    res.append(bool(c)); print('OK ' if c else 'FEHLER', n, x)
def fertig():
    print(sum(res), '/', len(res), '| Bilder:', BILDER)
    sys.exit(0 if res and all(res) else 1)

# Kuenstlicher Spielstand (Stand 31.12.2026), Felder per Parameter ueberschreiben
def st(**k):
    b=dict(total=300,correct=250,streak=5,lastDate='2026-12-30',combo=8,bestCombo=40,unlocked=['あ行','か行'],character='ninja',dailyTotal=40,dailyCorrect=35,dailyDate='2026-12-30',dailyBestCombo=12,dailyClaimed=['dqCombo','dq20ok','dq30'],daysLearned=20,seen={c:1 for c in 'あいうえおかきくけこさしすせそ'},box={'あ':3},sound=False,cStats={'あ':{'a':5,'c':4}},charStats={'ninja':300},charOk={'ninja':250},history={'2026-12-30':{'a':40,'c':35}}); b.update(k); return b
