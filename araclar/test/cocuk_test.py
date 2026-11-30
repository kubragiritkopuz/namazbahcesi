# Çocuk sürümleri (cocuk/kiz, cocuk/erkek) testi.
# Kullanım: python3 araclar/test/cocuk_test.py [http://localhost:8797/]
import json, sys, datetime
from playwright.sync_api import sync_playwright
U = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8797/'
T = datetime.date(2026, 11, 30)
SAAT = "const _D=Date;Date=class extends _D{constructor(...a){if(a.length)super(...a);else super('2026-11-30T12:00:00')}static now(){return new _D('2026-11-30T12:00:00').getTime()}};"
V = ['sabah', 'ogle', 'ikindi', 'aksam', 'yatsi']
res = []


def ok(ad, k, ek=''):
    res.append(k); print(('OK  ' if k else 'HATA') + ' ' + ad + ('' if k else '  ' + str(ek)))


def veri(counts, geri, ad='Zeynep Nur', **ek):
    st = T - datetime.timedelta(days=geri); d = {}
    for i, c in enumerate(counts):
        d[(st + datetime.timedelta(days=i)).isoformat()] = {v + '_f': True for v in V[:c]}
    o = {'name': ad, 'start': st.isoformat(), 'days': d}; o.update(ek); return o


with sync_playwright() as p:
    b = p.chromium.launch()

    def ctx(w=390, init=''):
        c = b.new_context(viewport={'width': w, 'height': 800}, device_scale_factor=1, accept_downloads=True)
        c.route('https://gc.zgo.at/**', lambda r: r.fulfill(body='', content_type='application/javascript'))
        c.add_init_script(SAAT + init); return c

    # Seçim ekranı
    c = ctx(); pg = c.new_page(); pg.goto(U + 'index.html#sec'); pg.wait_for_timeout(500)
    ok('Seçim ekranında çocuk kartları', pg.locator('a[data-v="cocuk-kiz"]').count() == 1 and pg.locator('a[data-v="cocuk-erkek"]').count() == 1)
    pg.click('a[data-v="cocuk-kiz"]'); pg.wait_for_timeout(600); ok('Kız çocuk kartı -> cocuk/kiz', 'cocuk/kiz/' in pg.url, pg.url)
    pg.goto(U + 'index.html'); pg.wait_for_timeout(600); ok('Seçim hatırlanıyor (kız çocuk)', 'cocuk/kiz/' in pg.url, pg.url)
    c.close()

    for g, K, IK, birim in (('kiz', 'namazMinikBahcem40_v1', 'namazTanitim_cocukkiz', 'taş'), ('erkek', 'namazMinikFidanim40_v1', 'namazTanitim_cocukerkek', 'adım')):
        pre = f'[{g}] '
        for w in (390, 320):
            c = ctx(w); pg = c.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto(U + f'cocuk/{g}/index.html'); pg.wait_for_timeout(700)
            ok(pre + f'{w}px tanıtım açılıyor', pg.locator('#slides').count() == 1)
            ok(pre + 'tanıtımda özel gün yok', g != 'kiz' or 'Özel gün' not in pg.inner_text('#slides'))
            pg.click('#iskip'); pg.wait_for_timeout(400)
            ok(pre + 'kurulum başlığı çocuk adıyla', ('Minik' in pg.inner_text('#v-bugun')))
            pg.fill('#nm', 'Ali Can'); pg.click('#setup button[type=submit]'); pg.wait_for_timeout(500)
            ok(pre + 'kamp kuruldu', pg.evaluate(f"JSON.parse(localStorage.getItem('{K}')).name") == 'Ali Can')
            ok(pre + 'özel gün düğmesi başta yok', pg.locator('#oz').count() == 0)
            for v in V:
                pg.click(f'#v-bugun .chip[data-k="{v}_f"]'); pg.wait_for_timeout(120)
            t = pg.inner_text('#toast')
            ok(pre + 'beş vakit mesajı çocuk dilinde', 'Ali' in t and 'Yolculuk başladı' in t, t)
            pg.evaluate("location.hash='#bahce'"); pg.wait_for_timeout(500)
            bt = pg.inner_text('#v-bahce')
            ok(pre + 'bahçe yolu açılıyor', ('Bahçe yolun' in bt) if g == 'kiz' else ('Orman yolun' in bt), bt[:80])
            ok(pre + 'bugünün taşı 1', f'Bugün 1. {birim}' in bt, bt[:200])
            ok(pre + 'misafirler 5 kutu', pg.locator('.kmis > div').count() == 5)
            ok(pre + 'istatistik 1 tamam', pg.locator('.kst .stat strong').first.inner_text() == '1')
            ok(pre + f'{w}px yana taşma yok', not pg.evaluate('document.documentElement.scrollWidth>innerWidth'))
            for v in ['rehber', 'dualar', 'ayarlar', 'kurulum', 'bugun']:
                pg.evaluate(f"location.hash='#{v}'"); pg.wait_for_timeout(250)
                ok(pre + f'{w}px {v} taşmıyor', not pg.evaluate('document.documentElement.scrollWidth>innerWidth'))
            ok(pre + 'JS hatası yok', not errs, errs)
            c.close()

        # dolu veriyle yol
        c = ctx(init=f"localStorage.setItem('{IK}','1');localStorage.setItem('{K}',{json.dumps(json.dumps(veri([5,5,5,5,5,3,5,5,5,2,5,5,3], 12)))})")
        pg = c.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(U + f'cocuk/{g}/index.html#bahce'); pg.wait_for_timeout(700)
        bt = pg.inner_text('#v-bahce')
        ok(pre + 'bugün 13. ' + birim, f'Bugün 13. {birim}' in bt)
        ok(pre + '10 tam gün sayıldı', pg.locator('.kst .stat strong').first.inner_text() == '10')
        ok(pre + 'seri misafiri geldi (5 gün)', 'on' in (pg.locator('.kmis > div').first.get_attribute('class') or ''))
        ok(pre + '10 çiçek/ağaç misafiri geldi', 'on' in (pg.locator('.kmis > div').nth(1).get_attribute('class') or ''))
        ok(pre + '20 çiçek/ağaç misafiri henüz yok', 'on' not in (pg.locator('.kmis > div').nth(2).get_attribute('class') or ''))
        ok(pre + 'Bugün etiketi haritada', pg.locator('.kyol svg text', has_text='Bugün').count() == 1)
        ok(pre + 'ilk ad selamlamada', 'Zeynep,' in bt and 'Nur' not in bt.split('\n')[1])
        pg.evaluate("location.hash='#ayarlar'"); pg.wait_for_timeout(300)
        if g == 'kiz':
            ok(pre + 'Ayarlarda özel gün anahtarı', pg.locator('#ozOn').count() == 1)
            pg.click('#ozOn'); pg.wait_for_timeout(200)
            ok(pre + 'özel gün açık kaydedildi', pg.evaluate(f"JSON.parse(localStorage.getItem('{K}')).ozOn") is True)
            pg.evaluate("location.hash='#bugun'"); pg.wait_for_timeout(300)
            ok(pre + 'özel gün düğmesi göründü', pg.locator('#oz').count() == 1)
            pg.click('#oz'); pg.wait_for_timeout(300)
            ok(pre + 'özel gün mesajı', 'Özel gününü işaretledin' in pg.inner_text('#toast'))
            pg.evaluate("location.hash='#bahce'"); pg.wait_for_timeout(300)
            ok(pre + 'bahçede bugün özel gün', 'Bugün özel gün' in pg.inner_text('#v-bahce'))
        else:
            ok(pre + 'Ayarlarda özel gün yok', pg.locator('#ozOn').count() == 0)
        ok(pre + 'dolu veride JS hatası yok', not errs, errs)
        c.close()

        # zaman geçti ama az namaz -> misafir gelmez
        c = ctx(init=f"localStorage.setItem('{IK}','1');localStorage.setItem('{K}',{json.dumps(json.dumps(veri([5,5,5], 45)))})")
        pg = c.new_page(); pg.goto(U + f'cocuk/{g}/index.html#bahce'); pg.wait_for_timeout(600)
        ok(pre + 'sadece zaman geçince misafir gelmiyor', pg.locator('.kmis > div.on').count() == 0, pg.locator('.kmis > div.on').count())
        c.close()

        # kamp bitti -> doneCard ve büyütme
        c = ctx(init=f"localStorage.setItem('{IK}','1');localStorage.setItem('{K}',{json.dumps(json.dumps(veri([5]*40, 45)))})")
        pg = c.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(U + f'cocuk/{g}/index.html#bahce'); pg.wait_for_timeout(700)
        ok(pre + 'kamp bitince büyütme kartı', pg.locator('#v-bahce [data-grow]').count() >= 1)
        ok(pre + 'tüm misafirler geldi', pg.locator('.kmis > div.on').count() == 5)
        pg.locator('#v-bahce [data-grow]').first.click(); pg.wait_for_timeout(300); pg.click('#gyes'); pg.wait_for_timeout(500)
        ok(pre + 'büyütünce 2. yol', pg.locator('.kyol').count() == 2, pg.locator('.kyol').count())
        ok(pre + 'büyütmede JS hatası yok', not errs, errs)
        c.close()

    b.close()
print('---', sum(res), 'OK /', len(res))
sys.exit(0 if all(res) else 1)
