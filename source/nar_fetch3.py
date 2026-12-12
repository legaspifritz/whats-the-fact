"""Add jutsu counts (Narutopedia data query) and download one picture per Naruto character."""
import json, re, time, io, urllib.request, urllib.parse
from PIL import Image
API = 'https://naruto.fandom.com/api.php?'
UA = {'User-Agent': 'FactDuelDeckBuilder/1.0'}
def get(params):
    url = API + urllib.parse.urlencode({**params, 'format': 'json', 'formatversion': 2})
    for i in range(5):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30))
        except Exception as e: print('retry', e); time.sleep(3 * (i + 1))
raw = json.load(open('nar_raw.json'))
cred = json.load(open('nar_credits.json')) if __import__('os').path.exists('nar_credits.json') else {}
PICK = {'Shikamaru Nara': 'Shikamaru_Nara.png'}
def choose(n, pics):
    names = [p.split('#')[0] for p in pics]
    if n in PICK: return PICK[n]
    p2 = [x for x in names if re.search(r'(Part_?II(?!I)|Part_2|_P2|p2|timeskip|Ino2|newshot)', x, re.I)]
    rest = [x for x in names if not re.search(r'(Part_?III|part_III|Part_3|New_Era|Uzumaki\.png|_p3)', x, re.I)]
    return (p2 or rest or names)[0]
for n, v in raw.items():
    if not v.get('rows') or not v.get('missions'): continue
    t = n.replace(' ', '_')
    if 'jutsu_ask' not in v:
        r = get({'action': 'ask', 'query': f'[[Concept:Jutsu]][[User tech::{n}]]|limit=500'})
        v['jutsu_ask'] = len(r.get('query', {}).get('results', {}))
    f = choose(n, v['pics']); v['pic'] = f
    slug = 'naruto-' + re.sub(r'[^a-z0-9]+', '-', n.lower().replace('ū', 'u').replace('ō', 'o')).strip('-')
    if cred.get(n, {}).get('file') != f:
        ii = get({'action': 'query', 'titles': 'File:' + f, 'prop': 'imageinfo', 'iiprop': 'url', 'iiurlwidth': 480})
        info = ii['query']['pages'][0]['imageinfo'][0]
        data = urllib.request.urlopen(urllib.request.Request(info.get('thumburl') or info['url'], headers=UA), timeout=60).read()
        im = Image.open(io.BytesIO(data)).convert('RGBA')
        bg = Image.new('RGBA', im.size, (233, 222, 200, 255)); bg.alpha_composite(im)
        im = bg.convert('RGB'); im.thumbnail((480, 480), Image.LANCZOS)
        im.save(f'img/{slug}.jpg', quality=80, optimize=True)
        cred[n] = {'img': f'img/{slug}.jpg', 'artist': 'Narutopedia', 'license': '© Masashi Kishimoto / Shueisha',
                   'page': 'https://naruto.fandom.com/wiki/File:' + urllib.parse.quote(f), 'file': f, 'size': im.size}
    print(n, '| jutsu', v['jutsu_ask'], '| pic', f, cred[n]['size'])
    json.dump(raw, open('nar_raw.json', 'w'), ensure_ascii=False, indent=1)
    json.dump(cred, open('nar_credits.json', 'w'), ensure_ascii=False, indent=1)
    time.sleep(1)
