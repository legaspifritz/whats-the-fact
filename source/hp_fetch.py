"""Fetch Harry Potter character facts from the Harry Potter fan wiki into hp_raw.json."""
import json, re, time, os, urllib.request, urllib.parse
API = 'https://harrypotter.fandom.com/api.php?'
UA = {'User-Agent': 'FactDuelDeckBuilder/1.0'}
NAMES = """Harry Potter|Hermione Granger|Ronald Weasley|Albus Dumbledore|Severus Snape|Tom Riddle|Rubeus Hagrid|Minerva McGonagall|Sirius Black|Remus Lupin|Draco Malfoy|Neville Longbottom|Luna Lovegood|Ginevra Weasley|Fred Weasley|George Weasley|Bellatrix Lestrange|Lucius Malfoy|Dolores Umbridge|Alastor Moody|Nymphadora Tonks|Cedric Diggory|Fleur Delacour|Viktor Krum|Molly Weasley|Arthur Weasley|Peter Pettigrew|Gilderoy Lockhart|Horace Slughorn|James Potter I|Lily J. Potter|Kingsley Shacklebolt|Sybill Trelawney|Filius Flitwick|Cho Chang|Garrick Ollivander|Newton Scamander|Gellert Grindelwald|Narcissa Malfoy|Percy Weasley|William Weasley|Charles Weasley|Quirinus Quirrell|Bartemius Crouch Junior|Argus Filch|Pomona Sprout|Dobby|Kreacher|Winky|Dudley Dursley|Vernon Dursley|Petunia Dursley|Seamus Finnigan|Dean Thomas|Lavender Brown|Parvati Patil|Padma Patil|Oliver Wood|Angelina Johnson|Katie Bell|Lee Jordan|Colin Creevey|Vincent Crabbe|Gregory Goyle|Pansy Parkinson|Blaise Zabini|Cornelius Fudge|Rufus Scrimgeour|Bartemius Crouch Senior|Ludovic Bagman|Rita Skeeter|Igor Karkaroff|Olympe Maxime|Poppy Pomfrey|Rolanda Hooch|Aberforth Dumbledore|Fenrir Greyback|Antonin Dolohov|Xenophilius Lovegood|Andromeda Tonks|Regulus Black|Griphook|Firenze|Myrtle Warren|Nicholas de Mimsy-Porpington|Peeves|Stanley Shunpike|Mundungus Fletcher|Augusta Longbottom|Porpentina Goldstein|Queenie Goldstein|Jacob Kowalski|Credence Barebone|Leta Lestrange|Theseus Scamander|Albus Potter|Scorpius Malfoy|Nicolas Flamel|Godric Gryffindor|Salazar Slytherin""".split('|')
def get(params):
    url = API + urllib.parse.urlencode({**params, 'format': 'json', 'formatversion': 2})
    for i in range(5):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30))
        except Exception as e: print('retry', e); time.sleep(3 * (i + 1))
out = json.load(open('hp_raw.json')) if os.path.exists('hp_raw.json') else {}
for n in NAMES:
    if n in out: continue
    r = get({'action': 'parse', 'page': n, 'prop': 'wikitext', 'redirects': 1})
    if not r or 'parse' not in r: print('MISSING', n); continue
    t = r['parse']['wikitext']; f = {'title': r['parse']['title'], 'bytes': len(t.encode())}
    for k in ['name', 'born', 'died', 'wand', 'house', 'height']:
        m = re.search(r'\n\|\s*' + k + r'\s*=(.*?)(?=\n\|\s*[a-z_ ]+\s*=|\n\}\})', t, re.S)
        f[k] = m.group(1).strip() if m else ''
    m = re.search(r'\|\s*image\s*=\s*(?:<gallery>\s*)?(?:\[\[File:)?([^|\n\]]+\.(?:jpe?g|png|webp))', t, re.I)
    f['image'] = m.group(1).strip() if m else ''
    out[n] = f
    yr = re.search(r'\[\[(\d{4})\]\]|(\d{4})', re.sub(r'<ref.*?(/>|</ref>)', '', f['born'], flags=re.S))
    wl = re.findall(r'(\d+(?:[¼½¾]|\s*\{\{[Ff]rac\|\d\|\d\}\})?)\s*(?:"|inch|in\b)', f['wand'])
    print(n, '|', f['name'][:40], '|', yr and (yr.group(1) or yr.group(2)), '|', wl[:3], '|', f['bytes'] // 1000, '|', f['image'])
    json.dump(out, open('hp_raw.json', 'w'), ensure_ascii=False, indent=1); time.sleep(1)
