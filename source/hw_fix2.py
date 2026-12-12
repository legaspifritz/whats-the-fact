"""Third pass: for the six stars fixed by hand, count only the FIRST film table, like the first pass did."""
import json, re, time, urllib.parse, urllib.request
UA = {'User-Agent': 'CardGameBuilder/1.0 (educational card game; low volume)'}
def get(u, tries=8):
    for i in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read()
        except urllib.error.HTTPError as e:
            if e.code == 429: w = int(e.headers.get('Retry-After') or 0) or 20 * (i + 1); time.sleep(w); continue
            raise
def wt(t):
    q = json.loads(get('https://en.wikipedia.org/w/api.php?action=query&format=json&redirects=1&prop=revisions&rvprop=content&rvslots=main&titles=' + urllib.parse.quote(t)))['query']
    p = next(iter(q['pages'].values()))
    return p['title'], (p['revisions'][0]['slots']['main']['*'] if 'revisions' in p else '')
JOBS = {'Nicole Kidman': ('Nicole Kidman on screen and stage', r'Film'), 'Sandra Bullock': ('Sandra Bullock filmography', r'Film'),
        'Jennifer Aniston': ('List of Jennifer Aniston performances', r'Film'), 'Michelle Yeoh': ('List of Michelle Yeoh performances', r'Film'),
        'Jackie Chan': ('Jackie Chan filmography', r'As actor'), 'Halle Berry': ('Halle Berry', r'Film|Filmography')}
d = json.load(open('hw_raw.json'))
for s, (page, head) in JOBS.items():
    ti, txt = wt(page); time.sleep(4)
    m = re.search(r'\n(==+)\s*(' + head + r')\s*\1\s*\n', txt)
    rest = txt[m.end():] if m else ''
    tb = re.search(r'\{\|.*?\n\|\}', rest, re.S)
    # the table must start before the next same-or-higher heading
    nxt = re.search(r'\n' + (m.group(1) if m else '==') + r'[^=]', rest)
    ok = tb and (not nxt or tb.start() < nxt.start())
    rows = len([r for r in re.split(r'\n\|-', tb.group(0))[1:] if '[[' in r or "''" in r]) if ok else 0
    cap = re.search(r'\|\+\s*(.*)', tb.group(0)).group(1)[:60] if ok and '|+' in tb.group(0) else ''
    print(s, '|', ti, '| heading', m.group(2) if m else None, '| first table rows', rows, '| caption', cap, flush=True)
    if rows: d[s]['films'] = rows; d[s]['films_src'] = ti + ' / ' + m.group(2) + ' (first table)'
json.dump(d, open('hw_raw.json', 'w'), indent=1, ensure_ascii=False)
