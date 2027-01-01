"""Alle Browser-Tests der App. Aufruf im Repo: python3 tools/tests/alle.py
Braucht Python mit Playwright (pip install playwright fonttools brotli pillow) und Chrome oder Chromium.
Optional: KANA_CHROME = Pfad zum Browser, KANA_BILDER = Ordner fuer die Screenshots."""
import pathlib, re, shutil, subprocess, sys, tempfile
hier = pathlib.Path(__file__).resolve().parent
fehler = []
html = (hier.parents[1] / 'index.html').read_text(encoding='utf-8')
if shutil.which('node'):
    with tempfile.TemporaryDirectory() as d:
        for i, js in enumerate(re.findall(r'<script>(.*?)</script>', html, re.S)):
            p = pathlib.Path(d) / f'{i}.js'; p.write_text(js, encoding='utf-8')
            if subprocess.run(['node', '--check', str(p)]).returncode: fehler.append(f'Syntax Skript {i}')
else:
    print('node fehlt, Syntax-Check uebersprungen')
for t in sorted(hier.glob('test_*.py')):
    print('==', t.name)
    if subprocess.run([sys.executable, str(t)]).returncode: fehler.append(t.name)
print('ALLES OK' if not fehler else 'FEHLER in: ' + ', '.join(fehler))
sys.exit(bool(fehler))
