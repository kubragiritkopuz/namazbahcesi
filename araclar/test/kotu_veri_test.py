import json,datetime,base64,os,sys
from playwright.sync_api import sync_playwright
BASE='http://localhost:8797/'
ALL=['sabah_s','sabah_f','ogle_s1','ogle_f','ogle_s2','ikindi_s','ikindi_f','aksam_f','aksam_s','yatsi_s1','yatsi_f','yatsi_s2','yatsi_v']
def days(start,n,pat):
    d={}
    for i in range(n):
        k=(datetime.date.fromisoformat(start)+datetime.timedelta(i)).isoformat()
        m=pat(i)
        if m: d[k]=m
    return d
T=datetime.date(2026,11,29)
FIX={
 'uzun_isim':{'name':'Ayşegül Nur Karaosmanoğlu Ünal','start':'2026-11-20','days':days('2026-11-20',10,lambda i:{x:1 for x in ALL}),'len':40},
 'tek_harf':{'name':'Ö','start':'2026-11-25','days':days('2026-11-25',4,lambda i:{x:1 for x in ALL[:5]}),'len':40},
 'emoji':{'name':'Elif 🌸','start':'2026-11-25','days':{},'len':40},
 'buyuk_bahce':{'name':'Zeynep','start':'2025-10-25','days':days('2025-10-25',400,lambda i:({'ozel':1} if i%28<6 else {x:1 for x in ALL} if i%7 else {x:1 for x in ALL[:6]})),'len':400},
 'gelecek':{'name':'Merve','start':'2026-12-15','days':{},'len':40},
 'cok_eski':{'name':'Fatma','start':'2024-11-29','days':days('2024-11-29',3,lambda i:{'sabah_f':1}),'len':40},
}
os.makedirs('/tmp/brk/shots',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch()
    for d,key,tk in (('kadin','namazBahcem40_v1','kadin'),('erkek','namazFidanim40_v1','erkek'),('cocuk/kiz','namazMinikBahcem40_v1','cocukkiz'),('cocuk/erkek','namazMinikFidanim40_v1','cocukerkek')):
        for name,S in FIX.items():
            for w in (320,390):
                c=b.new_context(viewport={'width':w,'height':760},device_scale_factor=2,bypass_csp=True)
                c.route('https://gc.zgo.at/**',lambda r:r.fulfill(body='',content_type='application/javascript'))
                c.add_init_script(f"localStorage.setItem('{key}',{json.dumps(json.dumps(S))});localStorage.setItem('namazTanitim_{tk}','1')")
                pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:120]))
                pg.clock.set_fixed_time(datetime.datetime(2026,11,29,21,0))
                res={}
                for v in ('bugun','bahce','ayarlar'):
                    t0=datetime.datetime.now()
                    pg.goto(f'{BASE}{d}/index.html#{v}');pg.wait_for_timeout(600)
                    res[v+'_ms']=int((datetime.datetime.now()-t0).total_seconds()*1000)
                    if v=='bugun':
                        ch=pg.locator('#v-bugun .chip').all()
                        if ch:
                            try: ch[0].click(timeout=3000);pg.wait_for_timeout(250)
                            except Exception: res['isaret']='TIKLANAMADI'
                    o=pg.evaluate("""(()=>{const bad=[];document.querySelectorAll('#v-%s *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&(r.right>innerWidth+1||r.left<-1))bad.push((e.id||e.className||e.tagName)+':'+Math.round(r.right))});return {yatayTasma:document.documentElement.scrollWidth>innerWidth,disariTasan:[...new Set(bad)].slice(0,6)}})()"""%v)
                    res[v]=o
                    pg.screenshot(path=f'/tmp/brk/shots/{d.replace("/","-")}_{name}_{w}_{v}.png',full_page=(v=='bahce'))
                if w==390 and name in ('uzun_isim','buyuk_bahce','tek_harf','emoji'):
                    pg.goto(f'{BASE}{d}/index.html#bahce');pg.wait_for_timeout(500)
                    if pg.locator('#shareG').count():
                        pg.click('#shareG');pg.wait_for_timeout(2500)
                        src=pg.evaluate("(document.querySelector('#modal img')||{}).src||''")
                        if src:
                            b64=pg.evaluate("async s=>{const r=await fetch(s);const bl=await r.blob();return await new Promise(res=>{const f=new FileReader();f.onload=()=>res(f.result.split(',')[1]);f.readAsDataURL(bl)})}",src)
                            open(f'/tmp/brk/shots/{d.replace("/","-")}_{name}_paylas.png','wb').write(base64.b64decode(b64));res['paylas']='ok'
                print(d,name,w,json.dumps(res,ensure_ascii=False),'HATA' if errs else '',errs[:2])
                c.close()
    b.close()
