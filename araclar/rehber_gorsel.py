# -*- coding: utf-8 -*-
"""'Namaz nasıl kılınır' resimli rehberini (kadın / erkek) PNG olarak üretir.
Kullanım: python3 araclar/rehber_gorsel.py  ->  kadin/namaz-kilinisi.png, erkek/namaz-kilinisi.png
Metinler Diyanet namaz ilmihaline (Hanefi) göre, uygulamanın Rehber bölümüyle aynı dildedir."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from rehber_figur import figur

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TEMA = {
    'kadin': dict(bg='#fcf1ef', card='#fffaf9', ink='#3b272b', soft='#6f565b', acc='#b8506b', acc2='#f7dde1',
                  line='#efd3d8', marka='NAMAZ BAHÇEM', kim='Kadınlar için'),
    'erkek': dict(bg='#f2f4ec', card='#fdfdf8', ink='#22302a', soft='#4f5e55', acc='#2f6b4f', acc2='#e2eee5',
                  line='#d8e4da', marka='NAMAZ FİDANIM', kim='Erkekler için'),
}

B = lambda s: f'<b>{s}</b>'


def adimlar(g):
    k = g == 'kadin'
    oturus = ('Ayaklar sağ tarafa çıkarılır, yere oturulur. Eller uylukların üzerindedir.' if k else
              'Sol ayak yatırılıp üzerine oturulur, sağ ayak dikilir ve parmakları kıbleye çevrilir. Eller uylukların üzerindedir.')
    return [
        ('niyet', 'Hazırlık ve niyet', '',
         ('Abdestli olarak, örtülmesi gereken yerler örtülü şekilde kıbleye dönülür. ' if k else
          'Abdestli olarak kıbleye dönülür, ayakların arası dört parmak kadar açık olur. Önce kamet getirilir. ') +
         'Kalben niyet edilir, dille de söylenebilir: “Niyet ettim Allah rızası için bugünkü öğle namazının farzını kılmaya.”'),
        ('tekbir', 'İftitah tekbiri', '1. rekat',
         ('Eller, parmak uçları omuz hizasına gelecek şekilde kaldırılır, avuç içleri kıbleye bakar. ' if k else
          'Eller kulak hizasına kaldırılır; başparmaklar kulak yumuşaklarına değer, avuç içleri kıbleye bakar. ') +
         f'{B("“Allâhu ekber”")} denilerek namaza başlanır.'),
        ('kiyam', 'Kıyam ve kıraat', '1. rekat',
         ('Eller göğüs üzerine konur, sağ el sol elin üstündedir, bilek kavranmaz. ' if k else
          'Eller göbeğin altında bağlanır; sağ elin başparmağı ve serçe parmağı sol bileği kavrar. ') +
         f'Gözler secde yerine bakar. Okunur: {B("Sübhâneke")}, {B("Eûzü–Besmele")}, {B("Fâtiha")} ve bir {B("sûre")}.'),
        ('ruku', 'Rükû', '',
         '“Allâhu ekber” denilerek eğilinir. ' +
         ('Sırt tam düzleşmez, dizler hafifçe bükülür; eller parmaklar bitişik olarak dizlerin üstüne konur. ' if k else
          'Sırt ve baş düz bir hizada olur, dizler bükülmez; parmaklar açık olarak dizler kavranır. ') +
         f'Gözler ayaklara bakar. 3 kez {B("“Sübhâne rabbiye’l-azîm”")} denir.'),
        ('kavme', 'Doğrulma', '',
         f'{B("“Semi’allâhu limen hamideh”")} denilerek doğrulunur, ayakta {B("“Rabbenâ leke’l-hamd”")} denir.'),
        ('secde', 'Secde', '',
         '“Allâhu ekber” denilerek önce dizler, sonra eller, sonra burun ve alın yere konur. ' +
         ('Kollar yanlara, karın uyluklara bitişik olur; toplu durulur. ' if k else
          'Dirsekler yere değmez; kollar yanlardan, karın uyluklardan ayrık tutulur. Ayak parmakları kıbleye döner. ') +
         f'3 kez {B("“Sübhâne rabbiye’l-a’lâ”")} denir.'),
        ('oturus', 'İki secde arası', '',
         f'Tekbirle doğrulup kısa bir an oturulur. Tekbirle ikinci secdeye gidilir ve yine 3 kez “Sübhâne rabbiye’l-a’lâ” denir. {B("1. rekat burada biter.")}'),
        ('oturus', '2. rekat ve ilk oturuş', '2. rekat',
         f'Tekbirle ayağa kalkılır. {B("Besmele")}, {B("Fâtiha")} ve bir {B("sûre")} okunur; rükû ve iki secde aynı şekilde yapılır. '
         f'Sonra oturulur ve sadece {B("Ettehiyyâtü")} okunur. {oturus}'),
        ('kiyam', '3. ve 4. rekat', '3-4. rekat',
         f'Tekbirle 3. rekata kalkılır. Farzın 3. ve 4. rekatlarında sadece {B("Besmele")} ve {B("Fâtiha")} okunur, sûre eklenmez. '
         'Rükû ve iki secde aynı şekilde yapılır.'),
        ('oturus', 'Son oturuş', '4. rekat',
         f'4. rekatın ikinci secdesinden sonra oturulur. Okunur: {B("Ettehiyyâtü")}, {B("Allâhümme salli")}, {B("Allâhümme bârik")} ve {B("Rabbenâ")} duaları.'),
        ('selam', 'Selam', '',
         f'Baş önce sağa çevrilerek {B("“Esselâmü aleyküm ve rahmetullâh”")} denir, sonra sola çevrilerek aynısı söylenir. Böylece namaz tamamlanır.'),
        ('dua', 'Tesbihat ve dua', 'namazdan sonra',
         f'3 kez {B("İstiğfar")}, {B("Allâhümme ente’s-selâm")} ve {B("Âyete’l-Kürsî")} okunur. 33 kez {B("Sübhânallâh")}, 33 kez {B("Elhamdülillâh")}, 33 kez {B("Allâhu ekber")} denir; {B("Tevhid")} ile 100’e tamamlanır. Ardından dua edilir.'),
    ]


HARITA = [
    ('1', 'Sübhâneke · Eûzü–Besmele · Fâtiha · sûre'),
    ('2', 'Besmele · Fâtiha · sûre', 'İlk oturuş: Ettehiyyâtü'),
    ('3', 'Besmele · Fâtiha'),
    ('4', 'Besmele · Fâtiha', 'Son oturuş: Ettehiyyâtü · Salli · Bârik · Rabbenâ → Selam'),
]


def html(g):
    t = TEMA[g]
    fonts = f'file://{KOK}/fonts/'
    kart = ''
    for i, (poz, baslik, etiket, metin) in enumerate(adimlar(g), 1):
        et = f'<span class="et">{etiket}</span>' if etiket else ''
        kart += f'''<div class="adim"><div class="fig">{figur(g, poz)}</div><div class="tx">
<div class="bas"><span class="no">{i}</span><h3>{baslik}</h3>{et}</div><p>{metin}</p></div></div>'''
    harita = ''
    for r in HARITA:
        alt = f'<small>{r[2]}</small>' if len(r) > 2 else ''
        harita += f'<div class="rk"><span class="rn">{r[0]}.</span><div><span>{r[1]}</span>{alt}</div></div>'
    return f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>
@font-face{{font-family:Nunito;font-weight:400;src:url({fonts}nunito-latin-400-normal.woff2)}}
@font-face{{font-family:Nunito;font-weight:400;src:url({fonts}nunito-latin-ext-400-normal.woff2);unicode-range:U+0100-024F,U+1E00-1EFF}}
@font-face{{font-family:Nunito;font-weight:700;src:url({fonts}nunito-latin-700-normal.woff2)}}
@font-face{{font-family:Nunito;font-weight:700;src:url({fonts}nunito-latin-ext-700-normal.woff2);unicode-range:U+0100-024F,U+1E00-1EFF}}
@font-face{{font-family:Nunito;font-weight:800;src:url({fonts}nunito-latin-800-normal.woff2)}}
@font-face{{font-family:Nunito;font-weight:800;src:url({fonts}nunito-latin-ext-800-normal.woff2);unicode-range:U+0100-024F,U+1E00-1EFF}}
@font-face{{font-family:Cormorant;font-weight:700;src:url({fonts}cormorant-garamond-latin-700-normal.woff2)}}
@font-face{{font-family:Cormorant;font-weight:700;src:url({fonts}cormorant-garamond-latin-ext-700-normal.woff2);unicode-range:U+0100-024F,U+1E00-1EFF}}
*{{box-sizing:border-box}}
body{{margin:0;width:540px;background:{t["bg"]};font-family:Nunito,sans-serif;color:{t["ink"]}}}
.w{{padding:26px 18px 22px}}
.top{{text-align:center;padding:4px 0 14px}}
.mk{{font-size:12px;font-weight:800;letter-spacing:.14em;color:{t["acc"]}}}
h1{{font-family:Cormorant,serif;font-weight:700;font-size:44px;line-height:1.02;margin:6px 0 6px}}
.sub{{font-size:15px;font-weight:700;color:{t["soft"]};margin:0}}
.pill{{display:inline-block;margin-top:10px;background:{t["acc"]};color:#fff;font-weight:800;font-size:13px;padding:5px 14px;border-radius:99px}}
.adim{{display:flex;gap:10px;align-items:center;background:{t["card"]};border:1px solid {t["line"]};border-radius:20px;padding:8px 12px 8px 6px;margin-top:8px}}
.fig{{flex:none;width:104px;height:104px;background:{t["acc2"]};border-radius:16px}}
.fig svg{{width:104px;height:104px;display:block}}
.tx{{min-width:0}}
.bas{{display:flex;align-items:center;gap:7px;flex-wrap:wrap}}
.no{{flex:none;width:22px;height:22px;border-radius:50%;background:{t["acc"]};color:#fff;font-size:12px;font-weight:800;display:flex;align-items:center;justify-content:center}}
h3{{margin:0;font-size:16px;font-weight:800}}
.et{{font-size:11px;font-weight:800;color:{t["acc"]};border:1.5px solid {t["acc"]};border-radius:99px;padding:0 7px;line-height:17px}}
p{{margin:4px 0 0;font-size:12.6px;line-height:1.42;color:{t["ink"]}}}
p b{{font-weight:800}}
.hr{{background:{t["card"]};border:1px solid {t["line"]};border-radius:20px;padding:12px 14px;margin-top:14px}}
.hr h2{{font-family:Cormorant,serif;font-size:26px;margin:0 0 6px;font-weight:700}}
.rk{{display:flex;gap:10px;align-items:flex-start;padding:6px 0;border-top:1px dashed {t["line"]};font-size:13px;line-height:1.35}}
.rk:first-of-type{{border-top:0}}
.rn{{flex:none;font-weight:800;color:{t["acc"]};width:24px}}
.rk span{{font-weight:700}}
.rk small{{display:block;font-size:12px;color:{t["soft"]};font-weight:700;margin-top:2px}}
.ft{{text-align:center;font-size:11.5px;line-height:1.45;color:{t["soft"]};margin-top:14px;font-weight:700}}
.ft b{{color:{t["acc"]};font-weight:800}}
</style></head><body><div class="w">
<div class="top"><div class="mk">{t["marka"]}</div><h1>Namaz Nasıl Kılınır?</h1>
<p class="sub">4 rekatlı farz namaz · örnek: öğle namazının farzı</p><span class="pill">{t["kim"]}</span></div>
{kart}
<div class="hr"><h2>Dört rekatta neler okunur?</h2>{harita}</div>
<div class="ft">Hanefi mezhebine ve Diyanet İşleri Başkanlığı'nın namaz ilmihaline göre hazırlanmıştır.<br>
Duaların tam metinleri uygulamanın Dualar bölümündedir.<br><b>namazbahcesi.com</b></div>
</div></body></html>'''


def parca(g):
    """Uygulamadaki 'Nasıl kılınır?' bölümünün HTML'i (resimdeki içerikle aynı)."""
    kim = 'kadınlara' if g == 'kadin' else 'erkeklere'
    li = ''
    for i, (poz, baslik, etiket, metin) in enumerate(adimlar(g), 1):
        et = f'<span class="net">{etiket}</span>' if etiket else ''
        if poz == 'dua':
            metin += ' Metinleri <a href="#dualar">Dualar → Tesbihat</a> bölümündedir.'
        li += (f'<li><div class="nfig">{figur(g, poz).replace(' xmlns="http://www.w3.org/2000/svg"', '')}</div><div>'
               f'<div class="nbas"><span class="nno">{i}</span><b>{baslik}</b>{et}</div><p>{metin}</p></div></li>\n')
    har = ''.join(f'<div class="rk"><span class="rn">{r[0]}.</span><div><span>{r[1]}</span>'
                  + (f'<small>{r[2]}</small>' if len(r) > 2 else '') + '</div></div>' for r in HARITA)
    return f"""<!--NASIL:BAS-->
  <div class="card" id="r-resim">
    <h3>Namaz nasıl kılınır?</h3>
    <p class="small muted">4 rekatlı farz namaz, örnek: öğle namazının farzı. Duruşlar {kim} göre anlatılmıştır. Duaların metinleri "Dualar" sekmesindedir.</p>
    <div class="row"><button class="btn rsave" type="button">Resim olarak kaydet</button></div>
    <ol class="nadim" id="r-kilinis">
{li}    </ol>
    <div class="nhar"><h4>Dört rekatta neler okunur?</h4>{har}</div>
    <div class="row"><button class="btn rsave" type="button">Resim olarak kaydet</button></div>
    <p class="small muted">Telefonda açılan menüden "Resmi Kaydet"i seçerek resmi galerine ekleyebilirsin.</p>
  </div>
<!--NASIL:SON-->"""


def uygulamaya_yaz():
    import re
    for g in ('kadin', 'erkek'):
        f = os.path.join(KOK, g, 'index.html')
        t = open(f, encoding='utf-8').read()
        t2 = re.sub(r'<!--NASIL:BAS-->.*?<!--NASIL:SON-->', lambda m: parca(g), t, flags=re.S)
        assert t2 != t or parca(g) in t, g + ': işaretler bulunamadı'
        open(f, 'w', encoding='utf-8').write(t2)


def uret(goster=False):
    from playwright.sync_api import sync_playwright
    out = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for g in ('kadin', 'erkek'):
            h = f'/tmp/rehber_{g}.html'
            open(h, 'w').write(html(g))
            pg = b.new_page(viewport={'width': 540, 'height': 800}, device_scale_factor=2)
            pg.goto('file://' + h)
            pg.evaluate('document.fonts.ready')
            pg.wait_for_timeout(300)
            hedef = os.path.join(KOK, g, 'namaz-kilinisi.png')
            pg.screenshot(path=hedef, full_page=True)
            out.append(hedef)
        b.close()
    return out


if __name__ == '__main__':
    uygulamaya_yaz()
    for f in uret():
        print(f, os.path.getsize(f) // 1024, 'KB')
