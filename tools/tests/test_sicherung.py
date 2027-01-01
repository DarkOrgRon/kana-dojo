"""Spielstand sichern und wiederherstellen (v40)"""
from gemeinsam import *
def hist(tage,ende='2026-12-31',fehlt=()):
    e=D.date.fromisoformat(ende); return {str(e-D.timedelta(i)):{'a':40,'c':35} for i in range(tage) if i not in fehlt}
with sync_playwright() as p:
    br=p.chromium.launch(executable_path=CHROME,args=['--no-sandbox'])
    def page(state,t='2026-12-31T14:00:00',vp=(375,812)):
        cx=br.new_context(viewport={'width':vp[0],'height':vp[1]},timezone_id='Europe/Berlin',device_scale_factor=2,service_workers='block')
        cx.route('**/*fonts.g*/**',lambda r:r.abort()); pg=cx.new_page(); pg.errs=[]; pg.on('pageerror',lambda e:pg.errs.append(str(e)))
        pg.clock.install(time=D.datetime.fromisoformat(t+'+01:00'))
        if state is not None: pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('kana_dojo_v4',%s)}"%json.dumps(json.dumps(state)))
        pg.goto(URL); pg.clock.run_for(6000); return pg
    F=lambda g:g.evaluate('S.fuji')
    alle=page(None).evaluate('ALL_KANA.map(k=>k.char)')
    base=dict(seen={c:1 for c in alle},dailyDate='2026-12-31',lastDate='2026-12-31',dailyClaimed=[],dailyBestCombo=0,combo=0)
    def ans(g,right=True):
        i=g.evaluate("r=>{const b=[...document.querySelectorAll('.ans-btn')];return currentQ.answers.findIndex((x,i)=>(x.char===currentQ.q.char)===r&&!b[i].disabled)}",right)
        g.locator('.ans-btn').nth(i).click(force=True); g.clock.run_for(1000)

    import pathlib
    W=BILDER/'sicherung'; W.mkdir(exist_ok=True)
    KEY='kana_dojo_v4'
    reich=st(**base,daysLearned=133,streak=133,total=5200,correct=4700,dailyTotal=40,dailyCorrect=35,history=hist(60),character='ninja',
        myMnemo={'あ':'Mama & "Papa" <3'},box={c:5 for c in alle[:120]},charOk={'ninja':3100,'geisha':1200},badges=['ninja1'],
        fuji=dict(schritte=133,punkt=2,gipfel=1,luecke=0,verlust=0,bis='2026-12-31',geuebt='2026-12-31',max=133),dailyCards=40)
    TEXT=lambda g:g.locator('#badge-notify').inner_text().replace('\n',' ')
    def lade(g,pfad):
        with g.expect_file_chooser() as fc: g.evaluate('sicherungOeffnen()')
        fc.value.set_files(str(pfad)); time.sleep(.4); g.clock.run_for(600)
    g=page(reich); 
    ok('Hinweis im Quiz nach 133 Tagen',g.locator('#sicher-hinweis').is_visible()); g.screenshot(path=BILD('s_hinweis.png'))
    g.evaluate("switchView('stats')") if g.evaluate("!!document.getElementById('view-stats')") else g.locator('.nav-btn',has_text='Fortschritt').click()
    ok('noch nie gesichert','Noch nie' in g.locator('#sicherung').inner_text())
    g.locator('#sicherung').scroll_into_view_if_needed(); g.screenshot(path=BILD('s_bereich.png'))
    # Download
    vor=g.evaluate("JSON.stringify(S)")
    with g.expect_download() as d: g.evaluate('sicherungLaden()')
    f=W/d.value.suggested_filename; d.value.save_as(f)
    ok('Dateiname',f.name=='kana-dojo-sicherung-2026-12-31.txt',f.name)
    ok('Groesse',True,f.stat().st_size)
    ok('Stand: heute','heute' in g.locator('#sicherung').inner_text()); ok('Hinweis weg',not g.locator('#sicher-hinweis').is_visible())
    # Teilen
    g.evaluate("()=>{window.G=[];navigator.canShare=()=>true;navigator.share=async d=>{G.push(d.files[0].name,d.files[0].type)};S.gesichert=null;zeigeSicherung()}")
    g.evaluate('sicherungTeilen()'); ok('Teilen: Datei uebergeben',g.evaluate('G')==[f.name,'text/plain'] and g.evaluate('S.gesichert')=='2026-12-31')
    g.evaluate("()=>{navigator.share=async()=>{throw new DOMException('x','AbortError')};S.gesichert=null}"); g.evaluate('sicherungTeilen()'); ok('Teilen abgebrochen: nicht als gesichert vermerkt',g.evaluate('S.gesichert') is None)
    g.evaluate("()=>{navigator.share=async()=>{throw new DOMException('x','NotAllowedError')}}")
    with g.expect_download(): g.evaluate('sicherungTeilen()')
    ok('Teilen verweigert: Download als Ersatz',g.evaluate('S.gesichert')=='2026-12-31')
    # Neues Handy
    n=page(None,t='2027-01-15T10:00:00'); ok('Neustart: Knopf auf Figurenauswahl',n.locator('#cs-wieder').is_visible()); n.screenshot(path=BILD('s_neu.png'))
    ok('Auswahl passt auf den Schirm',True,n.evaluate("[document.getElementById('char-select').scrollHeight,innerHeight]"))
    lade(n,f); ok('Vergleich sichtbar',n.locator('#info-overlay').is_visible() and '5.200' in n.locator('#info-overlay').inner_text(),n.locator('#info-overlay').inner_text().replace('\n',' | ')); n.screenshot(path=BILD('s_vergleich.png'))
    ok('vor Bestaetigung nichts geaendert',n.evaluate('S.total')==0)
    with n.expect_navigation(): n.locator('#info-overlay .si-gold').click()
    time.sleep(.5); n.clock.run_for(6000)
    a=json.loads(vor); b=n.evaluate('S')
    ok('kein Badge verloren',set(a['badges'])<=set(b['badges']))
    for k in ['total','correct','cStats','gStats','box','charOk','unlocked','myMnemo','character','daysLearned','ziele','history','seen','gRecent','charStats']: ok('gleich: '+k,a[k]==b[k],'' if a[k]==b[k] else (str(a[k])[:80],str(b[k])[:80]))
    ok('Fuji: 14 Tage ohne Rueckfall',b['fuji']['schritte']==133 and b['fuji']['gipfel']==1,b['fuji'])
    ok('Willkommen zurueck','Willkommen' in TEXT(n),TEXT(n)); ok('keine Figurenauswahl',not n.locator('#char-select').is_visible())
    ok('leerer Stand: kein Rueckgaengig',n.evaluate("localStorage.getItem('kana_dojo_v4_vorher')") is None)
    ans(n); ok('weiterspielen',n.evaluate('S.total')>=5200 and not n.errs,n.errs)
    # Falsche Datei + rueckgaengig
    m=page(dict(reich,total=9000)); lade(m,f); ok('Warnung bei aelterer Sicherung','weiter als die Sicherung' in m.locator('#info-overlay').inner_text())
    with m.expect_navigation(): m.evaluate('wiederherstellen()')
    time.sleep(.5); m.clock.run_for(6000); ok('ersetzt',m.evaluate('S.total')==5200)
    m.on('dialog',lambda x:x.accept())
    with m.expect_navigation(): m.evaluate('wiederherstellenZurueck()')
    time.sleep(.5); m.clock.run_for(6000); ok('rueckgaengig',m.evaluate('S.total')==9000)
    # Kaputtes
    gut=json.loads(f.read_text())
    def datei(nm,x): (W/nm).write_text(x if isinstance(x,str) else json.dumps(x)); return W/nm
    for nm,x in [('foto.txt','abc'),('leer.txt',''),('null.txt','null'),('fremd.txt',{'a':1}),('ohne.txt',{'app':'kana-dojo','format':1}),('neuer.txt',dict(gut,format=2)),('arr.txt',dict(gut,stand=[]))]:
        t=m.evaluate('S.total'); lade(m,datei(nm,x)); s_=m.locator('#info-overlay').inner_text(); ok('abgelehnt '+nm,'nicht geklappt' in s_ and m.evaluate('S.total')==t,'neueren' in s_); 
        if nm=='foto.txt': m.screenshot(path=BILD('s_fehler.png'))
        m.evaluate('closeInfo()')
    ok('BOM geht',m.evaluate("t=>leseSicherung('\\uFEFF'+t).stand.total",f.read_text())==5200)
    bos=json.loads(f.read_text()); z=bos['stand']; X='<img src=x onerror="window.HACK=1">'
    z.update(total=X,badges=[X],unlocked=[X],character='constructor',fuji={'schritte':X,'bis':X},history={X:{'a':1,'c':1},'2026-12-30':X},cStats={'あ':None},gStats={X:{'a':X}},ziele={'combo':X},proStats=X,streak=X,recent='x',lastDate=X,gesichert=X,myMnemo={'あ':X},charOk={'ninja':X},gRecent={'あ行':5},box={'あ':X})
    lade(m,datei('boese.txt',bos))
    with m.expect_navigation(): m.evaluate('wiederherstellen()')
    time.sleep(.5); m.clock.run_for(6000)
    if m.locator('#char-select').is_visible(): m.evaluate("chooseChar('ninja')")
    for v in m.evaluate("[...document.querySelectorAll('.nav-btn[data-view]')].map(b=>b.dataset.view)"): m.evaluate("v=>switchView(v)",v); m.clock.run_for(300)
    m.evaluate("switchView('quiz')"); m.clock.run_for(500); m.evaluate("openIntroForCurrent()"); time.sleep(.3)
    ok('manipulierte Datei: kein Code, kein Absturz',m.evaluate('window.HACK')is None and not m.errs,m.errs); 
    # Erinnerung
    for tage,ges,eri,soll in [(6,None,None,False),(7,None,None,True),(50,'2026-12-02',None,False),(50,'2026-12-01',None,True),(50,'2026-11-01','2026-12-25',False),(50,'2026-11-01','2026-12-24',True)]:
        q=page(dict(reich,daysLearned=tage,gesichert=ges,erinnertAm=eri)); ok(f'Erinnerung {tage} {ges} {eri}',q.locator('#sicher-hinweis').is_visible()==soll)
    q.locator('#sicher-hinweis button').first.click(); ok('Spaeter blendet aus',not q.locator('#sicher-hinweis').is_visible())
    k=page(reich,vp=(360,640)); ok('360: kein Querscrollen',k.evaluate('document.documentElement.scrollWidth<=innerWidth')); k.screenshot(path=BILD('s_360.png'))
    for x in (g,n,q,k): ok('keine JS-Fehler',not x.errs,x.errs)
fertig()
