"""Build the Naruto deck (naruto.json) from Narutopedia data fetched by nar_fetch.py (nar_raw.json)."""
import json, re
raw = json.load(open('nar_raw.json'))
DROP = {'Minato Namikaze', 'Nagato', 'Killer B', 'Konan', 'Madara Uchiha',  # no databook stats on Narutopedia
        'Obito Uchiha',                                                       # only his childhood stats are listed
        'Hidan', 'Kakuzu', 'Haku', 'Hiruzen Sarutobi', 'Sai'}                 # no mission count on Narutopedia
LEAF, SAND, MIST, AKA, ROGUE = ('Hidden Leaf', '#3f8f4f'), ('Hidden Sand', '#b8873a'), ('Hidden Mist', '#3f74a8'), ('Akatsuki', '#b5302f'), ('Rogue ninja', '#6b5a8e')
CARD = {
 'Naruto Uzumaki': (LEAF, 'Carries the Nine-Tails fox inside him and dreams of becoming Hokage.'),
 'Sasuke Uchiha': (ROGUE, 'One of the last of the Uchiha clan, driven to avenge them.'),
 'Sakura Haruno': (LEAF, 'Trained under Tsunade to become a top medical ninja.'),
 'Kakashi Hatake': (LEAF, 'Known as the Copy Ninja; leader of Team 7.'),
 'Itachi Uchiha': (AKA, 'An Uchiha genius who later joined Akatsuki.'),
 'Gaara': (SAND, 'Carries the One-Tail and later becomes the Kazekage.'),
 'Rock Lee': (LEAF, 'Can’t use ninjutsu or genjutsu, so he mastered taijutsu instead.'),
 'Neji Hyūga': (LEAF, 'A Hyūga prodigy from the clan’s branch house.'),
 'Hinata Hyūga': (LEAF, 'Former heiress of the Hyūga clan, quietly brave.'),
 'Shikamaru Nara': (LEAF, 'Lazy by nature, but one of the sharpest minds around.'),
 'Might Guy': (LEAF, 'A taijutsu master who leads Team Guy.'),
 'Jiraiya': (LEAF, 'One of the three legendary Sannin and Naruto’s godfather.'),
 'Tsunade': (LEAF, 'Famed as the world’s strongest kunoichi and greatest medical ninja.'),
 'Orochimaru': (ROGUE, 'One of the three Sannin, obsessed with learning every secret.'),
 'Kisame Hoshigaki': (AKA, 'The Monster of the Hidden Mist; Itachi’s partner.'),
 'Deidara': (AKA, 'Akatsuki’s youngest member, who fights with explosive clay.'),
 'Sasori': (AKA, 'Sasori of the Red Sand, a master puppeteer.'),
 'Hidan': (AKA, 'An Akatsuki member who can’t be killed.'),
 'Kakuzu': (AKA, 'An Akatsuki member with several hearts; Hidan’s partner.'),
 'Zabuza Momochi': (MIST, 'The Demon of the Hidden Mist, one of the Seven Swordsmen.'),
 'Haku': (MIST, 'Zabuza’s loyal partner, skilled with ice.'),
 'Kiba Inuzuka': (LEAF, 'Fights side by side with his ninja dog, Akamaru.'),
 'Shino Aburame': (LEAF, 'Fights with the insects that live in his body.'),
 'Tenten': (LEAF, 'A weapons expert who later opens her own weapon shop.'),
 'Temari': (SAND, 'Eldest of the Three Sand Siblings; fights with a giant fan.'),
 'Kankurō': (SAND, 'A puppet master and Gaara’s older brother.'),
 'Hiruzen Sarutobi': (LEAF, 'The Third Hokage, hailed as the God of Shinobi.'),
 'Kabuto Yakushi': (ROGUE, 'A spy and medical ninja who served Orochimaru.'),
 'Sai': (LEAF, 'A former Root member who slowly learns to show emotion.'),
 'Yamato': (LEAF, 'Uses Wood Release to keep the Nine-Tails in check.'),
 'Asuma Sarutobi': (LEAF, 'Leader of Team 10 and son of the Third Hokage.'),
 'Chōji Akimichi': (LEAF, 'Can grow to giant size with his clan’s techniques.'),
 'Ino Yamanaka': (LEAF, 'Uses her clan’s mind-transfer techniques.'),
 'Kurenai Yūhi': (LEAF, 'A genjutsu expert who led Team 8.'),
 'Iruka Umino': (LEAF, 'Naruto’s Academy teacher and one of the first to believe in him.')}
def cm(s):
    v = [float(x) for x in re.findall(r'\d+(?:\.\d+)?', s or '')]
    return max(v) if v else None
cards, badge = [], {}
for n, v in raw.items():
    if n in DROP or not v['rows']: continue
    r = v['rows'][-1]; nums = [float(x) for x in r['v']]
    h = v['height']
    ht = (h.get('height-part2') if r['book'] == 'Third' else None) or h.get('height-part1') or h.get('height-part2')
    (label, col), fact = CARD[n]
    age = max(int(a) for a in v['age'])
    cards.append([n, n, v['jutsu_ask'], v['missions'], nums[8], age, cm(ht), fact])
    badge[n] = [label, col]
    print(n, cards[-1][2:7])
deck = {"name": "Naruto", "color": "#f08a24", "src": "https://naruto.fandom.com/wiki/",
  "stats": [{"k": "Jutsu known", "u": ""}, {"k": "Missions completed", "u": ""}, {"k": "Power level", "u": "/40"},
            {"k": "Age", "u": "yrs"}, {"k": "Height", "u": "cm"}],
  "note": "Stats and pictures come from Narutopedia (fan wiki). Jutsu known counts every jutsu Narutopedia lists for the character, anime ones included. Missions completed and Power level come from the official databooks: Power level adds the eight databook scores (ninjutsu, taijutsu, genjutsu, intelligence, strength, speed, stamina, hand seals), each out of 5. Age is the oldest age given before Boruto. Pictures are © Masashi Kishimoto / Shueisha, used here for a private fan game.",
  "badge": badge, "cards": cards}
json.dump(deck, open('naruto.json', 'w'), ensure_ascii=False, indent=1)
# pictures: add Narutopedia picture credits for the cards in the deck
cr = json.load(open('credits.json')); nc = json.load(open('nar_credits.json'))
for c in cards: cr[c[0]] = {k: nc[c[0]][k] for k in ('img', 'artist', 'license', 'page')}
json.dump(cr, open('credits.json', 'w'), ensure_ascii=False, indent=1)
print(len(cards), 'cards')
