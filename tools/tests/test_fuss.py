"""Datenschutz, Impressum und Website-Link im Fortschritt (v42), im Quiz bewusst nicht"""
from gemeinsam import *
with sync_playwright() as p:
    br = p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
    for w in (360, 412):
        cx = br.new_context(viewport={'width': w, 'height': 760}, device_scale_factor=2, service_workers='block'); pg = cx.new_page()
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.add_init_script("localStorage.setItem('kana_dojo_v4',%s)" % json.dumps(json.dumps(st())))
        pg.goto(URL); time.sleep(5)
        for v in ('quiz', 'progress', 'badges', 'fuji', 'puzzle', 'fehler'):
            pg.evaluate("v=>switchView(v)", v); f = pg.locator('#fuss')
            if v == 'progress':
                f.scroll_into_view_if_needed(); ok(f'{w} Fortschritt: drei Links sichtbar', f.locator('a').count() == 3 and all(a.is_visible() for a in f.locator('a').all()))
                pg.screenshot(path=BILD(f'fuss_{v}_{w}.png'))
            else: ok(f'{w} {v}: keine Fusszeile', not f.is_visible())
            if v == 'quiz': pg.screenshot(path=BILD(f'fuss_{v}_{w}.png'))
            ok(f'{w} {v}: kein Querscrollen', pg.evaluate('document.documentElement.scrollWidth') <= w)
        pg.evaluate("switchView('progress')")
        z = pg.eval_on_selector_all('#fuss a', "l=>l.map(a=>[a.href,a.target,a.rel,a.getBoundingClientRect().height])")
        ok('Ziele auf inspired-by-japan.com, neuer Tab', all(h.startswith('https://inspired-by-japan.com/') and t == '_blank' and r == 'noopener' for h, t, r, _ in z), z)
        ok('gut antippbar', all(x[3] >= 38 for x in z))
        ok('keine JS-Fehler', not errs, errs)
fertig()
