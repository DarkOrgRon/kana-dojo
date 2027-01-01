"""Android-Symbol (maskable) aus icon-512.png bauen: gleiches Zeichen und roter Strich, ohne den eckigen Rahmen, weil Android
den Rand rund abschneidet. Alles Wichtige liegt im sicheren Kreis (Radius 40 %, W3C Web App Manifest).
Aufruf im Repo: python3 tools/symbol_bauen.py  (braucht Pillow)"""
import pathlib
from PIL import Image, ImageDraw
REPO = pathlib.Path(__file__).resolve().parents[1]
GRUND, GOLD, ROT = (10, 10, 20), (232, 200, 122), (192, 57, 43)
V = 4              # intern vierfach gross zeichnen, dann verkleinern
S = 1.15           # Vergroesserung gegenueber dem alten Symbol
ABSTAND = 40       # Zeichen bis Strich, alt 61

def bauen(groesse=512):
    alt = Image.open(REPO / 'icon-512.png').convert('RGB')
    x0, y0, x1, y1 = 140, 96, 374, 330                                   # Ausschnitt mit dem Zeichen
    m = alt.crop((x0, y0, x1, y1)).convert('L').resize((round((x1 - x0) * S * V), round((y1 - y0) * S * V)), Image.LANCZOS)
    m = m.point(lambda p: max(0, min(255, (p - 75) * 4)))                # Kanten nach dem Vergroessern schaerfen
    b = m.point(lambda p: 255 if p > 127 else 0).getbbox(); m = m.crop(b)
    w, h = m.size; strich_b, strich_h = round(143 * S * V), round(16 * S * V); gesamt = h + round(ABSTAND * S * V) + strich_h
    bild = Image.new('RGB', (512 * V, 512 * V), GRUND); mitte = 256 * V; oben = mitte - gesamt // 2
    bild.paste(Image.new('RGB', m.size, GOLD), (mitte - w // 2, oben), m)
    y = oben + gesamt - strich_h
    ImageDraw.Draw(bild).rectangle((mitte - strich_b // 2, y, mitte + strich_b // 2, y + strich_h - 1), fill=ROT)
    return bild.resize((groesse, groesse), Image.LANCZOS)

if __name__ == '__main__':
    for g in (192, 512):
        bauen(g).save(REPO / f'icon-maskable-{g}.png', optimize=True); print(f'icon-maskable-{g}.png')
