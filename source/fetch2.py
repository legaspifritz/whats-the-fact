import json,urllib.request,urllib.parse,re,html,os,time
UA={'User-Agent':'CardGameBuilder/1.0 (educational card game; low volume)'}
def get(u,tries=6):
    for i in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read()
        except urllib.error.HTTPError as e:
            if e.code==429: w=int(e.headers.get('Retry-After') or 0) or 10*(i+1); print('  429, waiting',w); time.sleep(w); continue
            raise
    raise Exception('gave up '+u)
strip=lambda s:html.unescape(re.sub('<[^>]+>','',s or '')).strip()
decks=json.load(open('decks.json'))
cred=json.load(open('credits.json')) if os.path.exists('credits.json') else {}
titles=[c[0] for d in decks.values() for c in d['cards'] if c[0] not in cred]
fn={}
for i in range(0,len(titles),40):
    b=titles[i:i+40]
    q=json.loads(get('https://en.wikipedia.org/w/api.php?action=query&format=json&redirects=1&prop=pageimages&piprop=name&titles='+urllib.parse.quote('|'.join(b))))['query']
    m={t:t for t in b}
    for r in q.get('normalized',[])+q.get('redirects',[]):
        for k,v in list(m.items()):
            if v==r['from']: m[k]=r['to']
    pages={p['title']:p.get('pageimage') for p in q['pages'].values()}
    for t in b: fn[t]=pages.get(m[t])
    time.sleep(1)
print('no image:',[t for t,f in fn.items() if not f])
files=[f for f in set(fn.values()) if f]; info={}
for i in range(0,len(files),40):
    b=files[i:i+40]
    q=json.loads(get('https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo&iiprop=url|extmetadata&iiurlwidth=500&titles='+urllib.parse.quote('|'.join('File:'+f for f in b))))['query']
    norm={n['to']:n['from'] for n in q.get('normalized',[])}
    for p in q['pages'].values():
        if 'imageinfo' in p: info[norm.get(p['title'],p['title'])[5:]]=p['imageinfo'][0]
    time.sleep(1)
os.makedirs('img',exist_ok=True)
for t,f in fn.items():
    if not f or f not in info: print('SKIP (not on Commons)',t,f); continue
    ii=info[f]; m=ii['extmetadata']; u=ii['thumburl']
    ext='png' if u.lower().endswith('.png') else 'jpg'
    slug=re.sub('[^a-z0-9]+','-',t.lower()).strip('-')
    try: data=get(u)
    except Exception as e: print('FAIL',t,e); continue
    open(f'img/{slug}.{ext}','wb').write(data)
    cred[t]={'img':f'img/{slug}.{ext}','artist':strip(m.get('Artist',{}).get('value'))[:70],'license':strip(m.get('LicenseShortName',{}).get('value')),'page':ii['descriptionurl']}
    print('ok',t,len(data)//1024,'KB',cred[t]['license'])
    json.dump(cred,open('credits.json','w'),indent=1)
    time.sleep(1.5)
