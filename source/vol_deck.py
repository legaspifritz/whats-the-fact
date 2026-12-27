"""Build the Volcanoes deck (volcanoes.json) from vol_raw.json (Wikipedia mountain info boxes)."""
import json, re
raw = json.load(open('vol_raw.json'))
WHERE = {
 'Mayon': 'the Philippines', 'Taal Volcano': 'the Philippines', 'Mount Pinatubo': 'the Philippines', 'Kanlaon': 'the Philippines', 'Mount Bulusan': 'the Philippines',
 'Mount Apo': 'the Philippines', 'Mount Hibok-Hibok': 'the Philippines', 'Mount Fuji': 'Japan', 'Sakurajima': 'Japan', 'Mount Aso': 'Japan', 'Mount Unzen': 'Japan',
 'Mount Ontake': 'Japan', 'Mount Asama': 'Japan', 'Krakatoa': 'Indonesia', 'Mount Tambora': 'Indonesia', 'Mount Merapi': 'Indonesia', 'Mount Bromo': 'Indonesia',
 'Mount Agung': 'Indonesia', 'Mount Rinjani': 'Indonesia', 'Semeru': 'Indonesia', 'Kelud': 'Indonesia', 'Mount Sinabung': 'Indonesia', 'Mount Vesuvius': 'Italy',
 'Mount Etna': 'Italy', 'Stromboli': 'Italy', 'Vulcano (island)': 'Italy', 'Santorini caldera': 'Greece', 'Teide': 'Spain', 'Cumbre Vieja': 'Spain',
 'Eyjafjallajökull': 'Iceland', 'Hekla': 'Iceland', 'Katla (volcano)': 'Iceland', 'Grímsvötn': 'Iceland', 'Askja': 'Iceland', 'Krafla': 'Iceland', 'Fagradalsfjall': 'Iceland',
 'Mount Elbrus': 'Russia', 'Mount Ararat': 'Turkey', 'Mount Damavand': 'Iran', 'Mount Kilimanjaro': 'Tanzania', 'Mount Kenya': 'Kenya', 'Mount Nyiragongo': 'DR Congo',
 'Nyamuragira': 'DR Congo', 'Ol Doinyo Lengai': 'Tanzania', 'Mount Cameroon': 'Cameroon', 'Erta Ale': 'Ethiopia', 'Piton de la Fournaise': 'Réunion',
 'Mount St. Helens': 'the United States', 'Mount Rainier': 'the United States', 'Mount Hood': 'the United States', 'Mount Shasta': 'the United States',
 'Lassen Peak': 'the United States', 'Mount Baker': 'the United States', 'Mount Mazama': 'the United States', 'Yellowstone Caldera': 'the United States',
 'Mauna Loa': 'Hawaii', 'Mauna Kea': 'Hawaii', 'Kīlauea': 'Hawaii', 'Haleakalā': 'Hawaii', 'Mount Redoubt': 'Alaska', 'Novarupta': 'Alaska', 'Mount Katmai': 'Alaska',
 'Mount Spurr': 'Alaska', 'Augustine Volcano': 'Alaska', 'Mount Pavlof': 'Alaska', 'Mount Cleveland (Alaska)': 'Alaska', 'Popocatépetl': 'Mexico',
 'Pico de Orizaba': 'Mexico', 'Volcán de Colima': 'Mexico', 'Parícutin': 'Mexico', 'El Chichón': 'Mexico', 'Volcán de Fuego': 'Guatemala', 'Pacaya': 'Guatemala',
 'Santa María (volcano)': 'Guatemala', 'Arenal Volcano': 'Costa Rica', 'Poás Volcano': 'Costa Rica', 'Irazú Volcano': 'Costa Rica', 'Masaya Volcano': 'Nicaragua',
 'Soufrière Hills Volcano': 'Montserrat', 'Mount Pelée': 'Martinique', 'La Soufrière (Saint Vincent)': 'Saint Vincent', 'Cotopaxi': 'Ecuador', 'Chimborazo': 'Ecuador',
 'Tungurahua': 'Ecuador', 'Nevado del Ruiz': 'Colombia', 'Galeras': 'Colombia', 'Ojos del Salado': 'Chile and Argentina', 'Villarrica (volcano)': 'Chile',
 'Llaima': 'Chile', 'Osorno (volcano)': 'Chile', 'Calbuco (volcano)': 'Chile', 'Chaitén (volcano)': 'Chile', 'Mount Erebus': 'Antarctica', 'Mount Ruapehu': 'New Zealand',
 'Mount Ngauruhoe': 'New Zealand', 'Mount Taranaki': 'New Zealand', 'Whakaari / White Island': 'New Zealand', 'Mount Tarawera': 'New Zealand',
 'Klyuchevskaya Sopka': 'Russia', 'Shiveluch': 'Russia', 'Bezymianny': 'Russia', 'Avachinsky': 'Russia', 'Paektu Mountain': 'North Korea and China', 'Hallasan': 'South Korea',
 'Mount Yasur': 'Vanuatu', 'Hunga Tonga–Hunga Haʻapai': 'Tonga', 'Tavurvur': 'Papua New Guinea', 'Ulawun': 'Papua New Guinea', 'Manam': 'Papua New Guinea',
 'Barren Island (Andaman Islands)': 'India', 'Mount Tongariro': 'New Zealand', 'Nevado Sajama': 'Bolivia', 'Licancabur': 'Chile and Bolivia',
 'Mount Meru (Tanzania)': 'Tanzania', 'Mount Karisimbi': 'Rwanda and DR Congo'}
FACT = {
 'Mayon': 'Famous for its almost perfect cone shape.', 'Taal Volcano': 'A volcano inside a lake, with a lake inside its crater.',
 'Mount Pinatubo': 'Its 1991 eruption cooled the whole planet by about half a degree.', 'Mount Apo': 'The highest mountain in the Philippines.',
 'Mount Fuji': 'Japan’s highest peak and a sacred mountain.', 'Krakatoa': 'Its 1883 eruption was heard nearly 5,000 km away.',
 'Mount Tambora': 'Its 1815 eruption was the largest in recorded history.', 'Mount Vesuvius': 'Buried the Roman city of Pompeii in AD 79.',
 'Mount Etna': 'Europe’s most active volcano.', 'Stromboli': 'Has erupted almost non-stop for over 2,000 years.',
 'Eyjafjallajökull': 'Its 2010 ash cloud grounded flights across Europe.', 'Mount Kilimanjaro': 'The highest mountain in Africa.',
 'Mount Nyiragongo': 'Holds one of the world’s largest lava lakes.', 'Ol Doinyo Lengai': 'The only volcano that erupts cool, black lava.',
 'Mount St. Helens': 'Blew off its own summit in 1980.', 'Yellowstone Caldera': 'A supervolcano under a national park.',
 'Mauna Loa': 'The largest active volcano on Earth.', 'Mauna Kea': 'Measured from the sea floor, it is taller than Everest.',
 'Kīlauea': 'One of the most active volcanoes in the world.', 'Parícutin': 'Grew out of a farmer’s cornfield in 1943.',
 'Popocatépetl': 'Its name means smoking mountain.', 'Cotopaxi': 'One of the highest active volcanoes in the world.',
 'Chimborazo': 'Its summit is the farthest point from the centre of the Earth.', 'Nevado del Ruiz': 'Its 1985 mudflows destroyed the town of Armero.',
 'Ojos del Salado': 'The highest volcano on Earth.', 'Mount Erebus': 'The southernmost active volcano on Earth.',
 'Mount Pelée': 'Destroyed the city of Saint-Pierre in 1902.', 'Hunga Tonga–Hunga Haʻapai': 'Its 2022 blast was the biggest of the century so far.',
 'Mount Elbrus': 'The highest mountain in Europe.', 'Mount Ararat': 'By tradition, where Noah’s Ark came to rest.',
 'Teide': 'The highest point in Spain.', 'Sakurajima': 'Erupts hundreds of times a year.', 'Mount Mazama': 'Its collapse formed Crater Lake.',
 'Santorini caldera': 'Its ancient eruption may have inspired the legend of Atlantis.', 'Paektu Mountain': 'Has a crater lake called Heaven Lake.',
 'Mount Ngauruhoe': 'Played Mount Doom in The Lord of the Rings.', 'Novarupta': 'Produced the largest eruption of the 20th century, in 1912.'}
def to_m(v, key):
    f = v.get(key + '_m') or ''
    m = re.search(r'(\d[\d,]*\.?\d*)', re.sub(r'<ref.*|\{\{(?!convert)[^}]*\}\}', '', f))
    if m: return float(m.group(1).replace(',', ''))
    for k, mult in ((key + '_ft', 0.3048), (key, None)):
        f = re.sub(r'<ref.*', '', v.get(k) or '')
        c = re.search(r'\{\{convert\|([\d,.]+)\|(m|ft)', f, re.I)
        if c: return float(c.group(1).replace(',', '')) * (0.3048 if c.group(2).lower() == 'ft' else 1)
        m = re.search(r'(\d[\d,]*\.?\d*)\s*(m|ft|metres|meters|feet)?', f)
        if m and m.group(1): return float(m.group(1).replace(',', '')) * (mult or (0.3048 if (m.group(2) or '').startswith('f') else 1))
    return None
def last_year(s):
    s = re.sub(r'<ref.*?(/>|</ref>)|<!--.*?-->', '', s or '', flags=re.S)
    s = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', s)
    mya = re.search(r'([\d.]+)(?:\s*[–-]\s*[\d.]+)?\s*(?:MYA|Ma\b|million years ago)', s, re.I)
    if mya: return 2026 - int(float(mya.group(1)) * 1e6)
    if re.search(r'present|ongoing|continuing', s, re.I): return 2026
    m = re.search(r'([\d,]+)\s*(?:years|yrs?)\s*ago', s, re.I)
    if m: return 2026 - int(m.group(1).replace(',', ''))
    m = re.search(r'([\d,.]+)\s*(million|thousand)?\s*(?:years|yrs?)\s*ago', s, re.I)
    bce = re.search(r'(\d[\d,]*)\s*(?:±\s*\d+\s*)?(BCE|BC)\b', s)
    if bce: return -int(bce.group(1).replace(',', ''))
    ys = re.findall(r'(?<!\d)(1\d{3}|20[0-2]\d)(?!\d)', s)
    if ys: return max(int(y) for y in ys)
    m = re.search(r'(?:AD|CE)\s*(\d{1,4})|(\d{1,4})\s*(?:AD|CE)', s)
    if m: return int(m.group(1) or m.group(2))
    return None
def lat(s):
    m = re.search(r'\{\{coord\|([^}]*)\}\}', s or '', re.I)
    if not m: return None
    p = [x.strip() for x in m.group(1).split('|')]
    try:
        if len(p) > 3 and p[3] in ('N', 'S'): return (float(p[0]) + float(p[1]) / 60 + float(p[2]) / 3600) * (1 if p[3] == 'N' else -1)
        if len(p) > 2 and p[2] in ('N', 'S'): return (float(p[0]) + float(p[1]) / 60) * (1 if p[2] == 'N' else -1)
        if len(p) > 1 and p[1] in ('N', 'S'): return float(p[0]) * (1 if p[1] == 'N' else -1)
        return float(p[0])
    except ValueError: return None
import time, urllib.request, urllib.parse
def api(pr):
    u = 'https://en.wikipedia.org/w/api.php?' + urllib.parse.urlencode({**pr, 'format': 'json', 'formatversion': 2})
    for i in range(14):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'CardGameBuilder/1.0 (educational card game; low volume)'}), timeout=40).read())
        except Exception as e: time.sleep(10 * (i + 1))
need = [v['title'] for v in raw.values() if v and 'lat' not in v]
for i in range(0, len(need), 40):
    q = api({'action': 'query', 'prop': 'coordinates', 'titles': '|'.join(need[i:i + 40]), 'colimit': 'max'})
    got = {pg['title']: pg['coordinates'][0]['lat'] for pg in q['query']['pages'] if pg.get('coordinates')}
    for v in raw.values():
        if v and v['title'] in need[i:i + 40]: v['lat'] = got.get(v['title'])
    time.sleep(2)
json.dump(raw, open('vol_raw.json', 'w'), ensure_ascii=False, indent=1)
HAND_EL = {'Mount Kilimanjaro': 5895}
cards, skipped, seen = [], [], set()
for t, where in WHERE.items():
    v = raw.get(t)
    if not v or v['title'] in seen: skipped.append((t, 'missing or duplicate')); continue
    el, ly, la = HAND_EL.get(t) or to_m(v, 'elevation'), last_year(v['last_eruption']), v.get('lat')
    if la is None: la = lat(v['coordinates'])
    if not (el and ly is not None and la is not None): skipped.append((t, el, ly, la, v['last_eruption'][:40])); continue
    seen.add(v['title'])
    kind = re.sub(r'<ref.*|\[\[(?:[^|\]]*\|)?|\]\]|\{\{[^}]*\}\}', '', v['type']).split(',')[0].split('(')[0].split('<')[0].strip().lower()
    kind = kind if 3 < len(kind) < 28 else 'volcano'
    fact = FACT.get(t) or f"A{'n' if kind[0] in 'aeiou' else ''} {kind} in {where}."
    name = re.sub(r' \(.*\)$| Volcano$', '', v['title']); name = name.replace('Whakaari / White Island', 'White Island')
    cards.append([v['title'], name, round(el), ly, round(abs(la) * 111.2), len(re.findall(r'[^\W\d_]', name)), fact])
    print(name, cards[-1][2:6], '|', fact[:50])
cards = cards[:100]
deck = {"name": "Volcanoes", "color": "#c0392b", "stats": [
    {"k": "Height", "u": "m"}, {"k": "Year of last eruption", "u": ""}, {"k": "Distance from equator", "u": "km"}, {"k": "Letters in name", "u": ""}],
    "note": "From each volcano’s English Wikipedia page as of 2026. Height is above sea level. A volcano that is erupting now shows 2026 as its last eruption, and very old eruptions are rounded estimates. Distance from the equator is worked out from the volcano’s latitude.",
    "cards": cards}
json.dump(deck, open('volcanoes.json', 'w'), ensure_ascii=False, indent=1)
print(len(cards), 'cards; skipped', len(skipped))
for s in skipped: print('  SKIP', s)
