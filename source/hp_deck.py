"""Build the Harry Potter deck (potter.json) from the Harry Potter fan wiki (hp_raw.json) and download pictures."""
import json, re, io, os, time, urllib.request, urllib.parse
from PIL import Image
API = 'https://harrypotter.fandom.com/api.php?'
UA = {'User-Agent': 'FactDuelDeckBuilder/1.0'}
def get(params):
    url = API + urllib.parse.urlencode({**params, 'format': 'json', 'formatversion': 2})
    for i in range(5):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30))
        except Exception as e: print('retry', e); time.sleep(3 * (i + 1))
G, S, R, H, O = ('Gryffindor', '#9c1c1c'), ('Slytherin', '#1f6b3a'), ('Ravenclaw', '#27408b'), ('Hufflepuff', '#c9a227'), ('Other schools', '#6b5a8e')
# wiki title: (card name, full name, year born, house, fact)
C = {
 'Harry Potter': ('Harry Potter', 'Harry James Potter', 1980, G, 'The Boy Who Lived.'),
 'Hermione Granger': ('Hermione Granger', 'Hermione Jean Granger', 1979, G, 'The brightest witch of her age.'),
 'Ronald Weasley': ('Ron Weasley', 'Ronald Bilius Weasley', 1980, G, 'Harry’s best friend and a talented chess player.'),
 'Albus Dumbledore': ('Albus Dumbledore', 'Albus Percival Wulfric Brian Dumbledore', 1881, G, 'Headmaster of Hogwarts and master of the Elder Wand.'),
 'Severus Snape': ('Severus Snape', 'Severus Snape', 1960, S, 'Potions master, also known as the Half-Blood Prince.'),
 'Tom Riddle': ('Lord Voldemort', 'Tom Marvolo Riddle', 1926, S, 'The Dark Lord, who split his soul into Horcruxes.'),
 'Rubeus Hagrid': ('Rubeus Hagrid', 'Rubeus Hagrid', 1928, G, 'Half-giant gamekeeper who loves dangerous creatures.'),
 'Minerva McGonagall': ('Minerva McGonagall', 'Minerva McGonagall', 1935, G, 'Transfiguration teacher who can turn into a cat.'),
 'Sirius Black': ('Sirius Black', 'Sirius Black', 1959, G, 'Harry’s godfather, who escaped from Azkaban.'),
 'Remus Lupin': ('Remus Lupin', 'Remus John Lupin', 1960, G, 'A kind teacher who is secretly a werewolf.'),
 'Draco Malfoy': ('Draco Malfoy', 'Draco Lucius Malfoy', 1980, S, 'Harry’s rival at school.'),
 'Neville Longbottom': ('Neville Longbottom', 'Neville Longbottom', 1980, G, 'Destroyed the last Horcrux with the sword of Gryffindor.'),
 'Luna Lovegood': ('Luna Lovegood', 'Luna Lovegood', 1981, R, 'Dreamy and fearless; she can see Thestrals.'),
 'Ginevra Weasley': ('Ginny Weasley', 'Ginevra Molly Weasley', 1981, G, 'The youngest Weasley and a star Quidditch player.'),
 'Fred Weasley': ('Fred Weasley', 'Fred Weasley', 1978, G, 'Prankster twin who co-founded a joke shop.'),
 'George Weasley': ('George Weasley', 'George Weasley', 1978, G, 'Prankster twin who runs Weasleys’ Wizard Wheezes.'),
 'Bellatrix Lestrange': ('Bellatrix Lestrange', 'Bellatrix Lestrange', 1951, S, 'Voldemort’s most loyal Death Eater.'),
 'Lucius Malfoy': ('Lucius Malfoy', 'Lucius Malfoy', 1954, S, 'Draco’s father and a wealthy Death Eater.'),
 'Nymphadora Tonks': ('Tonks', 'Nymphadora Tonks', 1973, H, 'An Auror who can change her appearance at will.'),
 'Cedric Diggory': ('Cedric Diggory', 'Cedric Diggory', 1977, H, 'Hogwarts champion in the Triwizard Tournament.'),
 'Fleur Delacour': ('Fleur Delacour', 'Fleur Isabelle Delacour', 1977, O, 'Beauxbatons champion in the Triwizard Tournament.'),
 'Viktor Krum': ('Viktor Krum', 'Viktor Krum', 1976, O, 'World-famous Seeker and Durmstrang champion.'),
 'Molly Weasley': ('Molly Weasley', 'Molly Weasley', 1949, G, 'Mother of seven who knits a jumper for everyone.'),
 'Arthur Weasley': ('Arthur Weasley', 'Arthur Weasley', 1950, G, 'Fascinated by Muggle objects like plugs and cars.'),
 'Gilderoy Lockhart': ('Gilderoy Lockhart', 'Gilderoy Lockhart', 1964, R, 'A celebrity author who stole other wizards’ stories.'),
 'James Potter I': ('James Potter', 'James Potter', 1960, G, 'Harry’s father, who could turn into a stag.'),
 'Lily J. Potter': ('Lily Potter', 'Lily Potter', 1960, G, 'Harry’s mother, whose love protected him.'),
 'Newton Scamander': ('Newt Scamander', 'Newton Artemis Fido Scamander', 1897, H, 'Author of Fantastic Beasts and Where to Find Them.'),
 'Narcissa Malfoy': ('Narcissa Malfoy', 'Narcissa Malfoy', 1955, S, 'Lied to Voldemort to save her son.'),
 'Percy Weasley': ('Percy Weasley', 'Percy Ignatius Weasley', 1976, G, 'The rule-loving Weasley who worked at the Ministry.'),
 'William Weasley': ('Bill Weasley', 'William Arthur Weasley', 1970, G, 'A curse-breaker for Gringotts bank.'),
 'Charles Weasley': ('Charlie Weasley', 'Charles Weasley', 1972, G, 'Works with dragons in Romania.')}
# magic, courage, cunning, wisdom out of 100: my own ratings, there are no official numbers
RATE = {'Harry Potter': (82, 98, 70, 72), 'Hermione Granger': (88, 90, 80, 95), 'Ron Weasley': (68, 84, 55, 58),
 'Albus Dumbledore': (100, 92, 95, 99), 'Severus Snape': (93, 95, 97, 85), 'Lord Voldemort': (99, 60, 96, 70),
 'Rubeus Hagrid': (50, 88, 25, 45), 'Minerva McGonagall': (92, 91, 70, 90), 'Sirius Black': (85, 93, 65, 55),
 'Remus Lupin': (84, 86, 62, 82), 'Draco Malfoy': (70, 40, 78, 50), 'Neville Longbottom': (66, 96, 35, 60),
 'Luna Lovegood': (72, 87, 50, 80), 'Ginny Weasley': (78, 90, 66, 65), 'Fred Weasley': (74, 88, 84, 52),
 'George Weasley': (73, 87, 83, 54), 'Bellatrix Lestrange': (94, 75, 72, 30), 'Lucius Malfoy': (80, 35, 88, 48),
 'Tonks': (79, 89, 58, 61), 'Cedric Diggory': (76, 85, 48, 68), 'Fleur Delacour': (75, 80, 59, 62),
 'Viktor Krum': (77, 82, 45, 51), 'Molly Weasley': (83, 91, 57, 71), 'Arthur Weasley': (69, 83, 42, 66),
 'Gilderoy Lockhart': (30, 10, 90, 20), 'James Potter': (81, 94, 74, 49), 'Lily Potter': (86, 97, 60, 78),
 'Newt Scamander': (87, 89, 56, 84), 'Narcissa Malfoy': (71, 72, 86, 64), 'Percy Weasley': (67, 63, 52, 57),
 'Bill Weasley': (80, 85, 61, 73), 'Charlie Weasley': (75, 90, 44, 63)}
raw = json.load(open('hp_raw.json')); cred = json.load(open('credits.json')); cards = []; badge = {}
for t, (name, full, born, house, fact) in C.items():
    v = raw[t]
    if 'links' not in v:
        n = 0; cont = {}
        while True:
            r = get({'action': 'query', 'list': 'backlinks', 'bltitle': v['title'], 'blnamespace': 0, 'bllimit': 500, **cont})
            n += len(r['query']['backlinks'])
            if 'continue' not in r: break
            cont = {'blcontinue': r['continue']['blcontinue']}; time.sleep(.5)
        v['links'] = n
        ll = get({'action': 'query', 'titles': v['title'], 'prop': 'langlinks', 'lllimit': 500})
        v['langs'] = len(ll['query']['pages'][0].get('langlinks', [])) + 1
        json.dump(raw, open('hp_raw.json', 'w'), ensure_ascii=False, indent=1)
    key = 'HP: ' + t
    if key not in cred:
        ii = get({'action': 'query', 'titles': 'File:' + v['image'], 'prop': 'imageinfo', 'iiprop': 'url', 'iiurlwidth': 480})
        info = ii['query']['pages'][0]['imageinfo'][0]
        data = urllib.request.urlopen(urllib.request.Request(info.get('thumburl') or info['url'], headers=UA), timeout=60).read()
        im = Image.open(io.BytesIO(data)).convert('RGB'); im.thumbnail((480, 480), Image.LANCZOS)
        slug = 'hp-' + re.sub('[^a-z0-9]+', '-', name.lower()).strip('-')
        os.makedirs('app/img', exist_ok=True); im.save(f'img/{slug}.jpg', quality=80, optimize=True); im.save(f'app/img/{slug}.jpg', quality=80, optimize=True)
        cred[key] = {'img': f'img/{slug}.jpg', 'artist': 'Harry Potter Wiki', 'license': '© Warner Bros.',
                     'page': 'https://harrypotter.fandom.com/wiki/File:' + urllib.parse.quote(v['image'])}
        json.dump(cred, open('credits.json', 'w'), indent=1); time.sleep(1)
    cards.append([key, name, born, *RATE[name], v['spells'], fact])
    print(name, cards[-1][2:7])
deck = {"name": "Harry Potter", "color": "#7a1f2b", "stats": [
    {"k": "Year born", "u": ""}, {"k": "Magic", "u": "/100"}, {"k": "Courage", "u": "/100"},
    {"k": "Cunning", "u": "/100"}, {"k": "Wisdom", "u": "/100"}, {"k": "Known spells", "u": ""}],
    "note": "Birth years and pictures come from the Harry Potter Wiki (fan wiki). Magic, Courage, Cunning and Wisdom are this game’s own ratings out of 100, based on the books and films: there are no official numbers. Known spells counts the spells that the character’s Harry Potter Wiki page links to, across the books, films and video games, so teachers who appear in the games score high. Lucius Malfoy, Tonks, Cedric and Fleur have a birth window of two years in the books; the later year is used. Pictures are © Warner Bros., used here for a private fan game.",
    "cards": cards}
json.dump(deck, open('potter.json', 'w'), ensure_ascii=False, indent=1); print(len(cards), 'cards')
