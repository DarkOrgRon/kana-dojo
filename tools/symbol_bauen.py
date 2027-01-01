"""App-Symbole bauen: das Pinselzeichen vom Startbildschirm (Ronny, 01.01.2027) in Gold auf dunklem Grund.
Liest den Pfad aus index.html (#start-do), damit Symbol und Startbildschirm gleich bleiben.
icon-maskable-*: fuer Android, alles im sicheren Kreis (Radius 40 %, W3C Web App Manifest). icon-*: etwas groesser, fuer Browser und iPhone.
Aufruf im Repo: python3 tools/symbol_bauen.py  (braucht Pillow, Playwright und Chrome)"""
import io, os, pathlib, re
from PIL import Image
from playwright.sync_api import sync_playwright
REPO = pathlib.Path(__file__).resolve().parents[1]
CHROME = os.environ.get('KANA_CHROME') or next((p for p in ('/usr/bin/google-chrome', '/usr/bin/chromium') if os.path.exists(p)), None)
GRUND, GOLD = '#0a0a14', '#e8c87a'
RADIUS = {'icon-maskable': .36, 'icon': .42}     # weitester Punkt des Zeichens, Anteil der Breite

html = (REPO / 'index.html').read_text(encoding='utf-8')
pfad = re.search(r'mask="url\(#start-maske\)" fill="[^"]+" d="([^"]+)"', html).group(1)
with sync_playwright() as p:
    pg = p.chromium.launch(executable_path=CHROME, args=['--no-sandbox']).new_page(viewport={'width': 2048, 'height': 2048})
    for name, anteil in RADIUS.items():
        pg.set_content(f'<body style="margin:0;background:{GRUND}"><svg width="2048" height="2048" viewBox="0 0 512 512"><g><path fill="{GOLD}" d="{pfad}"/></g></svg>')
        # Mitte des Zeichens in die Bildmitte, dann so weit vergroessern, dass der weiteste Punkt auf dem Zielradius liegt
        pg.evaluate('''ziel=>{const e=document.querySelector('path'),b=e.getBBox(),cx=b.x+b.width/2,cy=b.y+b.height/2,n=e.getTotalLength();let r=0;
            for(let i=0;i<=4000;i++){const q=e.getPointAtLength(n*i/4000);r=Math.max(r,Math.hypot(q.x-cx,q.y-cy))}
            e.parentNode.setAttribute('transform',`translate(256 256) scale(${ziel/r}) translate(${-cx} ${-cy})`)}''', anteil * 512)
        bild = Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
        for g in (192, 512):
            bild.resize((g, g), Image.LANCZOS).save(REPO / f'{name}-{g}.png', optimize=True); print(f'{name}-{g}.png')
