"""Verkleinert die zwei Schriften der App auf die wirklich benutzten Zeichen und legt sie als woff2 in fonts/ ab.
Aufruf im Repo: python3 tools/schriften_bauen.py
Noetig nach JEDEM neuen Wort, Kanji oder Sonderzeichen in index.html (test_start.py meldet fehlende Zeichen).
Braucht: pip install fonttools brotli. Die Originale (zusammen rund 20 MB) laedt das Skript von github.com/google/fonts
in den Ordner KANA_SCHRIFTEN (Standard: Temp-Ordner), sie gehoeren nicht ins Repo."""
import html, os, pathlib, re, tempfile, urllib.request
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

REPO = pathlib.Path(__file__).resolve().parents[1]
ZIEL = REPO / 'fonts'
QUELLE = pathlib.Path(os.environ.get('KANA_SCHRIFTEN') or pathlib.Path(tempfile.gettempdir()) / 'kana-schriften')
BASIS = 'https://raw.githubusercontent.com/google/fonts/main/ofl/'
SCHRIFTEN = {  # Zieldatei: (Ordner bei Google, Datei, Achse begrenzen)
    'noto-serif-jp': ('notoserifjp', 'NotoSerifJP%5Bwght%5D.ttf', {'wght': (400, 700)}),
    'zen-antique-soft': ('zenantiquesoft', 'ZenAntiqueSoft-Regular.ttf', None),
}

def zeichen():
    """Alle Zeichen aus index.html (auch als \\uXXXX oder &...; geschrieben) plus Latein und alle Kana."""
    t = (REPO / 'index.html').read_text(encoding='utf-8')
    t += html.unescape(t) + ''.join(chr(int(h, 16)) for h in re.findall(r'\\u([0-9a-fA-F]{4})', t) if not 0xD800 <= int(h, 16) < 0xE000)
    z = {ord(c) for c in t if ord(c) >= 32}
    for a, b in ((0x20, 0x7E), (0xA0, 0x17F), (0x2010, 0x2027), (0x3000, 0x303F), (0x3040, 0x30FF)):
        z |= set(range(a, b + 1))
    return z

def hole(ordner, datei):
    QUELLE.mkdir(parents=True, exist_ok=True)
    p = QUELLE / (ordner + '-' + datei.replace('%5B', '[').replace('%5D', ']'))
    if not p.exists():
        urllib.request.urlretrieve(BASIS + ordner + '/' + datei, p)
    return p

def bauen():
    ZIEL.mkdir(exist_ok=True)
    z = zeichen()
    for name, (ordner, datei, achse) in SCHRIFTEN.items():
        opt = subset.Options(); opt.flavor = 'woff2'; opt.notdef_outline = True
        f = TTFont(hole(ordner, datei), lazy=False)
        s = subset.Subsetter(opt); s.populate(unicodes=z); s.subset(f)   # erst verkleinern ...
        if achse: f = instancer.instantiateVariableFont(f, achse)          # ... dann die Achse begrenzen
        ziel = ZIEL / f'{name}.woff2'
        f.flavor = 'woff2'; f.save(ziel)
        (ZIEL / f'OFL-{name}.txt').write_bytes(hole(ordner, 'OFL.txt').read_bytes())
        print(f'{ziel.name}: {ziel.stat().st_size / 1024:.0f} KB, {len(f.getBestCmap())} Zeichen')

if __name__ == '__main__':
    bauen()
