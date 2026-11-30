# Bahçeyi büyüttükten sonra "Son eklenen 40 günü kaldır" testi (4 sürüm). Sunucu: depo kökünde python3 -m http.server 8797
import json,datetime
from playwright.sync_api import sync_playwright
APPS=[('kadin','namazBahcem40_v1','kadin'),('erkek','namazFidanim40_v1','erkek'),('cocuk/kiz','namazMinikBahcem40_v1','cocukkiz'),('cocuk/erkek','namazMinikFidanim40_v1','cocukerkek')]
res=[]
def ok(a,k,e=''):res.append(k);print(('OK  ' if k else 'HATA'),a,'' if k else e)
with sync_playwright() as p:
    b=p.chromium.launch()
    for app,K,tk in APPS:
        st=(datetime.date.today()-datetime.timedelta(days=5)).isoformat()
        c=b.new_context(viewport={'width':390,'height':844});c.route('https://gc.zgo.at/**',lambda r:r.fulfill(body='',content_type='application/javascript'))
        c.add_init_script(f"if(!sessionStorage.getItem('s')){{sessionStorage.setItem('s',1);localStorage.setItem('namazTanitim_{tk}','1');localStorage.setItem('{K}',JSON.stringify({{name:'Ali',start:'{st}',days:{{}}}}))}}")
        pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'http://localhost:8797/{app}/index.html#ayarlar');pg.wait_for_timeout(600)
        ok(app+' başta kaldır düğmesi yok',pg.locator('#shrink').count()==0)
        pg.locator('#v-ayarlar [data-grow]').first.click();pg.wait_for_timeout(300);pg.click('#gyes');pg.wait_for_timeout(500)
        ok(app+' büyütünce toastta geri alma notu','geri alabilirsin' in pg.inner_text('#toast'))
        ok(app+' uzunluk 80',pg.evaluate(f"JSON.parse(localStorage.getItem('{K}')).len")==80)
        pg.evaluate("location.hash='#bugun'");pg.wait_for_timeout(200);pg.evaluate("location.hash='#ayarlar'");pg.wait_for_timeout(400)
        ok(app+' kaldır düğmesi göründü',pg.locator('#shrink').count()==1)
        pg.click('#shrink');pg.wait_for_timeout(300);pg.click('#syes');pg.wait_for_timeout(500)
        ok(app+' kaldırınca 40',pg.evaluate(f"JSON.parse(localStorage.getItem('{K}')).len")==40)
        ok(app+' kaldır düğmesi gitti',pg.locator('#shrink').count()==0)
        # işaretli günde engel
        pg.locator('#v-ayarlar [data-grow]').first.click();pg.wait_for_timeout(300);pg.click('#gyes');pg.wait_for_timeout(400)
        far=(datetime.date.fromisoformat(st)+datetime.timedelta(days=60)).isoformat()
        pg.evaluate(f"(()=>{{const o=JSON.parse(localStorage.getItem('{K}'));o.days['{far}']={{sabah_f:true}};localStorage.setItem('{K}',JSON.stringify(o))}})()")
        pg.reload();pg.wait_for_timeout(600);pg.evaluate("location.hash='#ayarlar'");pg.wait_for_timeout(400)
        pg.click('#shrink');pg.wait_for_timeout(300)
        ok(app+' işaretli günler varken engelliyor','Kaldırılamıyor' in pg.inner_text('#modal') and pg.evaluate(f"JSON.parse(localStorage.getItem('{K}')).len")==80)
        ok(app+' JS hatası yok',not errs,errs)
        c.close()
    b.close()
print(sum(res),'/',len(res))
