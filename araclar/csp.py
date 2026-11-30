#!/usr/bin/env python3
"""Sayfa içi <script> bloklarının SHA-256 parmak izlerini hesaplayıp CSP meta etiketini yeniler.
Kullanım: python3 araclar/csp.py [dosya ...]   (dosya verilmezse index.html, kadin/, erkek/, cocuk/kiz/, cocuk/erkek/ index.html ve tasi.html)
Sayfadaki JavaScript her değiştiğinde yayından önce ÇALIŞTIRILMALI; yoksa tarayıcı kodu engeller ve sayfa boş kalır."""
import re,sys,hashlib,base64,os
POL=("default-src 'self'; script-src 'self' https://gc.zgo.at {H}; style-src 'self' 'unsafe-inline'; "
     "img-src 'self' data: blob: https://namazbahcem.goatcounter.com; font-src 'self'; "
     "connect-src 'self' https://api.web3forms.com https://namazbahcem.goatcounter.com; "
     "manifest-src 'self'; worker-src 'self'; object-src 'none'; base-uri 'none'; form-action 'self'")
def yenile(f):
    s=open(f,encoding='utf-8').read()
    hs=[]
    for m in re.finditer(r'<script(?P<a>[^>]*)>(?P<b>.*?)</script>',s,re.S):
        a=m.group('a')
        if 'src=' in a or 'application/ld+json' in a: continue
        hs.append("'sha256-"+base64.b64encode(hashlib.sha256(m.group('b').encode('utf-8')).digest()).decode()+"'")
    meta='<meta http-equiv="Content-Security-Policy" content="'+POL.format(H=' '.join(hs))+'">'
    if 'http-equiv="Content-Security-Policy"' in s:
        s=re.sub(r'<meta http-equiv="Content-Security-Policy" content="[^"]*">',meta,s,count=1)
    else:
        s=s.replace('<meta charset="utf-8">','<meta charset="utf-8">\n'+meta+'\n<meta name="referrer" content="strict-origin-when-cross-origin">',1)
    open(f,'w',encoding='utf-8').write(s)
    print(f,len(hs),'betik parmak izi')
def kontrol(f):
    s=open(f,encoding='utf-8').read(); once=re.search(r'<meta http-equiv="Content-Security-Policy" content="([^"]*)">',s).group(1)
    import tempfile,shutil; t=tempfile.mktemp(); shutil.copy(f,t); yenile(t); sonra=re.search(r'<meta http-equiv="Content-Security-Policy" content="([^"]*)">',open(t,encoding='utf-8').read()).group(1); os.remove(t)
    return once==sonra
if __name__=='__main__':
    a=sys.argv[1:]; kont='--kontrol' in a; a=[x for x in a if x!='--kontrol']
    fs=a or ['index.html','kadin/index.html','erkek/index.html','cocuk/kiz/index.html','cocuk/erkek/index.html','tasi.html']
    if kont:
        bad=[f for f in fs if not kontrol(f)]
        print('CSP parmak izleri GÜNCEL' if not bad else 'CSP parmak izleri ESKİ: '+', '.join(bad)+'  -> python3 araclar/csp.py çalıştır'); sys.exit(1 if bad else 0)
    for f in fs: yenile(f)
