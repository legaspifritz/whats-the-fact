"""For cards whose lead image is not on Wikimedia Commons, use the first suitable Commons photo found on the same Wikipedia page."""
import json, re, sys, time, html, os, urllib.request, urllib.parse
UA = {'User-Agent': 'CardGameBuilder/1.0 (educational card game; low volume)'}
def get(u, tries=14):
    for i in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read()
        except urllib.error.HTTPError as e:
            if e.code == 429: time.sleep(int(e.headers.get('Retry-After') or 0) or 10 * (i + 1)); continue
            raise
        except Exception: time.sleep(5)
    raise Exception('gave up ' + u)
strip = lambda s: html.unescape(re.sub('<[^>]+>', '', s or '')).strip()
decks = json.load(open('decks.json')); cred = json.load(open('credits.json'))
want = set(sys.argv[1:])
for d in decks.values():
    for c in d['cards']:
        t = c[0]
        if t in cred or (want and t not in want): continue
        q = json.loads(get('https://en.wikipedia.org/w/api.php?' + urllib.parse.urlencode({'action': 'query', 'format': 'json', 'titles': t, 'prop': 'images', 'imlimit': 60, 'redirects': 1})))
        files = [i['title'] for p in q['query']['pages'].values() for i in p.get('images', [])]
        files = [f for f in files if re.search(r'\.(jpe?g)$', f, re.I) and not re.search(r'seal|logo|flag|map|locator|icon|coat|symbol', f, re.I)]
        done = False
        for f in files[:8]:
            qi = json.loads(get('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode({'action': 'query', 'format': 'json', 'prop': 'imageinfo', 'iiprop': 'url|extmetadata', 'iiurlwidth': 500, 'titles': f})))
            pg = next(iter(qi['query']['pages'].values()))
            if 'imageinfo' not in pg: time.sleep(1); continue
            ii = pg['imageinfo'][0]; m = ii['extmetadata']
            slug = re.sub('[^a-z0-9]+', '-', t.lower()).strip('-')
            open(f'img/{slug}.jpg', 'wb').write(get(ii['thumburl']))
            cred[t] = {'img': f'img/{slug}.jpg', 'artist': strip(m.get('Artist', {}).get('value'))[:70], 'license': strip(m.get('LicenseShortName', {}).get('value')), 'page': ii['descriptionurl']}
            json.dump(cred, open('credits.json', 'w'), indent=1); print('ok', t, '<-', f); done = True; break
        if not done: print('NO PHOTO', t)
        time.sleep(1.5)
