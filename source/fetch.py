import json,urllib.request,urllib.parse,re,html,os,time,sys
UA={'User-Agent':'card-game-builder/1.0 (educational project)'}
def get(u):
    for i in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30).read()
        except Exception as e: err=e; time.sleep(2)
    raise err
def strip(s): return html.unescape(re.sub('<[^>]+>','',s or '')).strip()
d=json.load(open('animals.json')); out={}
for row in d:
    t=row[0]; slug=re.sub('[^a-z0-9]+','-',t.lower()).strip('-')
    try:
        s=json.loads(get('https://en.wikipedia.org/api/rest_v1/page/summary/'+urllib.parse.quote(t.replace(' ','_'))))
        src=(s.get('originalimage') or {}).get('source') or s['thumbnail']['source']
        fname=urllib.parse.unquote(src.split('/')[-1]) if '/thumb/' not in src else urllib.parse.unquote(src.split('/thumb/')[1].split('/')[2])
        q=json.loads(get('https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo&iiprop=url|extmetadata&iiurlwidth=520&titles='+urllib.parse.quote('File:'+fname)))
        p=list(q['query']['pages'].values())[0]; ii=p['imageinfo'][0]; m=ii['extmetadata']
        img=get(ii['thumburl']); ext='png' if ii['thumburl'].lower().endswith('.png') else 'jpg'
        open(f'img/{slug}.{ext}','wb').write(img)
        out[t]={'img':f'img/{slug}.{ext}','artist':strip(m.get('Artist',{}).get('value'))[:80],'license':strip(m.get('LicenseShortName',{}).get('value')),'page':ii['descriptionurl']}
        print('ok',t,len(img)//1024,'KB',out[t]['license'],out[t]['artist'][:30])
    except Exception as e: print('FAIL',t,e)
    time.sleep(.3)
json.dump(out,open('credits.json','w'),indent=1)
