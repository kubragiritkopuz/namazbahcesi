import re,shutil,os
SRC='/home/claude/namazbahcesi';OUT='/tmp/oniz'
shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT+'/kadin');os.makedirs(OUT+'/erkek')
for d in ['','kadin/','erkek/']:
    for fn in os.listdir(SRC+'/'+d if d else SRC):
        if fn.endswith(('.png','.jpg')): shutil.copy(f'{SRC}/{d}{fn}',f'{OUT}/{d}{fn}')
    shutil.copy(f'{SRC}/{d}index.html',f'{OUT}/{d}index.html')
shutil.copytree(SRC+'/fonts',OUT+'/fonts')
s404=open(SRC+'/404.html').read().replace('href="/','href="/onizleme/').replace('src="/','src="/onizleme/')
open(OUT+'/404.html','w').write(s404)
RIB='''<div id="onizRib" style="position:sticky;top:0;z-index:50;background:#2e2a26;color:#fff;font:700 13px system-ui,sans-serif;display:flex;justify-content:space-between;align-items:center;gap:8px;padding:8px 12px">
<span>ÖNİZLEME · gerçek verilerin etkilenmez</span>
<button type="button" id="onizSifirla" style="background:#fff;color:#2e2a26;border:0;border-radius:999px;font:800 12px system-ui;padding:6px 12px;min-height:32px">Sıfırla</button>
</div>
<script>document.getElementById('onizSifirla').addEventListener('click',function(){try{Object.keys(localStorage).filter(function(k){return k.indexOf('oniz_')===0}).forEach(function(k){localStorage.removeItem(k)})}catch(e){};location.href='/onizleme/index.html?r='+Date.now()+'#sec'})</script>'''
for d in ['','kadin/','erkek/']:
    f=f'{OUT}/{d}index.html';s=open(f).read()
    for k in ['namazBahcem40_v1','namazFidanim40_v1','namazSecim','namazTanitim_','namazAktif_','namazTasindi']:
        s=s.replace("'"+k,"'oniz_"+k)
    s=re.sub(r'<script data-goatcounter=[^>]*></script>\n?','',s)
    s=re.sub(r'<link rel="manifest"[^>]*>\n?','',s)
    s=s.replace("navigator.serviceWorker.register('sw.js')","Promise.resolve()")
    s=s.replace('<meta charset="utf-8">','<meta charset="utf-8">\n<meta name="robots" content="noindex,nofollow">',1)
    s=s.replace('<title>','<title>ÖNİZLEME · ',1)
    s=s.replace('<body>\n','<body>\n'+RIB+'\n',1)
    i=s.index('</head>');s=s[:i].replace('https://namazbahcesi.com/','https://namazbahcesi.com/onizleme/')+s[i:]  # HEADFIX
    assert 'data-goatcounter' not in s
    open(f,'w').write(s)
print('built')

import sys;sys.path.insert(0,SRC+'/araclar');import csp as csp_yenile
for d in ['','kadin/','erkek/']: csp_yenile.yenile(f'{OUT}/{d}index.html')
print('csp ok')
