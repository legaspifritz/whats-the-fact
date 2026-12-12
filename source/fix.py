import json,urllib.parse,re
exec(open('fetch2.py').read().split('decks=json.load')[0])
cred=json.load(open('credits.json'))
picks={"Sirius":"Sirius A and B Hubble photo.jpg","Betelgeuse":"Betelgeuse captured by ALMA.jpg","Polaris":"Polaris alpha ursae minoris.jpg","Vega":"Vega Spitzer.jpg","Formula One car":"Ferrari F1-75 in Melbourne.jpg"}
picks={"Vega":picks["Vega"]}
q=json.loads(get('https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo&iiprop=url|extmetadata&iiurlwidth=500&titles='+urllib.parse.quote('|'.join('File:'+f for f in picks.values()))))['query']
norm={n['to']:n['from'] for n in q.get('normalized',[])}
info={norm.get(p['title'],p['title'])[5:]:p['imageinfo'][0] for p in q['pages'].values() if 'imageinfo' in p}
for t,f in picks.items():
    ii=info[f];m=ii['extmetadata'];u=ii['thumburl'];ext='png' if u.lower().endswith('.png') else 'jpg'
    slug=re.sub('[^a-z0-9]+','-',t.lower()).strip('-')
    for old in ('jpg','png'):
        try: os.remove(f'img/{slug}.{old}')
        except: pass
    data=get(u);open(f'img/{slug}.{ext}','wb').write(data)
    cred[t]={'img':f'img/{slug}.{ext}','artist':strip(m.get('Artist',{}).get('value'))[:70],'license':strip(m.get('LicenseShortName',{}).get('value')),'page':ii['descriptionurl']}
    print('ok',t,cred[t]['license'],cred[t]['artist']);time.sleep(2)
json.dump(cred,open('credits.json','w'),indent=1)
