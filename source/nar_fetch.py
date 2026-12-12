"""Fetch databook stats, height and summary for Naruto characters from Narutopedia into nar_raw.json."""
import json, re, time, urllib.request, urllib.parse, os
API = 'https://naruto.fandom.com/api.php?'
NAMES = ["Naruto Uzumaki","Sasuke Uchiha","Sakura Haruno","Kakashi Hatake","Itachi Uchiha","Gaara","Rock Lee",
 "Neji Hyūga","Hinata Hyūga","Shikamaru Nara","Might Guy","Jiraiya","Tsunade","Orochimaru","Minato Namikaze",
 "Obito Uchiha","Nagato","Kisame Hoshigaki","Deidara","Sasori","Hidan","Kakuzu","Killer B","Zabuza Momochi","Haku",
 "Kiba Inuzuka","Shino Aburame","Tenten","Temari","Kankurō","Hiruzen Sarutobi","Kabuto Yakushi","Konan","Sai",
 "Yamato","Asuma Sarutobi","Chōji Akimichi","Ino Yamanaka","Madara Uchiha","Kurenai Yūhi","Iruka Umino"]
def get(params):
    url = API + urllib.parse.urlencode({**params, 'format': 'json', 'formatversion': 2})
    for i in range(5):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'FactDuelDeckBuilder/1.0'})
            return json.load(urllib.request.urlopen(req, timeout=30))
        except Exception as e:
            print('retry', e); time.sleep(3 * (i + 1))
out = json.load(open('nar_raw.json')) if os.path.exists('nar_raw.json') else {}
for n in NAMES:
    if n in out: continue
    t = n.replace(' ', '_')
    stats = get({'action': 'expandtemplates', 'title': t, 'text': '{{Stats}}', 'prop': 'wikitext'})['expandtemplates']['wikitext']
    box = get({'action': 'parse', 'page': 'Infobox:' + t, 'prop': 'wikitext', 'redirects': 1})
    box = box.get('parse', {}).get('wikitext', '') if box else ''
    page = get({'action': 'parse', 'page': t, 'prop': 'wikitext', 'section': 0, 'redirects': 1})
    page = page.get('parse', {}).get('wikitext', '') if page else ''
    rows = []
    for r in re.split(r'\n\|-', stats)[2:]:
        cells = [c.strip().strip("'") for c in re.findall(r'\n\|\s*([^\n]*)', r)]
        head = re.search(r'\n!\s*\[\[[^|\]]*\|?([^\]]*)\]\]', r)
        if len(cells) >= 9: rows.append({'book': head.group(1) if head else '', 'v': cells[:9]})
    f = dict(re.findall(r'\n\|([^=\n]+)=([^\n]*)', box))
    m = re.search(r'<section begin=summary />(.*?)<section end=summary />', page, re.S)
    out[n] = {'rows': rows, 'height': {k: v for k, v in f.items() if k.startswith('height')},
              'rank': {k: v for k, v in f.items() if k.startswith('rank')}, 'affil': f.get('affiliations', ''),
              'summary': m.group(1) if m else page[:1500]}
    print(n, len(rows), out[n]['height'])
    json.dump(out, open('nar_raw.json', 'w'), ensure_ascii=False, indent=1)
    time.sleep(1)
