import json,datetime,base64,urllib.parse
from playwright.sync_api import sync_playwright
U='http://localhost:8767/nb/'
R=[];  # results
def ok(name,cond,extra=''):
    R.append(('OK ' if cond else 'HATA ')+name+(' '+str(extra) if extra and not cond else ''))
stub="window.goatcounter={count:o=>{(window.__gc=window.__gc||[]).push(o.path)}}"
def newctx(b,w=390):
    c=b.new_context(viewport={'width':w,'height':844},device_scale_factor=1)
    c.route('https://gc.zgo.at/**',lambda r:r.fulfill(body=stub,content_type='application/javascript'))
    c.route('https://api.web3forms.com/**',lambda r:r.fulfill(json={'success':True}))
    c.grant_permissions(['clipboard-read','clipboard-write'],origin='http://localhost:8767')
    c.add_init_script("localStorage.setItem('namazTanitim_kadin','1');localStorage.setItem('namazTanitim_erkek','1')")
    return c
def overflow(pg): return pg.evaluate("document.documentElement.scrollWidth>window.innerWidth+1")
with sync_playwright() as p:
    b=p.chromium.launch()
    # ---------- ROOT ----------
    c=newctx(b);pg=c.new_page();E=[];pg.on('pageerror',lambda x:E.append(str(x)));pg.on('console',lambda m:E.append(m.text) if m.type=='error' and 'fonts' not in m.text else None)
    pg.goto(U+'index.html');pg.wait_for_timeout(600)
    ok('Seçim ekranı açılıyor',pg.is_visible('.cards'))
    ok('Seçim ekranı: başlık',pg.inner_text('h1')=='Günlük Namaz Takibi')
    ok('Seçim ekranı: Neler var 6 madde',pg.locator('.f').count()==6)
    ok('Seçim ekranı: yatay taşma yok',not overflow(pg))
    pg.click('.c.k');pg.wait_for_timeout(600);ok('Kadın kartı -> kadin',('kadin/' in pg.url))
    pg.goto(U+'index.html');pg.wait_for_timeout(600);ok('Seçim hatırlanıyor',('kadin/' in pg.url))
    pg.goto(U+'index.html#sec');pg.wait_for_timeout(500);ok('#sec seçim ekranını açıyor',pg.is_visible('.cards'))
    ok('Seçim ekranı JS hatası yok',not E,E);c.close()
    for v in ['kadin','erkek']:
        K='namazBahcem40_v1' if v=='kadin' else 'namazFidanim40_v1'
        tab='Bahçem' if v=='kadin' else 'Fidanlığım'
        for w in [390,320]:
            c=newctx(b,w);pg=c.new_page();E=[];pg.on('pageerror',lambda x:E.append(str(x)))
            pg.on('console',lambda m:E.append(m.text) if m.type=='error' and 'fonts' not in m.text and 'favicon' not in m.text else None)
            pre=f'[{v} {w}px] '
            pg.goto(U+v+'/index.html');pg.wait_for_timeout(600)
            ok(pre+'Kurulum formu',pg.is_visible('#setup'))
            ok(pre+'Uyarı kutusu gizli',not pg.is_visible('#jsErr'))
            pg.fill('#nm','Test');pg.click('#setup button[type=submit]');pg.wait_for_timeout(400)
            ok(pre+'Bugün açıldı',pg.is_visible('.day'))
            ok(pre+'Sayaç 1/40',pg.inner_text('.day').replace('\n','').strip()=='1/40 gün',pg.inner_text('.day'))
            chips=pg.locator('#v-bugun .chip').count();ok(pre+'13 işaret düğmesi',chips==13,chips)
            for k in ['sabah_s','sabah_f','ogle_s1','ogle_f','ogle_s2','ikindi_s','ikindi_f','aksam_f','aksam_s','yatsi_s1','yatsi_f','yatsi_s2','yatsi_v']:
                pg.click(f'[data-k={k}]')
            pg.wait_for_timeout(300)
            ok(pre+'Tam gün 40/40 rekat',('40/40 rekat' in pg.inner_text('#v-bugun')))
            ok(pre+'Mesaj kutusu çıktı',pg.is_visible('#toast.on'))
            ok(pre+'Tesbih çek düğmeleri (5)',pg.locator('[data-tesb]').count()==5,pg.locator('[data-tesb]').count())
            pg.wait_for_timeout(2000)
            if pg.is_visible('#modal.on'): pg.click('#modal [data-close]') if pg.locator('#modal [data-close]').count() else None
            pg.click('[data-k=sabah_s]');pg.wait_for_timeout(150);ok(pre+'İşaret kaldırma',pg.get_attribute('[data-k=sabah_s]','aria-pressed')=='false')
            if v=='kadin':
                ok(pre+'Özel gün düğmesi var',pg.is_visible('#oz'))
            else:
                ok(pre+'Özel gün düğmesi yok',pg.locator('#oz').count()==0)
            pg.click('[data-tesb]');pg.wait_for_timeout(300);ok(pre+'Tesbih çek -> zikirmatik',pg.is_visible('#zb'))
            for i in range(33): pg.click('#zb')
            ok(pre+'Zikirmatik 33 sonra ikinci zikre geçti',('Elhamdülillâh' in pg.inner_text('#zkBox')) and pg.inner_text('#zb .zn')=='0')
            pg.click('#zr');ok(pre+'Zikirmatik sıfırla',pg.inner_text('#zb .zn')=='0')
            pg.click('[data-f=dua]');pg.wait_for_timeout(150);n1=pg.locator('#duaList article').count()
            pg.click('[data-f=sure]');pg.wait_for_timeout(150);n2=pg.locator('#duaList article').count()
            ok(pre+'Dualar 9 / Sureler 11',(n1,n2)==(9,11),(n1,n2))
            fs=pg.evaluate("getComputedStyle(document.querySelector('#duaList .ar')).fontSize");ok(pre+'Dualar sayfasında A düğmesi yok',pg.locator('#v-dualar #aZ').count()==0);pg.click('.nav a[data-v=ayarlar]');pg.wait_for_timeout(200);pg.click('#aZ');pg.click('.nav a[data-v=dualar]');pg.wait_for_timeout(200);fs2=pg.evaluate("getComputedStyle(document.querySelector('#duaList .ar')).fontSize");ok(pre+'Ayarlar A+ Arapçayı büyütüyor',fs!=fs2,(fs,fs2));pg.click('.nav a[data-v=ayarlar]');pg.wait_for_timeout(150);pg.click('#az');pg.click('.nav a[data-v=dualar]');pg.wait_for_timeout(150)
            pg.click('.nav a[data-v=rehber]');pg.wait_for_timeout(200)
            rt=pg.inner_text('#v-rehber')
            ok(pre+'Rehber açıldı',('Beş vakit namaz kaç rekattır' in rt))
            ok(pre+'Rehberde Özel günler yok',('Özel günler' not in rt))
            ok(pre+'Rehberde Kaynaklar yok',('Kaynaklar' not in rt))
            if v=='erkek': ok(pre+'Rehberde Cuma var',('Cuma namazı' in rt))
            for a in pg.locator('#v-rehber .toc a').all():
                h=a.get_attribute('href');a.click();pg.wait_for_timeout(150)
                ok(pre+'Rehber linki '+h,pg.is_visible(h))
            pg.click('.nav a[data-v=bahce]');pg.wait_for_timeout(200)
            ok(pre+tab+' açıldı',pg.locator('.gsec').count()==1 and pg.locator('.slot').count()==40,(pg.locator('.gsec').count(),pg.locator('.slot').count()))
            ok(pre+tab+' ayar kartı yok',pg.locator('#v-bahce #saveSet').count()==0)
            pg.click('.nav a[data-v=ayarlar]');pg.wait_for_timeout(200)
            pg.fill('#en','Test2');pg.click('#saveSet');pg.wait_for_timeout(150);ok(pre+'Ad kaydet',pg.input_value('#en')=='Test2')
            pg.click('#bak');pg.wait_for_timeout(300)
            code=pg.evaluate("navigator.clipboard.readText()") if not pg.is_visible('#modal.on') else pg.input_value('#bt')
            if pg.is_visible('#modal.on'): pg.click('#modal [data-close]')
            ok(pre+'Yedek kodu üretildi',len(code)>20)
            pg.click('#res');pg.fill('#rt',code);pg.click('#rgo');pg.wait_for_timeout(300);ok(pre+'Yedekten geri yükle',pg.evaluate(f"JSON.parse(localStorage.getItem('{K}')).name")=='Test2')
            pg.click('.nav a[data-v=ayarlar]');pg.wait_for_timeout(200)
            pg.fill('#cfMsg','Test mesajı');pg.click('#cfSend');pg.wait_for_timeout(400);ok(pre+'Bize ulaşın gönderim',('ulaştı' in pg.inner_text('#cfStatus')),pg.inner_text('#cfStatus'))
            pg.click('text=Kaynaklar ve gizlilik');pg.wait_for_timeout(300);ok(pre+'Kaynaklar linki',pg.is_visible('#kaynaklar'))
            pg.click('#v-ayarlar [data-grow]');pg.click('#gyes');pg.wait_for_timeout(400)
            ok(pre+'Büyüt -> 80 gün',pg.evaluate(f"JSON.parse(localStorage.getItem('{K}')).len")==80)
            pg.click('.nav a[data-v=bahce]');pg.wait_for_timeout(200);ok(pre+'2 bahçe bölümü',pg.locator('.gsec').count()==2)
            pg.click('.nav a[data-v=bugun]');pg.wait_for_timeout(200);ok(pre+'Sayaç /80',('/80' in pg.inner_text('.day')),pg.inner_text('.day'))
            pg.click('text=Telefonuma nasıl kaydederim?');pg.wait_for_timeout(200);ok(pre+'Kurulum sayfası',pg.is_visible('#v-kurulum'))
            for hv in ['bugun','bahce','rehber','dualar','ayarlar','kurulum']:
                pg.goto(U+v+'/index.html#'+hv);pg.wait_for_timeout(250)
                ok(pre+'Taşma yok #'+hv,not overflow(pg))
            pg.click('.nav a[data-v=ayarlar]');pg.wait_for_timeout(200);pg.click('#new');pg.click('#ngo');pg.wait_for_timeout(300)
            st=pg.evaluate(f"JSON.parse(localStorage.getItem('{K}'))");ok(pre+'Yeni kamp sıfırladı',len(st['days'])==0)
            gcs=pg.evaluate("window.__gc||[]");ok(pre+'Sayaç sinyalleri gidiyor',any('aktif' in x for x in gcs),gcs[:5])
            ok(pre+'Sürüm değiştir linki',pg.locator('a[href="../index.html#sec"]').count()>=1)
            ok(pre+'JS hatası yok',not E,E[:3])
            c.close()
        # Cuma (erkek): view Friday 27 Nov
        if v=='erkek':
            c=newctx(b);pg=c.new_page()
            c.add_init_script("localStorage.setItem('namazFidanim40_v1',JSON.stringify({name:'A',start:'2026-11-20',days:{}}))")
            import datetime as _dt;pg.clock.set_fixed_time(_dt.datetime(2026,11,28,12,0))  # Cumartesi: bir gün geri = Cuma
            pg.goto(U+'erkek/index.html');pg.wait_for_timeout(500);pg.click('#prev');pg.wait_for_timeout(200)
            ok('[erkek] Cuma günü öğle yerine Cuma kartı',('Cuma' in pg.inner_text('#v-bugun')) and ('cemaatle' in pg.inner_text('#v-bugun')))
            c.close()
    # tasi.html
    c=newctx(b);pg=c.new_page()
    p_={'to':'kadin/index.html#dualar','s':'kadin','b':{'name':'Göç','start':'2026-11-20','days':{'2026-11-20':{'sabah_f':True}}},'f':None}
    h=urllib.parse.quote(base64.b64encode(json.dumps(p_).encode()).decode())
    pg.goto(U+'tasi.html#'+h);pg.wait_for_timeout(800)
    ok('Taşınma sayfası veriyi aktarıyor',pg.evaluate("JSON.parse(localStorage.getItem('namazBahcem40_v1')).name")=='Göç' and 'kadin/index.html#dualar' in pg.url,pg.url)
    c.close();b.close()
print('\n'.join(R))
print('---',sum(1 for r in R if r.startswith('OK')),'OK /',len(R))
