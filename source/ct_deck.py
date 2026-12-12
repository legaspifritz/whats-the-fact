"""Build the Countries deck (countries.json) from Wikipedia infobox facts (ct_raw.json) and download the flags."""
import json, re, io, os, time, html, urllib.request, urllib.parse
from PIL import Image
UA = {'User-Agent': 'CardGameBuilder/1.0 (educational card game; low volume)'}
def get(u, tries=6):
    for i in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read()
        except urllib.error.HTTPError as e:
            if e.code == 429: w = int(e.headers.get('Retry-After') or 0) or 10 * (i + 1); print('  429, waiting', w); time.sleep(w); continue
            raise
    raise Exception('gave up ' + u)
raw = json.load(open('ct_raw.json'))
FACT = {
 'United States': 'Has 50 states and the world’s largest economy.', 'Canada': 'Has the longest coastline of any country.',
 'Mexico': 'Home to the ancient Maya and Aztec civilisations.', 'Brazil': 'Contains most of the Amazon rainforest.',
 'Argentina': 'Its name comes from the Latin word for silver.', 'United Kingdom': 'Made up of England, Scotland, Wales and Northern Ireland.',
 'France': 'The most visited country in the world.', 'Germany': 'Reunited in 1990 after 41 years as two countries.',
 'Italy': 'Has more UNESCO World Heritage Sites than almost any other country.', 'Spain': 'Spanish is spoken by about 500 million people worldwide.',
 'Russia': 'The largest country, spanning 11 time zones.', 'Switzerland': 'Has four national languages.',
 'Norway': 'Famous for its fjords and the midnight sun.', 'Greece': 'The birthplace of democracy and the Olympic Games.',
 'Iceland': 'Runs almost entirely on renewable energy.', 'Turkey': 'Its largest city, Istanbul, sits on two continents.',
 'China': 'Its Great Wall is over 21,000 km long.', 'Japan': 'Made up of more than 14,000 islands.',
 'India': 'The most populous country in the world.', 'South Korea': 'Home of K-pop and some of the fastest internet.',
 'Indonesia': 'The largest island country, with over 17,000 islands.', 'Philippines': 'An archipelago of more than 7,600 islands.',
 'Singapore': 'A city, an island and a country all at once.', 'Saudi Arabia': 'The largest country with no permanent rivers.',
 'Egypt': 'Home of the pyramids of Giza.', 'Nigeria': 'The most populous country in Africa.',
 'South Africa': 'Has three capital cities.', 'Kenya': 'Famous for safaris and long-distance runners.',
 'Australia': 'Both a country and a continent.', 'New Zealand': 'The first country to give women the vote, in 1893.'}
FIX = {'United States': {'area': 9833520}, 'United Kingdom': {'pop': 69281437}, 'Russia': {'pop': 146028325},
       'India': {'pop': 1480000000}, 'New Zealand': {'pop': 5330000}}
def num(s):
    if not s: return None
    s = re.sub(r'<ref.*', '', s); s = re.sub(r'<!--.*?-->', '', s)
    m = re.search(r'formatnum:\s*([\d.,]+)', s) or re.search(r'(\d[\d,]*\.?\d*)', re.sub(r'\{\{[^{}|]*\}\}', '', s))
    return float(m.group(1).replace(',', '')) if m else None
strip = lambda s: html.unescape(re.sub('<[^>]+>', '', s or '')).strip()
cred = json.load(open('credits.json')); cards = []; os.makedirs('img', exist_ok=True)
for c, fact in FACT.items():
    f = raw[c]; fx = FIX.get(c, {})
    area = fx.get('area') or num(f['area_km2']); pop = fx.get('pop') or num(f['population_estimate']) or num(f['population_census'])
    gdp = num((f['GDP_nominal_per_capita'] or '').replace('$', '')); hdi = num(f['HDI'])
    assert area and pop and gdp and hdi, c
    cards.append([c, c, round(pop), round(area), round(gdp), hdi, round(pop / area, 1 if pop / area < 100 else 0), fact])
    print(c, cards[-1][2:7])
    if c in cred: continue
    flag = re.sub(r'<!--.*', '', f['image_flag']).strip()
    q = json.loads(get('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode({'action': 'query', 'format': 'json', 'formatversion': 2, 'prop': 'imageinfo', 'iiprop': 'url|extmetadata', 'iiurlwidth': 480, 'titles': 'File:' + flag})))
    ii = q['query']['pages'][0]['imageinfo'][0]; m = ii['extmetadata']
    im = Image.open(io.BytesIO(get(ii['thumburl']))).convert('RGBA')
    bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im)
    slug = 'flag-' + re.sub('[^a-z0-9]+', '-', c.lower()).strip('-')
    bg.convert('RGB').save(f'img/{slug}.jpg', quality=85, optimize=True)
    cred[c] = {'img': f'img/{slug}.jpg', 'artist': strip(m.get('Artist', {}).get('value'))[:70], 'license': strip(m.get('LicenseShortName', {}).get('value')), 'page': ii['descriptionurl']}
    json.dump(cred, open('credits.json', 'w'), indent=1); time.sleep(1.5)
deck = {"name": "Countries", "color": "#2f8f8a", "stats": [
    {"k": "Population", "u": ""}, {"k": "Area", "u": "km²"}, {"k": "Income per person", "u": "$"},
    {"k": "Development score", "u": ""}, {"k": "People per km²", "u": ""}],
    "note": "From each country’s English Wikipedia page as of 2026. Income per person is GDP per person in US dollars (IMF estimate). Development score is the UN Human Development Index, from 0 to 1, which combines health, education and income.",
    "cards": cards}
json.dump(deck, open('countries.json', 'w'), ensure_ascii=False, indent=1); print(len(cards), 'cards')
