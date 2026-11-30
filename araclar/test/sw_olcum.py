# Kullanım: python3 measure.py <repo_dir> <port>
import sys,shutil,os,subprocess,time,re
from playwright.sync_api import sync_playwright
src,port=sys.argv[1],int(sys.argv[2])
APP=sys.argv[3] if len(sys.argv)>3 else 'kadin'
TK={'kadin':'kadin','erkek':'erkek','cocuk/kiz':'cocukkiz','cocuk/erkek':'cocukerkek'}[APP]
KEY={'kadin':'namazBahcem40_v1','erkek':'namazFidanim40_v1','cocuk/kiz':'namazMinikBahcem40_v1','cocuk/erkek':'namazMinikFidanim40_v1'}[APP]
d='/tmp/swt/site'; shutil.rmtree(d,ignore_errors=True); shutil.copytree(src,d,ignore=shutil.ignore_patterns('.git','onizleme'))
for f in ('index.html','kadin/index.html','erkek/index.html','cocuk/kiz/index.html','cocuk/erkek/index.html'):
    p=os.path.join(d,f); s=open(p).read().replace("location.protocol==='https:'","true"); open(p,'w').write(s)
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));import csp as _csp
for f in ('index.html','kadin/index.html','erkek/index.html','cocuk/kiz/index.html','cocuk/erkek/index.html'): _csp.yenile(os.path.join(d,f))
log=open('/tmp/swt/log.txt','w')
srv=subprocess.Popen(['python3','/tmp/swt/srv.py',d,str(port)],stderr=log,stdout=log); time.sleep(1)
def reqs(): 
    log.flush(); L=[l for l in open('/tmp/swt/log.txt') if '"GET' in l]; return L
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':390,'height':844})
    ctx.add_init_script("try{localStorage.setItem('namazTanitim_"+TK+"','1')}catch(e){}")
    pg=ctx.new_page(); n0=len(reqs())
    pg.goto(f'http://localhost:{port}/{APP}/index.html#dualar'); pg.wait_for_timeout(2500)
    pg.get_by_role('button',name='Sûreler').click(); pg.wait_for_timeout(1500)
    n1=len(reqs()); print('1. açılış: sunucuya giden istek',n1-n0)
    sw=pg.evaluate("navigator.serviceWorker.controller?'aktif':'yok'")
    pg.reload(); pg.wait_for_timeout(2500); n2=len(reqs()); print('2. açılış (SW',sw+'): istek',n2-n1)
    for l in reqs()[n1:n2]: print('   ',l.strip())
    pg.close(); pg=ctx.new_page(); pg.goto(f'http://localhost:{port}/{APP}/index.html#dualar'); pg.wait_for_timeout(2500)
    pg.get_by_role('button',name='Sûreler').click(); pg.wait_for_timeout(1500)
    n3=len(reqs()); print('3. açılış (yeni sekme, Sureler dahil): istek',n3-n2)
    for l in reqs()[n2:n3]: print('   ',l.strip())
    ctx.set_offline(True); pg2=ctx.new_page()
    try:
        pg2.goto(f'http://localhost:{port}/{APP}/index.html#dualar');pg2.wait_for_timeout(800);pg2.get_by_role('button',name='Sûreler').click(); pg2.wait_for_timeout(1500)
        print('çevrimdışı açılış:', pg2.title(), '| Arapça yazı tipi:', pg2.evaluate("document.fonts.check('16px \"Noto Naskh Arabic\"','ب')"))
    except Exception as e: print('çevrimdışı HATA',e)
    b.close()
srv.terminate()
