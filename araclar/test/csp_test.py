# CSP testi: tüm görünümleri gezer, sayaç/form/paylaşım çalıştırır, CSP ihlallerini toplar.
import sys
from playwright.sync_api import sync_playwright
BASE=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8767/nb/'
INIT="""window.__csp=[];document.addEventListener('securitypolicyviolation',e=>window.__csp.push(e.violatedDirective+' '+e.blockedURI));
try{for(const k of ['namazTanitim_kadin','namazTanitim_erkek','namazTanitim_cocukkiz','namazTanitim_cocukerkek','oniz_namazTanitim_kadin','oniz_namazTanitim_erkek','oniz_namazTanitim_cocukkiz','oniz_namazTanitim_cocukerkek'])localStorage.setItem(k,'1')}catch(e){}"""
STUB="""(function(){window.goatcounter={count:function(o){var u='https://namazbahcem.goatcounter.com/count?p='+encodeURIComponent(o.path||'');try{navigator.sendBeacon(u)}catch(e){};var i=new Image();i.src=u;}};})();"""
hits={'gc_beacon':0,'web3':0}
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':390,'height':844});ctx.add_init_script(INIT)
    ctx.route('https://gc.zgo.at/**',lambda r:r.fulfill(status=200,content_type='application/javascript',body=STUB))
    def gcb(r): hits['gc_beacon']+=1; r.fulfill(status=200,body='')
    ctx.route('https://namazbahcem.goatcounter.com/**',gcb)
    def w3(r): hits['web3']+=1; r.fulfill(status=200,content_type='application/json',body='{"success":true}')
    ctx.route('https://api.web3forms.com/**',w3)
    bad=[]
    for d,key in (('kadin','namazBahcem40_v1'),('erkek','namazFidanim40_v1'),('cocuk/kiz','namazMinikBahcem40_v1'),('cocuk/erkek','namazMinikFidanim40_v1')):
        pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(BASE+d+'/index.html');pg.wait_for_timeout(800)
        if pg.locator('#v-bugun input').count():
            pg.locator('#v-bugun input').first.fill('Test');pg.locator('#setup button[type=submit]').first.click();pg.wait_for_timeout(500)
        for ch in pg.locator('#v-bugun .chip').all()[:5]: ch.click();pg.wait_for_timeout(80)
        for v in ['bahce','rehber','dualar','ayarlar','kurulum','bugun']:
            pg.evaluate(f"location.hash='#{v}'");pg.wait_for_timeout(300)
        pg.evaluate("location.hash='#dualar'");pg.wait_for_timeout(300)
        for nm in ['Sûreler','Tesbihat']:
            pg.get_by_role('button',name=nm).click();pg.wait_for_timeout(500)
        pg.evaluate("location.hash='#bahce'");pg.wait_for_timeout(300)
        btn=pg.locator('#shareG')
        if btn.count(): btn.click();pg.wait_for_timeout(2500);pg.evaluate("document.getElementById('modal').classList.remove('on')")
        pg.evaluate("location.hash='#ayarlar'");pg.wait_for_timeout(300)
        f=pg.locator('#v-ayarlar form').first
        if f.count():
            ins=f.locator('input:not([type=hidden]):not([type=checkbox]), textarea').all()
            for i,el in enumerate(ins):
                try: el.fill('test@example.com' if (el.get_attribute('type')=='email') else 'Deneme mesajı')
                except Exception: pass
            f.locator('button[type=submit], button').last.click();pg.wait_for_timeout(1200)
        pg.evaluate("location.hash='#kurulum'");pg.wait_for_timeout(300)
        for s in pg.locator('.howimg summary').all(): s.click();pg.wait_for_timeout(300)
        v=pg.evaluate('window.__csp');print(d,'CSP ihlali:',v,'JS hatası:',errs)
        bad+=v+errs;pg.close()
    pg=ctx.new_page();pg.goto(BASE+'index.html#sec');pg.wait_for_timeout(800)
    v=pg.evaluate('window.__csp');print('seçim ekranı CSP ihlali:',v);bad+=v
    pg.goto(BASE+'404.html');pg.wait_for_timeout(500);v=pg.evaluate('window.__csp');print('404 CSP ihlali:',v);bad+=v
    print('sayaç isteği:',hits['gc_beacon'],'form isteği:',hits['web3'])
    print('SONUÇ:','TEMİZ' if not bad else 'SORUN VAR')
    b.close()
