# Kullanım: python3 cls.py <repo_dir> <port>  -> SW aktifken 3. açılışta yazı tipi kayması ölçümü
import sys,shutil,os,subprocess,time
from playwright.sync_api import sync_playwright
src,port=sys.argv[1],int(sys.argv[2])
APP=sys.argv[3] if len(sys.argv)>3 else 'kadin'
TK={'kadin':'kadin','erkek':'erkek','cocuk/kiz':'cocukkiz','cocuk/erkek':'cocukerkek'}[APP]
KEY={'kadin':'namazBahcem40_v1','erkek':'namazFidanim40_v1','cocuk/kiz':'namazMinikBahcem40_v1','cocuk/erkek':'namazMinikFidanim40_v1'}[APP]
d='/tmp/swt/site2'; shutil.rmtree(d,ignore_errors=True); shutil.copytree(src,d,ignore=shutil.ignore_patterns('.git','onizleme'))
for f in ('index.html','kadin/index.html','erkek/index.html','cocuk/kiz/index.html','cocuk/erkek/index.html'):
    p=os.path.join(d,f); s=open(p).read().replace("location.protocol==='https:'","true"); open(p,'w').write(s)
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));import csp as _csp
for f in ('index.html','kadin/index.html','erkek/index.html','cocuk/kiz/index.html','cocuk/erkek/index.html'): _csp.yenile(os.path.join(d,f))
srv=subprocess.Popen(['python3','/tmp/swt/srv.py',d,str(port)],stderr=subprocess.DEVNULL); time.sleep(1)
OBS="""window.__cls=0;window.__fb=[];new PerformanceObserver(l=>{for(const e of l.getEntries())window.__cls+=e.value}).observe({type:'layout-shift',buffered:true});
const t0=performance.now();const chk=()=>{const b=document.body;if(b){const ok=document.fonts.check('16px Nunito');window.__fb.push([Math.round(performance.now()-t0),ok])}};
document.addEventListener('DOMContentLoaded',chk);requestAnimationFrame(function f(){chk();if(window.__fb.length<40)requestAnimationFrame(f)});
try{localStorage.setItem('namazTanitim_"+TK+"','1');localStorage.setItem('"+KEY+"',JSON.stringify({name:'Test',start:'2026-11-20',days:{},len:40}))}catch(e){}"""
OBS=OBS.replace('"+TK+"',TK).replace('"+KEY+"',KEY)
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':390,'height':844}); ctx.add_init_script(OBS)
    for i in range(3):
        pg=ctx.new_page(); pg.goto(f'http://localhost:{port}/{APP}/index.html'); pg.wait_for_timeout(2500)
        if i<2: pg.close()
    cdp=ctx.new_cdp_session(pg); cdp.send('Network.enable'); cdp.send('Network.emulateNetworkConditions',{'offline':False,'latency':300,'downloadThroughput':200000,'uploadThroughput':100000})
    res=[]
    for i in range(3):
        pg.reload(); pg.wait_for_timeout(3000)
        fb=pg.evaluate('window.__fb'); first_ok=next((t for t,ok in fb if ok),None); fallback_frames=sum(1 for t,ok in fb if not ok)
        res.append((round(pg.evaluate('window.__cls'),4),fallback_frames,first_ok))
    print('CLS, yedek-yazı-tipli kare sayısı, Nunito hazır (ms):',res)
    b.close()
srv.terminate()
