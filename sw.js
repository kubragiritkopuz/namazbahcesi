const C='namaz-takibi-kok-v10';
const S='namaz-statik-v1';
const F=['./','./index.html','./manifest.webmanifest','./icon-192.png','./icon-512.png','./apple-touch-icon.png'];
const STATIK=/\.(?:woff2|png|jpe?g|svg|ico)$/i;
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(F)));self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C&&(x.startsWith('namaz-takibi-kok')||/^namaz-bahcem-v\d/.test(x))).map(x=>caches.delete(x)))));self.clients.claim()});
self.addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);if(q.method!=='GET'||u.origin!==self.location.origin||u.pathname.includes('/kadin/')||u.pathname.includes('/erkek/'))return;
if(STATIK.test(u.pathname)){e.respondWith(caches.open(S).then(c=>c.match(q).then(h=>h||fetch(q).then(r=>{if(r.ok)c.put(q,r.clone());return r}))));return}
e.respondWith(new Promise(res=>{let bitti=false;const ver=r=>{if(!bitti){bitti=true;res(r)}};
const yedek=()=>caches.match(q,{ignoreSearch:true}).then(h=>h||caches.match('./index.html'));
const t=setTimeout(()=>{caches.match(q,{ignoreSearch:true}).then(h=>{if(h)ver(h)})},4000);
fetch(q).then(r=>{clearTimeout(t);if(r.ok){const cp=r.clone();caches.open(C).then(c=>c.put(q,cp)).catch(()=>{})}ver(r)}).catch(()=>{clearTimeout(t);ver(yedek())})}))});
