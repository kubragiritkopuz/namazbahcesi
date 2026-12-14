# -*- coding: utf-8 -*-
"""Çocuk sürümlerini yetişkin sürümlerinden üretir.
  kadin/  ->  cocuk/kiz/    (Minik Bahçem)
  erkek/  ->  cocuk/erkek/  (Minik Fidanım)
Yetişkin sürümde bir değişiklik yapınca bu dosyayı yeniden çalıştır, sonra araclar/csp.py.
Her değişiklik kontrol edilir; yetişkin sürümde aranan metin değişmişse betik durur ve hangisi olduğunu söyler.
Kullanım: python3 araclar/cocuk_uret.py"""
import os, re, shutil, json

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def R(t, a, b, n=1, ad=''):
    c = t.count(a)
    if n == 'all':
        assert c >= 1, f'[{ad}] bulunamadı: {a[:90]!r}'
        return t.replace(a, b)
    assert c == n, f'[{ad}] {c} kez bulundu ({n} bekleniyordu): {a[:90]!r}'
    return t.replace(a, b)


def blok(t, bas, son, yeni, ad=''):
    i = t.index(bas); j = t.index(son, i)
    return t[:i] + yeni + t[j:]


# --------------------------------------------------------------- misafir çizimleri (48x48)
G = {
    'kelebek': '<ellipse cx="15" cy="17" rx="11" ry="9" fill="#b48ad9"/><ellipse cx="33" cy="17" rx="11" ry="9" fill="#b48ad9"/><ellipse cx="16" cy="31" rx="8" ry="7" fill="#ec6f96"/><ellipse cx="32" cy="31" rx="8" ry="7" fill="#ec6f96"/><rect x="22.5" y="12" width="3" height="26" rx="1.5" fill="#4a3540"/><path d="M23 12 L19 6 M25 12 L29 6" stroke="#4a3540" stroke-width="1.6" stroke-linecap="round"/>',
    'ugur': '<circle cx="24" cy="27" r="14" fill="#e8504a"/><path d="M24 13 V41" stroke="#3a2a2a" stroke-width="2"/><circle cx="24" cy="13" r="6" fill="#3a2a2a"/><g fill="#3a2a2a"><circle cx="17" cy="24" r="2.6"/><circle cx="31" cy="24" r="2.6"/><circle cx="18" cy="33" r="2.4"/><circle cx="30" cy="33" r="2.4"/></g>',
    'ari': '<ellipse cx="18" cy="16" rx="7" ry="9" fill="#cfe6f5"/><ellipse cx="30" cy="16" rx="7" ry="9" fill="#cfe6f5"/><ellipse cx="24" cy="29" rx="13" ry="10" fill="#f6c445"/><path d="M19 20 V38 M26 19 V39" stroke="#4a3540" stroke-width="3"/>',
    'kus': '<circle cx="22" cy="27" r="13" fill="#7cc0e8"/><circle cx="29" cy="20" r="7" fill="#7cc0e8"/><path d="M36 20 L42 22 L36 24Z" fill="#f2a93b"/><circle cx="31" cy="18" r="1.6" fill="#3d2a31"/>',
    'tavsan': '<ellipse cx="17" cy="11" rx="4" ry="11" fill="#efe6df" transform="rotate(-12 17 11)"/><ellipse cx="29" cy="11" rx="4" ry="11" fill="#efe6df" transform="rotate(12 29 11)"/><ellipse cx="17" cy="11" rx="1.8" ry="7" fill="#f4b6c4" transform="rotate(-12 17 11)"/><ellipse cx="29" cy="11" rx="1.8" ry="7" fill="#f4b6c4" transform="rotate(12 29 11)"/><ellipse cx="25" cy="35" rx="14" ry="10" fill="#e6dcd3"/><circle cx="23" cy="25" r="9" fill="#efe6df"/><circle cx="38" cy="36" r="4" fill="#ffffff"/><circle cx="20" cy="24" r="1.5" fill="#3d2a31"/><circle cx="26" cy="24" r="1.5" fill="#3d2a31"/><ellipse cx="23" cy="28" rx="1.6" ry="1.2" fill="#e8768f"/>',
    'tavus': '<g fill="#7cc0e8"><circle cx="10" cy="22" r="6"/><circle cx="16" cy="12" r="6"/><circle cx="26" cy="8" r="6"/><circle cx="36" cy="12" r="6"/><circle cx="41" cy="22" r="6"/></g><g fill="#3e8f8a"><circle cx="10" cy="22" r="2.4"/><circle cx="16" cy="12" r="2.4"/><circle cx="26" cy="8" r="2.4"/><circle cx="36" cy="12" r="2.4"/><circle cx="41" cy="22" r="2.4"/></g><path d="M10 24 Q24 14 40 24 L30 36 L18 36Z" fill="#9fd4c6"/><ellipse cx="24" cy="34" rx="6" ry="8" fill="#2f7fc1"/><circle cx="24" cy="24" r="4.5" fill="#2f7fc1"/><path d="M24 19 L24 15 M22 16 L26 16" stroke="#2f7fc1" stroke-width="1.6" stroke-linecap="round"/><path d="M28 24 L31 25 L28 26Z" fill="#f2a93b"/>',
    'serce': '<circle cx="22" cy="28" r="13" fill="#b07a4a"/><circle cx="30" cy="20" r="8" fill="#b07a4a"/><path d="M37 20 L44 22 L37 24Z" fill="#ef8f2f"/><circle cx="32" cy="18" r="1.8" fill="#263a2b"/><path d="M12 28 C18 23 26 25 28 32 C21 34 15 33 12 28Z" fill="#8a5a33"/><circle cx="22" cy="33" r="5" fill="#f0dcc0"/>',
    'sincap': '<path d="M30 40 C44 38 46 20 38 10 C34 16 36 24 30 28Z" fill="#c8733a"/><ellipse cx="22" cy="32" rx="10" ry="9" fill="#d9874a"/><circle cx="16" cy="20" r="7" fill="#d9874a"/><path d="M12 14 L13 9 L17 13Z" fill="#c8733a"/><circle cx="14" cy="19" r="1.6" fill="#263a2b"/><ellipse cx="20" cy="34" rx="5" ry="4" fill="#f0d2b0"/>',
    'yuva': '<path d="M8 26 C10 40 38 40 40 26Z" fill="#a8743f"/><path d="M8 26 C16 30 32 30 40 26" stroke="#8a5a33" stroke-width="3" fill="none"/><g fill="#cfe6f5"><ellipse cx="18" cy="24" rx="5" ry="6"/><ellipse cx="25" cy="23" rx="5" ry="6"/><ellipse cx="32" cy="24" rx="5" ry="6"/></g>',
    'baykus': '<ellipse cx="24" cy="28" rx="14" ry="15" fill="#9a7a55"/><path d="M12 14 L16 20 M36 14 L32 20" stroke="#7a5c3a" stroke-width="3" stroke-linecap="round"/><circle cx="18" cy="24" r="5.5" fill="#fff6dc"/><circle cx="30" cy="24" r="5.5" fill="#fff6dc"/><circle cx="18" cy="24" r="2.2" fill="#263a2b"/><circle cx="30" cy="24" r="2.2" fill="#263a2b"/><path d="M22 29 L24 33 L26 29Z" fill="#ef8f2f"/>',
    'orman': '<path d="M14 8 L24 26 H4Z" fill="#3f9b5c"/><path d="M34 6 L46 28 H22Z" fill="#2f7d4a"/><path d="M24 16 L36 38 H12Z" fill="#4fae62"/><rect x="22" y="38" width="4" height="6" fill="#8a6a3d"/>',
}

AYAR = {
    'kiz': dict(
        src='kadin', dst='cocuk/kiz', ad='Minik Bahçem', eski='Namaz Bahçem', yol='Bahçe yolun', birim='taş',
        K='namazMinikBahcem40_v1', Kold='namazBahcem40_v1', intro='namazTanitim_cocukkiz', aktif='namazAktif_cocukkiz',
        gcp='cocuk-kiz/', gct='Kız çocuk · ', gcold="'kadin/'", gctold="'Kadın · '",
        cache='namaz-minik-bahcem', cacheold='namaz-bahcem-kadin',
        title='Minik Bahçem – Kız Çocuklar İçin Namaz Takibi',
        desc='Kız çocuklar için ücretsiz namaz takip uygulaması: beş vakti işaretle, bahçe yolunda her gün bir taşa çiçek dikilsin, yolda misafirler gelsin. Dualar, sûreler ve tesbihat bir arada.',
        misafir=[('kelebek', 'Kelebek', '5 gün seri'), ('ugur', 'Uğur böceği', '10 çiçek'), ('ari', 'Arı', '20 çiçek'),
                 ('kus', 'Kuş', '30 çiçek'), ('tavsan', 'Tavşan', '40 çiçek')],
        harita=dict(bg='#eaf6e6', yol='#f6e6d6', cizgi='#e9cdb5', taslar='#fbf6f1', ring='#f3d6de', ring2='#ecdfd4',
                    bugun='#b0476b', mil='#f2a93b', renk=['#ec6f96', '#b48ad9', '#f4889a', '#f2a93b'], no='#a08a90'),
        bas='{ad}, her gün bir taş ilerliyorsun. {L} çiçek açınca tavşan bahçene gelir.',
        bugun='Bugün {n}. taştasın', eksik='{x} vakit daha, sonra taşına çiçek dikilir.', tamam='Bugünün çiçeği dikildi! Sünnetleri de kılarsan daha gür açar.', tam4='Bugünün çiçeği gür açtı!',
        s1='taşa çiçek dikildi', s2='taş kaldı', misbas='Bahçeme gelen misafirler',
        not_='Çiçek: o gün 5 vakit tamam · Gür çiçek: sünnetler ve vitir de tamam · Tomurcuk ve filiz: biraz eksik · Geçmiş günler kaybolmaz, yol sadece ileri gider.',
        paylas='Bahçemi paylaş', yolno='yol',
    ),
    'erkek': dict(
        src='erkek', dst='cocuk/erkek', ad='Minik Fidanım', eski='Namaz Fidanım', yol='Orman yolun', birim='adım',
        K='namazMinikFidanim40_v1', Kold='namazFidanim40_v1', intro='namazTanitim_cocukerkek', aktif='namazAktif_cocukerkek',
        gcp='cocuk-erkek/', gct='Erkek çocuk · ', gcold="'erkek/'", gctold="'Erkek · '",
        cache='namaz-minik-fidanim', cacheold='namaz-fidanim',
        title='Minik Fidanım – Erkek Çocuklar İçin Namaz Takibi',
        desc='Erkek çocuklar için ücretsiz namaz takip uygulaması: beş vakti işaretle, orman yolunda her gün bir adımda ağaç yetişsin, yolda misafirler gelsin. Dualar, sûreler ve tesbihat bir arada.',
        misafir=[('serce', 'Serçe', '5 gün seri'), ('sincap', 'Sincap', '10 ağaç'), ('yuva', 'Kuş yuvası', '20 ağaç'),
                 ('baykus', 'Baykuş', '30 ağaç'), ('orman', 'Orman', '40 ağaç')],
        harita=dict(bg='#dcefd6', yol='#efe3cf', cizgi='#d7c3a3', taslar='#f4f1e8', ring='#cfe3c8', ring2='#e0d8c8',
                    bugun='#2f7d4a', mil='#ef8f2f', renk=['#4fae62', '#3f9b5c', '#62b86a', '#4aa877'], no='#7f8f82'),
        bas='{ad}, her gün bir adım ilerliyorsun. {L} ağaç yetişince ormanın tamamlanır.',
        bugun='Bugün {n}. adımdasın', eksik='{x} vakit daha, sonra buraya ağaç dikilir.', tamam='Bugünün ağacı dikildi! Sünnetleri de kılarsan meyve verir.', tam4='Bugünün ağacı meyve verdi!',
        s1='adımda ağaç yetişti', s2='adım kaldı', misbas='Fidanlığıma gelen misafirler',
        not_='Ağaç: o gün 5 vakit tamam · Meyveli ağaç: sünnetler ve vitir de tamam · Fidan ve filiz: biraz eksik · Geçmiş günler kaybolmaz, yol sadece ileri gider.',
        paylas='Fidanlığımı paylaş', yolno='yol',
    ),
}


def bahce_js(a):
    h = a['harita']
    mis = json.dumps([[m[0], m[1], m[2]] for m in a['misafir']], ensure_ascii=False)
    gl = json.dumps({m[0]: G[m[0]] for m in a['misafir']}, ensure_ascii=False)
    agac = a['src'] == 'erkek'
    tam = ("'<g transform=\"translate('+x+' '+y+') scale(.62)\"><rect x=\"-2.5\" y=\"6\" width=\"5\" height=\"20\" rx=\"2\" fill=\"#8a6a3d\"/>"
           "<circle cx=\"0\" cy=\"-15\" r=\"10\" fill=\"'+c+'\"/><circle cx=\"-12\" cy=\"-5\" r=\"9\" fill=\"'+c+'\"/><circle cx=\"12\" cy=\"-5\" r=\"9\" fill=\"'+c+'\"/>"
           "<circle cx=\"-10\" cy=\"7\" r=\"7.5\" fill=\"'+c+'\"/><circle cx=\"10\" cy=\"7\" r=\"7.5\" fill=\"'+c+'\"/>"
           "<g fill=\"#e2513f\"><circle cx=\"-4\" cy=\"-13\" r=\"2.6\"/><circle cx=\"6\" cy=\"-17\" r=\"2.6\"/><circle cx=\"12\" cy=\"-3\" r=\"2.4\"/></g></g>'") if agac else \
          ("'<g transform=\"translate('+x+' '+y+') scale(.62)\">'+[0,72,144,216,288].map(r=>'<ellipse rx=\"8\" ry=\"12\" cy=\"-12\" fill=\"'+c+'\" transform=\"rotate('+r+')\"/>').join('')+'<circle r=\"6.5\" fill=\"#f6c445\"/></g>'")
    return f'''/* ---------- BAHÇE YOLU (çocuk) ---------- */
const MIS={mis},GL={gl};
function gIcon(id,x,y,s,on){{return '<g transform="translate('+(x-24*s)+' '+(y-24*s)+') scale('+s+')"'+(on?'':' opacity=".35"')+'>'+GL[id]+'</g>'}}
function yolSVG(ch,ci,t,N){{N=N||5;
  const H={json.dumps(h)},P=[];
  for(let i=0;i<ch.length;i++){{const r=Math.floor(i/N),c=i%N,col=r%2?N-1-c:c;P.push({{x:42+col*64,y:50+r*96+(col%2?18:0)}})}}
  const VW=84+64*(N-1),VH=P.length?Math.max.apply(null,P.map(p=>p.y))+52:120,road='M'+P.map(p=>p.x+' '+p.y).join(' L');
  let s='<svg viewBox="0 0 '+VW+' '+VH+'" width="'+VW+'" height="'+VH+'" role="img" aria-label="'+(ci+1)+'. yol: '+ch.filter(x=>x.k<=t&&fc(x.k)===5).length+' {a['birim']} tamamlandı">';
  s+='<rect width="'+VW+'" height="'+VH+'" rx="22" fill="'+H.bg+'"/><path d="'+road+'" fill="none" stroke="'+H.yol+'" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"/><path d="'+road+'" fill="none" stroke="'+H.cizgi+'" stroke-width="2.5" stroke-dasharray="6 9" stroke-linecap="round"/>';
  const M={{9:1,19:2,29:3,39:4}},nf=ch.filter(e=>e.k<=t&&fc(e.k)===5).length;let bug='',roz='';
  ch.forEach((e,i)=>{{const p=P[i],x=p.x,y=p.y,past=e.k<=t,f=past?fc(e.k):0,isT=e.k===t,mi=M[i],R=mi?26:20,c=H.renk[(ci*40+i)%H.renk.length];
    s+='<circle cx="'+x+'" cy="'+y+'" r="'+R+'" fill="'+(past||isT?'#ffffff':H.taslar)+'" stroke="'+(isT?H.bugun:mi?H.mil:past?H.ring:H.ring2)+'" stroke-width="3"/>';
    if(mi)roz+='<circle cx="'+(x+19)+'" cy="'+(y-19)+'" r="15" fill="#fff" stroke="'+H.mil+'" stroke-width="2"/>'+gIcon(MIS[mi][0],x+19,y-19,.5,nf>=mi*10);
    if(past&&stage(e.k)>0)s+=flower(stage(e.k),ci*40+i).replace('<svg ','<svg x="'+(x-18)+'" y="'+(y-26)+'" width="36" height="43" ');
    else if(!past)s+='<text x="'+x+'" y="'+(y+5)+'" text-anchor="middle" font-size="13" font-weight="800" fill="'+H.no+'" font-family="Nunito,sans-serif">'+(i+1)+'</text>';
    if(isT)bug='<g transform="translate('+x+' '+(y-R-16)+')"><rect x="-28" y="-12" width="56" height="22" rx="11" fill="'+H.bugun+'"/><text y="4" text-anchor="middle" font-size="12" font-weight="900" fill="#fff" font-family="Nunito,sans-serif">Bugün</text></g>';
  }});
  return s+roz+bug+'</svg>';
}}
function renderBahce(){{
  const el=document.getElementById('v-bahce');
  if(!S){{el.innerHTML=setupHTML();bindSetup();return}}
  const C=camp(),t=today(),slots=C.filter(x=>!x.oz),past=slots.filter(x=>x.k<=t);
  const done=past.filter(x=>fc(x.k)===5).length,kalan=slots.filter(x=>x.k>t).length;
  const oz=C.filter(x=>x.oz).length,last=C[C.length-1].k;
  const chunks=[];for(let q=0;q<slots.length;q+=40)chunks.push(slots.slice(q,q+40));
  let cur=chunks.findIndex(ch=>ch.some(x=>x.k>=t));if(cur<0)cur=chunks.length-1;
  const reach=chunks[cur].filter(x=>x.k<=t&&fc(x.k)===5).length;
  const te=C.find(x=>x.k===t),ti=slots.findIndex(x=>x.k===t),f=te&&!te.oz?fc(t):0;
  const dots=VAKIT.map(v=>`<span class="kdot${{D(t)[v.id+'_f']?' on':''}}" title="${{v.ad}}"></span>`).join('');
  let bugun;
  if(t<C[0].k)bugun=`<b>Yolun ${{esc(fmt(C[0].k,{{day:'numeric',month:'long'}}))}} günü başlıyor.</b>`;
  else if(t>last)bugun='';
  else if(te&&te.oz)bugun='<b>Bugün özel gün</b><span class="small muted">Yolun bir gün uzadı, serin bozulmaz.</span>';
  else bugun=`<b>${{'{a['bugun']}'.replace('{{n}}',ti%40+1)}}</b><span class="kdots" aria-label="Bugün 5 vakitten ${{f}} tanesi kılındı">${{dots}}</span><span class="small muted">${{f<5?'{a['eksik']}'.replace('{{x}}',5-f):stage(t)===4?'{a['tam4']}':'{a['tamam']}'}}</span>`;
  const earn=[best()>=5,reach>=10,reach>=20,reach>=30,reach>=40];
  el.innerHTML=`<h1>{a['yol']}</h1><p class="muted">${{esc('{a['bas']}'.replace('{{ad}}',ad1()).replace('{{L}}',40))}}</p>
  ${{t>last?doneCard():''}}
  ${{bugun?`<div class="card ktoday"><div class="knum">${{te&&!te.oz?ti%40+1:'–'}}</div><div class="kinfo">${{bugun}}</div></div>`:''}}
  ${{chunks.map((ch,ci)=>`${{chunks.length>1?`<div class="ghead"><b>${{ci+1}}. yol</b><span>${{ch.filter(x=>x.k<=t&&fc(x.k)===5).length}}/40</span></div>`:''}}<div class="kyol">${{yolSVG(ch,ci,t)}}</div>`).join('')}}
  <p class="small muted">{a['not_']}</p>
  <h2 class="kh2">{a['misbas']}</h2>
  <div class="kmis">${{MIS.map((m,i)=>`<div class="${{earn[i]?'on':''}}"><svg viewBox="0 0 48 48" role="img" aria-label="${{m[1]}}${{earn[i]?' geldi':', henüz gelmedi'}}"${{earn[i]?'':' style="filter:grayscale(1);opacity:.45"'}}>${{GL[m[0]]}}</svg><span><b>${{m[1]}}</b>${{m[2]}}</span></div>`).join('')}}</div>
  <div class="stats kst"><div class="stat"><strong>${{done}}</strong>{a['s1']}</div><div class="stat"><strong>${{kalan}}</strong>{a['s2']}</div><div class="stat"><strong>${{streak()}}</strong>günlük seri</div><div class="stat"><strong>${{best()}}</strong>en uzun seri</div></div>
  <div class="row" style="margin:14px 0 4px"><button class="btn" type="button" id="shareG">{a['paylas']}</button></div>
  <div class="card"><p style="margin:0"><b>Başlangıç:</b> ${{esc(fmt(S.start,{{day:'numeric',month:'long',year:'numeric'}}))}}<br><b>Bitiş:</b> ${{esc(fmt(last,{{day:'numeric',month:'long',year:'numeric'}}))}}${{oz?'<br><b>Özel gün:</b> '+oz+' gün (yola eklendi)':''}}</p></div>
  <p class="small muted" style="text-align:center">Adını ve başlangıç gününü <a href="#ayarlar">Ayarlar</a> sayfasından değiştirebilirsin.</p>`;
  bindDone(el);
  const sg=document.getElementById('shareG');if(sg)sg.onclick=shareGarden;
}}
'''


CSS = ('.kh2{font-size:21px;margin:22px 0 10px}.ktoday{display:flex;gap:14px;align-items:center}'
       '.knum{flex:none;width:62px;height:62px;border-radius:50%;background:var(--blush);color:var(--rose);font-size:25px;font-weight:900;display:flex;align-items:center;justify-content:center}'
       '.kinfo{display:flex;flex-direction:column;gap:6px;min-width:0}.kinfo b{font-size:17px}.kdots{display:flex;gap:6px}'
       '.kdot{width:22px;height:22px;border-radius:50%;background:var(--card);border:2px dashed var(--rose2)}.kdot.on{background:var(--rose);border:2px solid var(--rose)}'
       '.kyol{background:BG;border-radius:26px;padding:6px 4px;margin:12px 0 8px}.kyol svg{display:block;width:100%;height:auto}'
       '.kmis{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px}.kmis div{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:8px 2px;display:flex;flex-direction:column;align-items:center;gap:4px;text-align:center}'
       '.kmis svg{width:40px;height:40px}.kmis span{font-size:11px;line-height:1.25;color:var(--soft);font-weight:700}.kmis b{display:block;color:var(--ink);font-size:11.5px}'
       '.kst{grid-template-columns:repeat(2,minmax(0,1fr));margin-top:14px}\n')

MSGK = {
    'kiz': '''const MSG={
f:["Maşallah {ad}, bir namaz daha kıldın!","Aferin {ad}! Bahçe yolunda bir adım daha.","Ne güzel, Allah'ı andın {ad}.","Bir namaz daha tamam, çiçeğin büyüyor!","Harikasın {ad}! Namazını vaktinde kıldın.","Kalbin sevinçle dolsun {ad}."],
s:["Sünneti de kıldın {ad}, çiçeğin daha da güzelleşiyor!","Sünnet namazı da tamam. Maşallah!","Fazlasını yaptın {ad}, ne güzel!"],
v:["Vitri de kıldın {ad}! İyi geceler, tatlı rüyalar.","Vitir tamam! Günü güzel bir namazla bitirdin."],
day:["{ad}, bugün beş vaktin hepsini kıldın! Taşına çiçek dikildi.","Beş vakit tamam! Bahçe yolunda yeni bir çiçek açtı {ad}.","Bugün beş kez namaz kıldın, maşallah {ad}!"],
full:["Bugün sünnetleri ve vitri de kıldın {ad}! Çiçeğin gür açtı.","Farzlar, sünnetler, vitir... Hepsi tamam! Çiçeğin gür açtı {ad}."],
oz:["Özel gününü işaretledin. Bu gün yolunu bozmaz, dilersen dua ve zikirle gününü güzelleştirebilirsin {ad}."]
};
const MILE={1:"İlk çiçeğin açtı {ad}! Yolculuk başladı.",3:"3 gün tamam! Çok güzel gidiyorsun {ad}.",7:"Bir hafta oldu {ad}! Kocaman bir aferin.",10:"10 çiçek oldu {ad}! Bahçene uğur böceği geldi.",20:"20 çiçek! Arı da geldi {ad}.",30:"30 çiçek oldu {ad}! Kuş bahçene kondu.",40:"40 çiçek oldu {ad}! Tavşan da geldi. Allah kabul etsin."};''',
    'erkek': '''const MSG={
f:["Maşallah {ad}, bir namaz daha kıldın!","Aferin {ad}! Orman yolunda bir adım daha.","Ne güzel, Allah'ı andın {ad}.","Bir namaz daha tamam, fidanın büyüyor!","Harikasın {ad}! Namazını vaktinde kıldın.","Kalbin sevinçle dolsun {ad}."],
s:["Sünneti de kıldın {ad}, ağacın daha da güzelleşiyor!","Sünnet namazı da tamam. Maşallah!","Fazlasını yaptın {ad}, ne güzel!"],
v:["Vitri de kıldın {ad}! İyi geceler, tatlı rüyalar.","Vitir tamam! Günü güzel bir namazla bitirdin."],
day:["{ad}, bugün beş vaktin hepsini kıldın! Yolunda yeni bir ağaç yetişti.","Beş vakit tamam! Orman yolunda yeni bir ağaç yetişti {ad}.","Bugün beş kez namaz kıldın, maşallah {ad}!"],
full:["Bugün sünnetleri ve vitri de kıldın {ad}! Ağacın meyve verdi.","Farzlar, sünnetler, vitir... Hepsi tamam! Ağacın meyve verdi {ad}."],
oz:[""]
};
const MILE={1:"İlk ağacın yetişti {ad}! Yolculuk başladı.",3:"3 gün tamam! Çok güzel gidiyorsun {ad}.",7:"Bir hafta oldu {ad}! Kocaman bir aferin.",10:"10 ağaç oldu {ad}! Ormanına sincap geldi.",20:"20 ağaç! Kuşlar yuva yaptı {ad}.",30:"30 ağaç oldu {ad}! Baykuş da geldi.",40:"40 ağaç oldu {ad}! Ormanın tamamlandı. Allah kabul etsin."};''',
}


def mini_yol(cins):
    """Tanıtımın ilk ekranı için küçük, sabit bir yol çizimi."""
    h = AYAR[cins]['harita']; agac = cins == 'erkek'
    P = []
    for i in range(10):
        r, c = divmod(i, 5); col = 4 - c if r % 2 else c
        P.append((42 + col * 64, 46 + r * 96 + (18 if col % 2 else 0)))
    road = 'M' + ' L'.join(f'{x} {y}' for x, y in P)
    s = f'<svg viewBox="0 0 340 196" aria-hidden="true" style="display:block;width:100%;height:auto"><rect width="340" height="196" rx="22" fill="{h["bg"]}"/>'
    s += f'<path d="{road}" fill="none" stroke="{h["yol"]}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/><path d="{road}" fill="none" stroke="{h["cizgi"]}" stroke-width="2.5" stroke-dasharray="6 9"/>'
    durum = ['F', 'G', 'S', 'F', 'G', 'F', 'F', 'T', 'N', 'M']
    asama = {'F': 3, 'G': 4, 'S': 1, 'T': 2}
    for i, ((x, y), d) in enumerate(zip(P, durum)):
        R = 19
        st = h['bugun'] if d == 'T' else h['mil'] if d == 'M' else h['ring'] if d in 'FGS' else h['ring2']
        s += f'<circle cx="{x}" cy="{y}" r="{R}" fill="{"#fff" if d not in "NM" else h["taslar"]}" stroke="{st}" stroke-width="3"/>'
        if d in asama:
            s += "${flower(" + str(asama[d]) + "," + str(i) + ").replace('<svg ','<svg x=\"" + str(x - 18) + "\" y=\"" + str(y - 26) + "\" width=\"36\" height=\"43\" ')}"
        elif d == 'N':
            s += f'<text x="{x}" y="{y + 5}" text-anchor="middle" font-size="13" font-weight="800" fill="{h["no"]}" font-family="Nunito,sans-serif">{i + 1}</text>'
        elif d == 'M':
            s += f'<text x="{x}" y="{y + 5}" text-anchor="middle" font-size="13" font-weight="800" fill="{h["no"]}" font-family="Nunito,sans-serif">{i + 1}</text>'
            s += f'<circle cx="{x + 19}" cy="{y - 19}" r="15" fill="#fff" stroke="{h["mil"]}" stroke-width="2"/><g transform="translate({x + 7} {y - 31}) scale(.5)" opacity=".35">{G[AYAR[cins]["misafir"][1][0]]}</g>'
        if d == 'T':
            s += f'<g transform="translate({x} {y - 37})"><rect x="-28" y="-12" width="56" height="22" rx="11" fill="{h["bugun"]}"/><text y="4" text-anchor="middle" font-size="12" font-weight="900" fill="#fff" font-family="Nunito,sans-serif">Bugün</text></g>'
    return s + '</svg>'


def intro_slides(cins):
    a = AYAR[cins]; k = cins == 'kiz'
    mis = ''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:2px;min-width:0"><svg viewBox="0 0 48 48" style="width:44px;height:44px">{G[m[0]]}</svg><span class="small" style="font-size:11px;line-height:1.2;text-align:center"><b>{m[1]}</b><br>{m[2]}</span></div>' for m in a['misafir'])
    vak = ''.join("${chip('" + v + "'," + ('true' if i < 3 else 'false') + ",1)}" for i, v in enumerate(['Sabah', 'Öğle', 'İkindi', 'Akşam', 'Yatsı']))
    return f'''<div class="slides" id="slides">
   <section class="slide"><div class="ivis">{mini_yol(cins)}</div><h2>{'Her gün bir taş' if k else 'Her gün bir adım'}</h2><p>{'Beş vaktini kıldığın her gün bahçe yolunda bir taşa çiçek dikilir. Sünnetleri de kılarsan çiçeğin daha gür açar.' if k else 'Beş vaktini kıldığın her gün orman yolunda bir ağaç yetişir. Sünnetleri de kılarsan ağacın meyve verir.'}</p></section>
   <section class="slide"><div class="ivis" style="text-align:left"><div class="chips">{vak}</div>
     <div style="margin-top:14px;display:flex;gap:10px;align-items:center;border:1.5px solid var(--rose2);border-radius:16px;padding:10px">${{flower(3,2).replace('<svg ','<svg style="width:40px;height:46px;flex:none" ')}}<b style="font-size:15px">Aferin! {'Bahçe' if k else 'Orman'} yolunda bir adım daha.</b></div></div>
     <h2>Kıldıkça dokun</h2><p>Namazını kılınca o vaktin düğmesine dokun. Her dokunuşta seni bir aferin bekler. İstersen sünnetleri ve vitri de işaretleyebilirsin.{'' if k else ' Cuma günleri öğle düğmesi Cuma namazına dönüşür.'}</p></section>
   <section class="slide"><div class="ivis"><div style="display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:4px">{mis}</div></div>
     <h2>Yolda misafirler var</h2><p>{'10, 20, 30 ve 40 çiçek açtığında bahçene yeni misafirler gelir. 5 gün üst üste kılarsan kelebek de gelir!' if k else '10, 20, 30 ve 40 ağaç yetiştiğinde ormanına yeni misafirler gelir. 5 gün üst üste kılarsan serçe de gelir!'}</p></section>
   <section class="slide"><div class="ivis"><div style="display:grid;place-items:center;gap:8px"><div class="zbtn tsb itsb" style="cursor:default">${{beads(11)}}<span class="zar" lang="ar">سُبْحَانَ اللّٰهِ</span><span class="zn">11</span><span class="zt">Sübhânallâh · 33</span></div></div></div>
     <h2>Dualar ve tesbih</h2><p>Namazda okunan sûreleri ve duaları öğren, namazdan sonra tesbihini çek. Hazırsan başlayalım. Bismillah.</p>
     <p class="small muted" style="margin-top:6px">Büyüklere: Kayıt ve hesap yok. İşaretlemeler sadece bu telefonda saklanır.</p></section>
  '''


def rehber_gorselleri(cins, dst):
    """Ana ekrana ekleme rehberindeki isim ve adresi çocuk sürümüne göre düzeltir."""
    from PIL import Image, ImageDraw, ImageFont
    a = AYAR[cins]; ad = a['ad']; url = f"https://namazbahcesi.com/{a['dst']}/index.html"
    IN = '/usr/share/fonts/opentype/inter/Inter-Regular.otf'
    RB = '/usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf'
    im = Image.open(os.path.join(KOK, 'kadin', 'ana-ekran-iphone.jpg')).convert('RGB'); d = ImageDraw.Draw(im)
    f16 = ImageFont.truetype(IN, 16); f15 = ImageFont.truetype(IN, 15)
    d.rectangle((586, 1446, 945, 1476), fill=(44, 44, 44)); d.rectangle((586, 1502, 975, 1528), fill=(44, 44, 44))
    d.text((588, 1449), ad, font=f16, fill=(255, 255, 255))
    x = 588 + d.textlength(ad, font=f16) + 1; d.line((x, 1450, x, 1470), fill=(10, 132, 255), width=2)
    d.text((588, 1505), url, font=f15, fill=(97, 97, 99))
    hi = re.search(r'ana-ekran-iphone[a-z0-9-]*\.jpg', open(os.path.join(KOK, a['src'], 'index.html'), encoding='utf-8').read()).group(0)
    im.save(os.path.join(dst, hi), quality=88)
    an = Image.open(os.path.join(KOK, 'kadin', 'ana-ekran-android.jpg')).convert('RGB'); d = ImageDraw.Draw(an)
    fr = ImageFont.truetype(RB, 27); fr.set_variation_by_name(b'Regular')
    d.rectangle((596, 1398, 975, 1440), fill=(249, 248, 254)); d.text((598, 1402), ad, font=fr, fill=(30, 30, 34))
    hedef = re.search(r'ana-ekran-android[a-z0-9-]*\.jpg', open(os.path.join(KOK, a['src'], 'index.html'), encoding='utf-8').read()).group(0)
    an.save(os.path.join(dst, hedef), quality=88)
    for fn in os.listdir(dst):
        if fn.startswith('ana-ekran-android') and fn != hedef: os.remove(os.path.join(dst, fn))


def uret(cins):
    a = AYAR[cins]
    src = os.path.join(KOK, a['src']); dst = os.path.join(KOK, a['dst'])
    os.makedirs(dst, exist_ok=True)
    for fn in os.listdir(src):
        if fn.endswith(('.png', '.jpg')):
            shutil.copy(os.path.join(src, fn), os.path.join(dst, fn))
    rehber_gorselleri(cins, dst)
    ad = cins
    t = open(os.path.join(src, 'index.html'), encoding='utf-8').read()

    # --- nafile namazlar şimdilik sadece yetişkin sürümlerde
    t = R(t, 'const NAFILE=true;', 'const NAFILE=false;', 1, ad)
    # --- yollar ve kimlik
    t = R(t, '../fonts/', '../../fonts/', 'all', ad)
    t = R(t, '../index.html#sec', '../../index.html#sec', 'all', ad)
    t = R(t, f"'{a['Kold']}'", f"'{a['K']}'", 1, ad)
    t = R(t, f"INTRO_K='namazTanitim_{a['src']}'", f"INTRO_K='{a['intro']}'", 1, ad)
    t = R(t, f"K2='namazAktif_{a['src']}'", f"K2='{a['aktif']}'", 1, ad)
    t = R(t, f"localStorage.setItem('namazSecim','{a['src']}')", f"localStorage.setItem('namazSecim','{a['gcp'][:-1]}')", 1, ad)
    t = R(t, f"path:{a['gcold']}+", f"path:'{a['gcp']}'+", 1, ad)
    t = R(t, f"title:{a['gctold']}+", f"title:'{a['gct']}'+", 1, ad)
    t = R(t, f"https://namazbahcesi.com/{a['src']}/", f"https://namazbahcesi.com/{a['dst']}/", 'all', ad)

    # --- başlık ve açıklamalar (head)
    i = t.index('</head>'); head, body = t[:i], t[i:]
    head = re.sub(r'<title>[^<]*</title>', f'<title>{a["title"]}</title>', head)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\g<1>' + a['title'], head)
    head = re.sub(r'(<meta name="description" content=")[^"]*', r'\g<1>' + a['desc'], head)
    head = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\g<1>' + a['desc'], head)
    head = re.sub(r'("description": ")[^"]*', r'\g<1>' + a['desc'], head)
    head = R(head, f"og-{a['src']}-2.jpg", f"og-cocuk-{cins}.jpg", 'all', ad)
    head = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', r'\g<1>' + a['ad'] + (': kız çocuklar için namaz takibi' if cins == 'kiz' else ': erkek çocuklar için namaz takibi'), head)
    head = R(head, a['eski'], a['ad'], 'all', ad)
    t = head + body

    # --- uygulama içi ad
    t = R(t, f"40 Gün<br>{a['eski']}", a['ad'].replace(' ', '<br>'), 1, ad)
    vers = 'Kadın' if cins == 'kiz' else 'Erkek'
    t = R(t, f"Versiyon:'{vers} ({a['eski']})'", f"Versiyon:'{'Kız çocuk' if cins == 'kiz' else 'Erkek çocuk'} ({a['ad']})'", 1, ad)
    t = R(t, a['eski'], a['ad'], 'all', ad)

    t = R(t, 'Kadın / erkek versiyonunu değiştir', 'Başka bir versiyona geç', 'all', ad)
    # --- kurulum metni
    t = R(t, 'Kampın başlangıç günü', 'Başlangıç günü', 1, ad)
    t = R(t, '>Kampa başla</button>', '>' + ('Bahçeme başla' if cins == 'kiz' else 'Fidanlığıma başla') + '</button>', 1, ad)
    if cins == 'kiz':
        t = R(t, 'Her kıldığın gün bahçende bir çiçek açacak.', 'Beş vaktini kıldığın her gün bahçe yolunda bir taşa çiçek dikilir.', 1, ad)
        t = R(t, 'Her vakit için farz, sünnet ve vitri ayrı ayrı işaretleyebilirsin. Özel günler kampı bozmaz.',
              'Kıldığın her namazı işaretle. İstersen sünnetleri ve vitri de ekleyebilirsin.', 1, ad)
    else:
        t = R(t, 'Her kıldığın gün fidanlığında bir ağaç büyüyecek.', 'Beş vaktini kıldığın her gün orman yolunda bir ağaç yetişir.', 1, ad)

    # --- tanıtım ekranları
    t = blok(t, '<div class="slides" id="slides">', '</div>\n  <div class="dots" id="dots">', intro_slides(cins), ad)
    t = R(t, "i>=3?'" + ('Bahçemi kur' if cins == 'kiz' else 'Fidanlığımı kur') + "'", "i>=3?'Hadi başlayalım'", 1, ad)

    # --- mesajlar
    t = blok(t, 'const MSG={', 'const COLORS=', MSGK[cins] + '\n', ad)

    # --- özel gün: kızda Ayarlar'dan açılır
    if cins == 'kiz':
        oz_a = '  <div class="card ozel"><div><b>Özel gün</b>'
        i = t.index(oz_a); j = t.index('</button></div>', i) + len('</button></div>')
        t = t[:i] + '  ${S.ozOn?`' + t[i:j].strip() + '`:\'\'}' + t[j:]
        t = R(t, "document.getElementById('oz').onclick=toggleOz;", "const ozb=document.getElementById('oz');if(ozb)ozb.onclick=toggleOz;", 1, ad)
        kart = ('''  <div class="card ozel"><div><b>Özel gün düğmesi</b><br><span class="small muted">Açarsan Bugün sayfasında özel gün düğmesi görünür. İşaretlediğin özel gün yolunu bozmaz, yolun bir gün uzar.</span></div>'''
                '''<button type="button" class="switch" id="ozOn" role="switch" aria-checked="${!!S.ozOn}" aria-label="Özel gün düğmesi"></button></div>\n''')
        t = R(t, '  ${S?`<div class="card"><h3>Bahçeni büyüt</h3>', '  ${S?`' + kart.strip() + '`:\'\'}\n  ${S?`<div class="card"><h3>Bahçeni büyüt</h3>', 1, ad)
        t = R(t, "  document.getElementById('saveSet').onclick=",
              "  const oo=document.getElementById('ozOn');if(oo)oo.onclick=()=>{S.ozOn=!S.ozOn;if(!S.ozOn)delete S.ozOn;save();renderAyarlar()};\n  document.getElementById('saveSet').onclick=", 1, ad)
        t = R(t, "len:Math.max(40,Math.min(4000,+o.len||40))};", "len:Math.max(40,Math.min(4000,+o.len||40))};if(o.ozOn)S.ozOn=true;", 1, ad)


    # --- paylaşılan görsel: ekrandaki yolun aynısı
    a1 = t.index('const cw=(W-160)/8,top=350'); a2 = t.index('imgs.forEach((im,i)=>{if(im)x.drawImage(', a1); a2 = t.index('});', a2) + 3
    t = t[:a1] + "const top=340,ah=vStart-50-top,yim=await svgImg(yolSVG(ch,ci,t,8));if(yim){const r=yim.width/yim.height;let w2=W-140,h2=w2/r;if(h2>ah){h2=ah;w2=h2*r}x.drawImage(yim,(W-w2)/2,top,w2,h2)}" + t[a2:]

    # --- bahçe sayfası
    t = blok(t, 'function renderBahce(){', 'function renderAyarlar(){', bahce_js(a), ad)
    t = R(t, '.howimg{', CSS.replace('BG', a['harita']['bg']) + '.howimg{', 1, ad)

    open(os.path.join(dst, 'index.html'), 'w', encoding='utf-8').write(t)

    # --- manifest ve service worker
    m = json.load(open(os.path.join(src, 'manifest.webmanifest'), encoding='utf-8'))
    m['name'] = a['ad'] + ' – Çocuklar İçin Namaz Takibi'; m['short_name'] = a['ad']
    json.dump(m, open(os.path.join(dst, 'manifest.webmanifest'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    sw = open(os.path.join(src, 'sw.js'), encoding='utf-8').read()
    sw = re.sub(r"const C='[^']*';", f"const C='{a['cache']}-v1';", sw)
    sw = R(sw, f"x.startsWith('{a['cacheold']}')", f"x.startsWith('{a['cache']}')", 1, ad)
    # sw sürümünü elle artırmak için: cocuk/*/sw.js içindeki -vN
    hedef = os.path.join(dst, 'sw.js')
    if os.path.exists(hedef):
        eski = re.search(r"const C='[^']*-v(\d+)';", open(hedef).read())
        if eski: sw = re.sub(r"const C='([^']*)-v1';", lambda mm: f"const C='{mm.group(1)}-v{eski.group(1)}';", sw)
    open(hedef, 'w', encoding='utf-8').write(sw)
    print(a['dst'], 'hazır')


if __name__ == '__main__':
    for c in ('kiz', 'erkek'):
        uret(c)
