"""Fuji-Aufstieg (v39)"""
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
    P=[0,40,85,145,152,170,184,201,231,239,270,310,358,378]
    g=page(st(**base,daysLearned=133,streak=133,dailyTotal=40,dailyCorrect=35,history=hist(60)))
    f=F(g); ok('Hochrechnung 133 Tage',f['schritte']==133 and f['punkt']==2 and f['gipfel']==0,f); ok('Wegpunkte',g.evaluate('FUJI_PUNKTE.map(p=>p.schritt)')==P)
    g.locator('[data-view=fuji]').click(); time.sleep(.3); z=g.locator('#view-fuji').inner_text(); ok('1.330 m, noch 12 Tage, kein Datum','1.330 m' in z and 'noch 12 Tage' in z and '20' not in z.replace('2.0',''),z.replace('\n',' | ')[:230]); g.screenshot(path=BILD('n1.png'),full_page=True)
    g.reload(); g.clock.run_for(6000); ok('Neustart zaehlt nicht doppelt',F(g)['schritte']==133)
    # Uebernahme v38
    b=st(**base,dailyTotal=0,dailyCorrect=0,dailyCards=0,dailyCombo=0,ziele={'combo':10,'ok':20,'fragen':3})
    alt=lambda **k:dict(schritte=112,station=1,luecke=0,verlust=0,bis='2026-12-30',geuebt='2026-12-30',max=112)|k
    b['fuji']=alt(); g=page(b); f=F(g); ok('v38 -> v39: Schritte bleiben',f['schritte']==112 and f['punkt']==2 and f['geuebt']=='2026-12-30' and 'station' not in f,f)
    b['fuji']=alt(geuebt='2026-12-31',schritte=113); b['dailyCards']=40; g=page(b); ok('v38 heute schon geuebt: kein zweiter Schritt',F(g)['schritte']==113); b['dailyCards']=0
    b['fuji']=alt(schritte=90,luecke=0); g=page(b,t='2027-01-03T09:00:00'); ok('v38 mit Pause 3 Tage: 90 -> Schrein 85 haelt',F(g)['schritte']==85,F(g))
    # Regeln gegen Gegenrechnung ueber mehrere Aufstiege
    import random; random.seed(7)
    muster=[random.random()<.95 for _ in range(4000)]; s=q=l=gi=0
    for u in muster:
        if u:
            if s>=378: s=0;q=0
            s+=1;l=0;q=max(q,max(i for i in range(14) if s>=P[i])); gi+=s==378
        else: l+=1;s=max(P[q],s-l)
    r=g.evaluate("m=>{const f={schritte:0,punkt:0,gipfel:0,luecke:0,verlust:0};m.forEach(u=>u?fujiHoch(f):fujiZurueck(f));return[f.schritte,f.punkt,f.gipfel]}",muster); ok('4.000 Zufallstage = Gegenrechnung',r==[s,q,gi] and gi>1,r)
    r=g.evaluate("()=>{const f={schritte:0,punkt:0,gipfel:0,luecke:0,verlust:0};let n=0;while(f.gipfel<7){fujiHoch(f);n++}for(let i=0;i<99;i++)fujiZurueck(f);return[n,f.schritte,f.gipfel]}"); ok('7 Siegel nach 2.646 Tagen, Gipfel haelt',r==[2646,378,7],r)
    r=g.evaluate("()=>{const f={schritte:39,punkt:0,gipfel:0,luecke:0,verlust:0};for(let i=0;i<30;i++)fujiZurueck(f);return[f.schritte,f.verlust]}"); ok('vor dem Teehaus Rueckfall bis 0',r==[0,39],r)
    # Live
    neu=lambda **k:dict(schritte=144,punkt=2,gipfel=0,luecke=0,verlust=0,bis='2026-12-30',geuebt='2026-12-30',max=144)|k
    T=lambda g:g.locator('#badge-notify').inner_text().replace('\n',' ')
    b['fuji']=neu(); g=page(b); g.evaluate("switchView('fuji')"); ok('Tag 144: Anmarschbild','Meer' in g.locator('#fuji-bild svg').get_attribute('aria-label')); g.evaluate("switchView('quiz');toggleProMode()"); ans(g);ans(g); ok('2 von 3: kein Schritt',F(g)['schritte']==144); ans(g,False)
    ok('Startpunkt im Profimodus mit eigenem Ziel',F(g)['schritte']==145 and F(g)['punkt']==3 and 'Startpunkt erreicht' in T(g),T(g)); g.evaluate("switchView('fuji')"); ok('Tag 145: Bergbild','Aufstieg' in g.locator('#fuji-bild svg').get_attribute('aria-label')); ok('noch 7 Tage bis Station 1','noch 7 Tage' in g.locator('#fuji-etappe').inner_text())
    g.evaluate("switchView('quiz')"); g.locator('#weiter-btn').click(); ans(g);ans(g); ok('nur ein Schritt je Tag',F(g)['schritte']==145)
    b['ziele']['fragen']=1
    for n,pu,txt in ((39,0,'Teehaus erreicht'),(84,1,'Sengen-Schrein erreicht'),(6,0,'7 Schritte'),(50,1,'510 m'),(377,12,'Gipfelsiegel 1 von 7')):
        b['fuji']=neu(schritte=n,punkt=pu,max=n); g=page(b); ans(g); ok('Meldung '+txt,txt in T(g),T(g))
    g.clock.run_for(4000); g.evaluate("switchView('fuji')"); time.sleep(.3); g.screenshot(path=BILD('n4.png'),full_page=True); ok('ein Siegel',g.locator('.fj-siegel.da').count()==1)
    b['fuji']=neu(schritte=377,punkt=12,gipfel=6); g=page(b); ans(g); ok('7. Gipfel: Meister','Vom Mönch zum Meister' in T(g)); 
    b['fuji']=neu(schritte=378,punkt=13,gipfel=1,max=378); g=page(b); ans(g); ok('nach Gipfel neuer Aufstieg',F(g)['schritte']==1 and F(g)['punkt']==0 and F(g)['gipfel']==1 and 'neuer Aufstieg' in T(g),T(g))
    g=page(b,t='2027-01-20T09:00:00'); ok('Pause am Gipfel kostet nichts',F(g)['schritte']==378)
    b['ziele']['fragen']=30; b['dailyCards']=5; b['fuji']=neu(schritte=100,max=100)
    g=page(b,t='2026-12-31T23:58:00'); g.evaluate("switchView('fuji')"); g.clock.run_for(180000); z=g.locator('#fuji-heute').inner_text(); ok('0 Uhr bei offener App',F(g)['schritte']==99 and '1 Tag Pause, 10 m zurück' in z,z)
    g=page(b,t='2027-03-29T09:00:00'); ok('lange Pause ueber Zeitumstellung: Schrein haelt',F(g)['schritte']==85 and F(g)['luecke']==88)
    g=page(b); g.evaluate("openZiele();setzeZiel('fragen',1);setzeZiel('fragen',30);closeInfo()"); ok('Regler gestreift: kein Schritt',F(g)['schritte']==100); g.evaluate("openZiele();setzeZiel('fragen',5);closeInfo()"); ok('Ziel gesenkt: Schritt',F(g)['schritte']==101)
    g.clock.run_for(4000); g.evaluate("openInfo('fuji')"); time.sleep(.7); g.screenshot(path=BILD('ninfo.png')); ok('Info passt',g.evaluate("(e=>e.scrollHeight<=e.clientHeight+1)(document.getElementById('info-box'))"))
    g.evaluate('closeInfo()'); g.on('dialog',lambda d:d.accept()); g.evaluate('resetAll()'); ok('Reset',F(g)['schritte']==0 and F(g)['gipfel']==0)
    b['fuji']=neu(schritte=200,punkt=6,gipfel=2); g3=page(b); g3.evaluate("switchView('fuji')"); time.sleep(.3); g3.screenshot(path=BILD('n3.png'),full_page=True)
    g2=page(None,vp=(360,640)); g2.evaluate("chooseChar('ninja');closeIntro();switchView('fuji')"); time.sleep(1); g2.clock.run_for(3000); g2.screenshot(path=BILD('n0.png'),full_page=True); ok('360 px ohne Querscrollen',g2.evaluate('document.documentElement.scrollWidth')<=360 and F(g2)['schritte']==0)
    ok('keine JS-Fehler',not(g.errs or g2.errs or g3.errs),g.errs+g2.errs+g3.errs)
fertig()
