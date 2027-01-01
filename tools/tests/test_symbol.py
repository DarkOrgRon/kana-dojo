"""Android-Symbol (v43): eigenes maskable-Icon, Inhalt im sicheren Kreis, Groessen stimmen"""
from gemeinsam import *
from PIL import Image
m = json.loads((REPO / 'manifest.json').read_text(encoding='utf-8'))
ok('any und maskable getrennt', sorted((i['purpose'], i['sizes']) for i in m['icons']) == [(p, s) for p in ('any', 'maskable') for s in ('192x192', '512x512')])
for i in m['icons']:
    b = Image.open(REPO / i['src']).convert('RGB'); g = b.width
    ok(i['src'] + ' Groesse', i['sizes'] == f'{g}x{b.height}')
    if i['purpose'] == 'maskable':
        grund = b.getpixel((0, 0)); c = (g - 1) / 2; px = b.load()
        r = max(((x - c) ** 2 + (y - c) ** 2) ** .5 for x in range(g) for y in range(g) if max(abs(p - q) for p, q in zip(px[x, y], grund)) > 40)
        ok(i['src'] + ' im sicheren Kreis (40 %)', r <= .4 * g, round(r / g, 3))
        ok(i['src'] + ' ohne Transparenz am Rand', Image.open(REPO / i['src']).convert('RGBA').getpixel((0, 0))[3] == 255)
fertig()
