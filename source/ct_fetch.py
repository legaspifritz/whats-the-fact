"""Fetch country infobox facts from English Wikipedia into ct_raw.json."""
import json, re, time, os, urllib.request, urllib.parse
UA = {'User-Agent': 'CardGameBuilder/1.0 (educational card game; low volume)'}
def get(u, tries=6):
    for i in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read()
        except urllib.error.HTTPError as e:
            if e.code == 429: w = int(e.headers.get('Retry-After') or 0) or 10 * (i + 1); print('  429, waiting', w); time.sleep(w); continue
            raise
    raise Exception('gave up ' + u)
C = ['United Arab Emirates','Israel','Jordan','Qatar','Kuwait','Myanmar','Cambodia','Laos','Maldives','Georgia (country)','Armenia','Lebanon','Oman','Ethiopia','Ghana','Morocco','Algeria','Tunisia','Tanzania','Uganda','Democratic Republic of the Congo','Senegal','Madagascar','Zimbabwe','Botswana','Namibia','Rwanda','Angola','Sudan','Fiji','Papua New Guinea','Samoa']
out = json.load(open('ct_raw.json')) if os.path.exists('ct_raw.json') else {}
KEYS = ['image_flag', 'area_km2', 'population_estimate', 'population_census', 'GDP_nominal_per_capita', 'GDP_PPP_per_capita', 'HDI', 'common_name', 'capital', 'largest_city']
for c in C:
    if c in out: continue
    q = json.loads(get('https://en.wikipedia.org/w/api.php?' + urllib.parse.urlencode({'action': 'parse', 'page': c, 'prop': 'wikitext', 'format': 'json', 'formatversion': 2, 'redirects': 1})))
    t = q['parse']['wikitext'][:60000]
    f = {}
    for k in KEYS:
        m = re.search(r'\|\s*' + k + r'\s*=([^\n]*)', t)
        f[k] = m.group(1).strip() if m else None
    ll = json.loads(get('https://en.wikipedia.org/w/api.php?' + urllib.parse.urlencode({'action': 'query', 'titles': c, 'prop': 'langlinks', 'lllimit': 500, 'format': 'json', 'formatversion': 2, 'redirects': 1})))
    f['langs'] = len(ll['query']['pages'][0].get('langlinks', [])) + 1
    out[c] = f
    print(c, '|', (f['area_km2'] or '')[:25], '|', (f['population_estimate'] or f['population_census'] or '')[:40], '|', (f['GDP_nominal_per_capita'] or '')[:30], '|', (f['HDI'] or '')[:8], '|', f['image_flag'])
    json.dump(out, open('ct_raw.json', 'w'), ensure_ascii=False, indent=1)
    time.sleep(1.2)
print(len(out))
