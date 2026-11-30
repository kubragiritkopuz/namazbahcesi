import re,shutil,os
SRC='/home/claude/namazbahcesi';OUT='/tmp/oniz'
shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT+'/kadin');os.makedirs(OUT+'/erkek');os.makedirs(OUT+'/cocuk/kiz');os.makedirs(OUT+'/cocuk/erkek')
for d in ['','kadin/','erkek/','cocuk/kiz/','cocuk/erkek/']:
    for fn in os.listdir(SRC+'/'+d if d else SRC):
        if fn.endswith(('.png','.jpg')): shutil.copy(f'{SRC}/{d}{fn}',f'{OUT}/{d}{fn}')
    shutil.copy(f'{SRC}/{d}index.html',f'{OUT}/{d}index.html')
shutil.copytree(SRC+'/fonts',OUT+'/fonts')
s404=open(SRC+'/404.html').read().replace('href="/','href="/onizleme/').replace('src="/','src="/onizleme/')
open(OUT+'/404.html','w').write(s404)
SIF="<script>document.getElementById('onizSifirla').addEventListener('click',function(){try{Object.keys(localStorage).filter(function(k){return k.indexOf('oniz_')===0}).forEach(function(k){localStorage.removeItem(k)})}catch(e){};location.href='/onizleme/index.html?r='+Date.now()+'#sec'})</script>"
KART='''<div class="card" id="onizKart"><h3>Önizleme sürümü</h3><p class="small muted">Bu test sürümüdür; buradaki işaretlemeler gerçek uygulamadaki verilerini etkilemez. Testi baştan almak için sıfırla: tanıtım ve kurulum yeniden açılır.</p><button class="btn ghost" type="button" id="onizSifirla">Önizlemeyi sıfırla</button></div>'''+SIF
ALT='''<p style="text-align:center;font:600 12px system-ui,sans-serif;color:#8a7f76;margin:18px 0 8px">Önizleme sürümü · <button type="button" id="onizSifirla" style="background:none;border:0;color:inherit;text-decoration:underline;font:inherit;cursor:pointer;padding:4px">Sıfırla</button></p>'''+SIF
for d in ['','kadin/','erkek/','cocuk/kiz/','cocuk/erkek/']:
    f=f'{OUT}/{d}index.html';s=open(f).read()
    for k in ['namazBahcem40_v1','namazFidanim40_v1','namazMinikBahcem40_v1','namazMinikFidanim40_v1','namazSecim','namazTanitim_','namazAktif_','namazTasindi']:
        s=s.replace("'"+k,"'oniz_"+k)
    s=re.sub(r'<script data-goatcounter=[^>]*></script>\n?','',s)
    s=re.sub(r'<link rel="manifest"[^>]*>\n?','',s)
    s=s.replace("navigator.serviceWorker.register('sw.js')","Promise.resolve()")
    s=s.replace('<meta charset="utf-8">','<meta charset="utf-8">\n<meta name="robots" content="noindex,nofollow">',1)
    s=s.replace('<title>','<title>ÖNİZLEME · ',1)
    if d: 
        assert '<div class="card" id="kaynaklar">' in s
        s=s.replace('<div class="card" id="kaynaklar">',KART+'\n  <div class="card" id="kaynaklar">',1)
    else:
        s=s.replace('</body>',ALT+'\n</body>',1)
    i=s.index('</head>');s=s[:i].replace('https://namazbahcesi.com/','https://namazbahcesi.com/onizleme/')+s[i:]  # HEADFIX
    assert 'data-goatcounter' not in s
    open(f,'w').write(s)
print('built')

import sys;sys.path.insert(0,SRC+'/araclar');import csp as csp_yenile
for d in ['','kadin/','erkek/','cocuk/kiz/','cocuk/erkek/']: csp_yenile.yenile(f'{OUT}/{d}index.html')
print('csp ok')
