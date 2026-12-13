import json,os,hashlib,shutil
from PIL import Image,ImageDraw
A='app'
t=open('template.html').read()
d=json.load(open('decks.json')); c=json.load(open('credits.json'))
html=t.replace('/*DECKS*/null',json.dumps(d,ensure_ascii=False)).replace('/*CREDITS*/null',json.dumps(c,ensure_ascii=False))
import base64
html=html.replace("/*LEGSND*/''","'"+base64.b64encode(open('sfx/legendary.mp3','rb').read()).decode()+"'")
assert "/*LEGSND*/" not in html
open(f'{A}/index.html','w').write(html)
# icons: two photo cards on the plum table
def icon(size,pad=0.0):
    S=1024;im=Image.new('RGBA',(S,S),'#2b1635')
    def cardlayer(fn):
        L=Image.new('RGBA',(S,S),(0,0,0,0));fn(ImageDraw.Draw(L));return L
    def back(dr):
        x0,y0,x1,y1=250,210,590,750
        dr.rounded_rectangle((x0,y0,x1,y1),40,fill='#fff6e6')
        st=Image.new('RGBA',(S,S),(0,0,0,0));sd=ImageDraw.Draw(st);sd.rectangle((x0,y0,x1,y1),fill='#ff5d5d')
        for k in range(-600,600,56):sd.line((x0+k,y0,x0+k+540,y1),fill='#e04848',width=22)
        m=Image.new('L',(S,S),0);ImageDraw.Draw(m).rounded_rectangle((x0+22,y0+22,x1-22,y1-22),26,fill=255)
        dr._image.paste(st,(0,0),m)
    def front(dr):
        x0,y0,x1,y1=440,250,780,790
        dr.rounded_rectangle((x0,y0,x1,y1),40,fill='#fff6e6')
        dr.rounded_rectangle((x0+24,y0+24,x1-24,y0+92),18,fill='#2f8f4e')
        dr.rectangle((x0+24,y0+92,x1-24,y0+300),fill='#8ec5ff')
        dr.ellipse((x0+190,y0+130,x0+270,y0+210),fill='#f5b83d')
        dr.polygon([(x0+24,y0+300),(x0+120,y0+190),(x0+200,y0+300)],fill='#2f8f4e')
        dr.polygon([(x0+130,y0+300),(x0+240,y0+170),(x1-24,y0+300)],fill='#24a865')
        for k,w in enumerate([.8,.55,.95]):
            yy=y0+322+k*70
            dr.rounded_rectangle((x0+24,yy,x1-24,yy+58),14,fill='#f3e6cf')
            dr.rounded_rectangle((x0+44,yy+36,x0+44+(x1-x0-88)*w,yy+46),5,fill='#ff5d5d' if k==2 else '#b48ec4')
    b=cardlayer(back).rotate(12,center=(420,480),resample=Image.BICUBIC)
    f=cardlayer(front).rotate(-8,center=(610,520),resample=Image.BICUBIC)
    sh=Image.new('RGBA',(S,S),(0,0,0,0));ImageDraw.Draw(sh).rounded_rectangle((462,282,802,822),40,fill=(0,0,0,90));sh=sh.rotate(-8,center=(632,552))
    for L in (b,sh,f):im.alpha_composite(L)
    if pad:
        inner=im.resize((int(S*(1-pad)),)*2,Image.LANCZOS);im=Image.new('RGBA',(S,S),'#2b1635');o=(S-inner.width)//2;im.alpha_composite(inner,(o,o))
    return im.resize((size,size),Image.LANCZOS).convert('RGB')
icon(192).save(f'{A}/icons/icon-192.png');icon(512).save(f'{A}/icons/icon-512.png')
icon(512,.18).save(f'{A}/icons/maskable-512.png');icon(180).save(f'{A}/icons/apple-touch-icon.png')
json.dump({"name":"What’s the Fact?!","short_name":"What’s the Fact","description":"A trump-card game with real photos and real facts.","start_url":"./","scope":"./","display":"standalone","orientation":"portrait","background_color":"#2b1635","theme_color":"#2b1635",
 "icons":[{"src":"icons/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icons/icon-512.png","sizes":"512x512","type":"image/png"},{"src":"icons/maskable-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]},open(f'{A}/manifest.webmanifest','w'),indent=1)
files=['./','index.html','manifest.webmanifest','vendor/peerjs.min.js']+sorted(f'{dp}/{f}'[len(A)+1:] for dp,_,fs in os.walk(A) for f in fs if not f.endswith(('.js','.webmanifest','.html')) and dp!=A and not dp.endswith('/img'))
ver=hashlib.sha1(html.encode()).hexdigest()[:8]
sw=f"""const CACHE='fact-duel-{ver}';
const ASSETS={json.dumps(files)};
self.addEventListener('install',e=>{{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(ASSETS)).then(()=>self.skipWaiting()))}});
const IMG='wtf-img-1';
self.addEventListener('activate',e=>{{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE&&k!==IMG).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))}});
self.addEventListener('fetch',e=>{{
  if(e.request.method!=='GET'||new URL(e.request.url).pathname.includes('/blackmere/'))return;
  if(e.request.mode==='navigate'){{
    e.respondWith(fetch(e.request).then(res=>{{const copy=res.clone();caches.open(CACHE).then(c=>c.put('index.html',copy));return res}}).catch(()=>caches.match('index.html')));
    return;
  }}
  e.respondWith(caches.match(e.request,{{ignoreSearch:true}}).then(hit=>hit||fetch(e.request).then(res=>{{
    if(res.ok&&new URL(e.request.url).origin===location.origin){{const copy=res.clone();caches.open(e.request.url.includes('/img/')?IMG:CACHE).then(c=>c.put(e.request,copy))}}
    return res}}).catch(()=>e.request.mode==='navigate'?caches.match('index.html'):Response.error())));
}});
"""
open(f'{A}/sw.js','w').write(sw)
print('built',len(html)//1024,'KB html,',len(files),'files cached, version',ver)
