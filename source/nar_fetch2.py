"""Add jutsu counts, missions, age, weight and picture names from Narutopedia to nar_raw.json."""
import json, re, time, urllib.request, urllib.parse
API = 'https://naruto.fandom.com/api.php?'
def get(params):
    url = API + urllib.parse.urlencode({**params, 'format': 'json', 'formatversion': 2})
    for i in range(5):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'FactDuelDeckBuilder/1.0'}), timeout=30))
        except Exception as e: print('retry', e); time.sleep(3 * (i + 1))
raw = json.load(open('nar_raw.json'))
for n, v in raw.items():
    if v.get('jutsu'): continue
    t = n.replace(' ', '_')
    box = get({'action': 'expandtemplates', 'title': t, 'text': '{{Infobox}}', 'prop': 'wikitext'})['expandtemplates']['wikitext']
    a, b = box.find('Concept%3AJutsu'), box.find('Concept%3ATools')
    sec = box[a:b if b > a else None] if a >= 0 else ''
    items = re.findall(r'\n\* (.*)', sec)
    v['jutsu'] = len(items)
    v['jutsu_canon'] = sum(1 for x in items if 'only)' not in x)
    smw = get({'action': 'browsebysubject', 'subject': t})
    props = {p['property']: [x['item'] for x in p['dataitem']] for p in smw['query']['data']}
    v['age'] = props.get('Age', []); v['weight'] = props.get('Weight', []); v['pics'] = props.get('Picture', [])
    full = get({'action': 'parse', 'page': t, 'prop': 'wikitext', 'redirects': 1})['parse']['wikitext']
    mm = re.search(r'completed ([\d,]+) official missions', full)
    v['missions'] = int(mm.group(1).replace(',', '')) if mm else None
    print(n, v['jutsu'], v['jutsu_canon'], v['missions'], v['age'], v['weight'], v['pics'])
    json.dump(raw, open('nar_raw.json', 'w'), ensure_ascii=False, indent=1)
    time.sleep(1)
