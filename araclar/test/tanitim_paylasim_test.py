import json,datetime,base64
from playwright.sync_api import sync_playwright
today=datetime.date(2026,11,28)
F=['sabah_f','ogle_f','ikindi_f','aksam_f','yatsi_f']
ALL=F+['sabah_s','ogle_s1','ogle_s2','ikindi_s','aksam_s','yatsi_s1','yatsi_s2','yatsi_v']
with sync_playwright() as p:
    b=p.chromium.launch()
    for v,key,name in [('kadin','namazBahcem40_v1','Ayşe'),('erkek','namazFidanim40_v1','Ahmet'),('cocuk/kiz','namazMinikBahcem40_v1','Zeynep'),('cocuk/erkek','namazMinikFidanim40_v1','Ömer')]:
        vs=v.replace('/','-');tk=v.replace('/','')
        c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,bypass_csp=True)
        c.route('https://gc.zgo.at/**',lambda r:r.fulfill(body='window.goatcounter={count:o=>{(window.__gc=window.__gc||[]).push(o.path)}}',content_type='application/javascript'))
        pg=c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)))
        U=f'http://localhost:8767/nb/{v}/index.html'
        pg.goto(U);pg.wait_for_timeout(1800)
        print(v,'tanıtım görünüyor:',pg.is_visible('#slides'),'menü gizli:',not pg.is_visible('.nav'))
        for i in range(4):
            pg.screenshot(path=f'/tmp/intro_{vs}_{i+1}.png')
            if i<3: pg.click('#inext');pg.wait_for_timeout(900)
        print('  son düğme:',pg.inner_text('#inext'))
        pg.click('#inext');pg.wait_for_timeout(500)
        print('  kurulum formu:',pg.is_visible('#setup'),'menü geri:',pg.is_visible('.nav'))
        pg.reload();pg.wait_for_timeout(600);print('  tekrar açılışta tanıtım yok:',not pg.is_visible('#slides') and pg.is_visible('#setup'))
        # petals
        pg.fill('#nm',name);pg.click('#setup button[type=submit]');pg.wait_for_timeout(300)
        for k in F: pg.click(f'[data-k={k}]')
        pg.wait_for_timeout(700);print('  yaprak yağmuru:',pg.locator('.petals i').count()>0)
        pg.screenshot(path=f'/tmp/kutlama_{vs}.png')
        c.close()
        # share with garden data 20 days
        st=today-datetime.timedelta(days=19);days={}
        for i in range(20):
            d=(st+datetime.timedelta(days=i)).isoformat()
            keys=ALL if i%4==0 else (F if i%5!=3 else F[:3])
            days[d]={k:True for k in keys}
        S={'name':name,'start':st.isoformat(),'days':days}
        c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,bypass_csp=True)
        c.route('https://gc.zgo.at/**',lambda r:r.fulfill(body='',content_type='application/javascript'))
        c.add_init_script("localStorage.setItem('%s',%s);localStorage.setItem('namazTanitim_%s','1')"%(key,json.dumps(json.dumps(S)),tk))
        pg=c.new_page();pg.on('pageerror',lambda x:e.append(str(x)))
        pg.goto(U+'#bahce');pg.wait_for_timeout(1200)
        pg.click('#shareG');pg.wait_for_timeout(2500)
        src=pg.get_attribute('#modalBody img','src') if pg.is_visible('#modalBody img') else None
        if src:
            b64=pg.evaluate("async u=>{const r=await fetch(u);const bl=await r.blob();return await new Promise(res=>{const fr=new FileReader();fr.onload=()=>res(fr.result.split(',')[1]);fr.readAsDataURL(bl)})}",src)
            open(f'/tmp/paylas_{vs}.png','wb').write(base64.b64decode(b64))
        print('  paylaşım görseli üretildi:',bool(src),'hatalar:',e)
        c.close()
    b.close()
