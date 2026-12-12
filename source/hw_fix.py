"""Second pass for stars whose film count failed: count film rows on their filmography pages more loosely."""
import json, re, time, urllib.parse, urllib.request
UA = {'User-Agent': 'CardGameBuilder/1.0 (educational card game; low volume)'}
def get(u, tries=8):
    for i in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read()
        except urllib.error.HTTPError as e:
            if e.code == 429: w = int(e.headers.get('Retry-After') or 0) or 20 * (i + 1); print('  429, waiting', w, flush=True); time.sleep(w); continue
            raise
    raise Exception('gave up')
def wt(t):
    q = json.loads(get('https://en.wikipedia.org/w/api.php?action=query&format=json&redirects=1&prop=revisions&rvprop=content&rvslots=main&titles=' + urllib.parse.quote(t)))['query']
    p = next(iter(q['pages'].values()))
    return p['title'], (p['revisions'][0]['slots']['main']['*'] if 'revisions' in p else '')
d = json.load(open('hw_raw.json'))
for s, v in d.items():
    if v['films']: continue
    for ft in (s + ' filmography', s + ' on screen and stage', 'List of ' + s + ' performances', s):
        ti, txt = wt(ft); time.sleep(3)
        if not txt: continue
        heads = re.findall(r'\n(==+\s*[^=\n]+?\s*==+)', txt)
        # take the section whose heading mentions film, up to the next heading of the same or higher level
        m = re.search(r'\n(==+)\s*((?:Feature )?[Ff]ilms?|Filmography|Film roles|Movies)\s*\1\s*\n(.*?)(?=\n==?[^=]|\Z)', txt, re.S)
        sec = m.group(3) if m else ''
        tables = re.findall(r'\{\|.*?\n\|\}', sec, re.S)
        rows = sum(len([r for r in re.split(r'\n\|-', tb)[1:] if '[[' in r or "''" in r]) for tb in tables)
        lis = len(re.findall(r"\n\*\s*''", sec))
        print(s, '|', ti, '| heading', m.group(2) if m else None, '| tables', len(tables), '| table rows', rows, '| list items', lis, '| headings', heads[:6], flush=True)
        if rows or lis:
            v['films'] = rows or lis; v['films_src'] = ti + ' / ' + (m.group(2) if m else '')
            break
    json.dump(d, open('hw_raw.json', 'w'), indent=1, ensure_ascii=False)
