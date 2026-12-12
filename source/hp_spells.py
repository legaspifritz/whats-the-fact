"""Count, for each Harry Potter character in hp_raw.json, how many spell articles their wiki page links to."""
import json, time, urllib.request, urllib.parse
API = 'https://harrypotter.fandom.com/api.php?'
UA = {'User-Agent': 'FactDuelDeckBuilder/1.0'}
def get(params):
    url = API + urllib.parse.urlencode({**params, 'format': 'json', 'formatversion': 2})
    for i in range(5):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30))
        except Exception as e: print('retry', e); time.sleep(3 * (i + 1))
def members(cat, depth=0, seen=None):
    seen = seen if seen is not None else set(); pages = set(); cont = {}
    if cat in seen: return pages
    seen.add(cat)
    while True:
        r = get({'action': 'query', 'list': 'categorymembers', 'cmtitle': cat, 'cmlimit': 500, 'cmtype': 'page|subcat', **cont})
        for m in r['query']['categorymembers']:
            if m['ns'] == 14:
                if depth < 3: pages |= members(m['title'], depth + 1, seen)
            elif m['ns'] == 0: pages.add(m['title'])
        if 'continue' not in r: break
        cont = {'cmcontinue': r['continue']['cmcontinue']}
    return pages
spells = members('Category:Spells'); print(len(spells), 'spell pages', sorted(spells)[:15])
raw = json.load(open('hp_raw.json'))
for n, v in raw.items():
    links = set(); cont = {}
    while True:
        r = get({'action': 'query', 'titles': v['title'], 'prop': 'links', 'plnamespace': 0, 'pllimit': 500, **cont})
        links |= {l['title'] for l in r['query']['pages'][0].get('links', [])}
        if 'continue' not in r: break
        cont = {'plcontinue': r['continue']['plcontinue']}
    v['spells'] = len(links & spells); v['spell_sample'] = sorted(links & spells)[:6]
    print(n, v['spells'], v['spell_sample'])
    time.sleep(.5)
json.dump(raw, open('hp_raw.json', 'w'), ensure_ascii=False, indent=1)
