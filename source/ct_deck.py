"""Build the Countries deck (countries.json) from Wikipedia infobox facts (ct_raw.json) and download the flags."""
import json, re, io, os, time, html, urllib.request, urllib.parse
from PIL import Image
UA = {'User-Agent': 'CardGameBuilder/1.0 (educational card game; low volume)'}
def get(u, tries=14):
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
FACT.update({
 'Chile': 'The longest north-to-south country, about 4,300 km.', 'Colombia': 'Named after Christopher Columbus.',
 'Peru': 'Home of Machu Picchu, the lost city of the Incas.', 'Venezuela': 'Has the world’s highest waterfall, Angel Falls.',
 'Cuba': 'The largest island in the Caribbean.', 'Jamaica': 'The birthplace of reggae music.',
 'Costa Rica': 'Has had no army since 1949.', 'Panama': 'Its canal links the Atlantic and Pacific oceans.',
 'Ecuador': 'Named after the equator, which runs through it.', 'Bolivia': 'Has the world’s largest salt flat.',
 'Uruguay': 'Hosted and won the first football World Cup, in 1930.', 'Paraguay': 'One of only two landlocked countries in South America.',
 'Guatemala': 'Heart of the ancient Maya civilisation.', 'Haiti': 'The first country founded by formerly enslaved people.',
 'Dominican Republic': 'Shares the island of Hispaniola with Haiti.', 'Portugal': 'Once ruled an empire that stretched from Brazil to Macau.',
 'Netherlands': 'About a quarter of it lies below sea level.', 'Belgium': 'Famous for chocolate, waffles and fries.',
 'Austria': 'The birthplace of Mozart.', 'Sweden': 'Gave the world the Nobel Prizes.', 'Denmark': 'The home of LEGO.',
 'Finland': 'Has about 188,000 lakes.', 'Republic of Ireland': 'Known as the Emerald Isle.',
 'Poland': 'The homeland of Marie Curie and Chopin.', 'Czech Republic': 'Prague’s astronomical clock has run since 1410.',
 'Hungary': 'The Rubik’s Cube was invented here.', 'Romania': 'Home of Transylvania and the Dracula legend.',
 'Bulgaria': 'Has kept the same name since the year 681.', 'Serbia': 'Its capital, Belgrade, sits where the Sava meets the Danube.',
 'Croatia': 'Has more than a thousand islands.', 'Ukraine': 'The largest country entirely in Europe.',
 'Luxembourg': 'One of the smallest and richest countries in the world.', 'Malta': 'Its stone temples are older than the pyramids.',
 'Estonia': 'Skype was created here.', 'Lithuania': 'The first Soviet republic to declare independence, in 1990.',
 'Slovakia': 'Has one of the highest numbers of castles per person.', 'Slovenia': 'More than half of it is covered by forest.',
 'Vietnam': 'One of the world’s biggest coffee exporters.', 'Thailand': 'The only Southeast Asian country never colonised by Europeans.',
 'Malaysia': 'Split between a peninsula and the island of Borneo.', 'Pakistan': 'Home to K2, the world’s second-highest mountain.',
 'Bangladesh': 'Sits on the world’s largest river delta.', 'Sri Lanka': 'Famous for its Ceylon tea.',
 'Nepal': 'Home of Mount Everest; its flag is not a rectangle.', 'Bhutan': 'Measures success by Gross National Happiness.',
 'Mongolia': 'The most sparsely populated country in the world.', 'Kazakhstan': 'The largest landlocked country.',
 'Uzbekistan': 'Home of the Silk Road city of Samarkand.', 'Iran': 'Known as Persia until 1935.',
 'Iraq': 'Lies on the land of ancient Mesopotamia.', 'United Arab Emirates': 'Home of the Burj Khalifa, the world’s tallest building.',
 'Israel': 'Borders the Dead Sea, the lowest place on land.', 'Jordan': 'Home of Petra, a city carved into rock.',
 'Qatar': 'Hosted the 2022 football World Cup.', 'Kuwait': 'Its dinar is one of the most valuable currencies.',
 'Myanmar': 'Also known as Burma.', 'Cambodia': 'Home of Angkor Wat, the largest religious monument.',
 'Laos': 'The only landlocked country in Southeast Asia.', 'Maldives': 'The lowest-lying country in the world.',
 'Georgia (country)': 'One of the oldest wine-making regions in the world.', 'Armenia': 'The first country to adopt Christianity as its state religion.',
 'Lebanon': 'Has a cedar tree on its flag.', 'Oman': 'The oldest independent state in the Arab world.',
 'Ethiopia': 'The birthplace of coffee.', 'Ghana': 'One of the world’s biggest cocoa producers.',
 'Morocco': 'Just 14 km from Spain across the Strait of Gibraltar.', 'Algeria': 'The largest country in Africa.',
 'Tunisia': 'Site of the ancient city of Carthage.', 'Tanzania': 'Home of Mount Kilimanjaro, Africa’s highest peak.',
 'Uganda': 'Home to about half the world’s mountain gorillas.', 'Democratic Republic of the Congo': 'Has the world’s second-largest rainforest.',
 'Senegal': 'The westernmost country on mainland Africa.', 'Madagascar': 'Most of its wildlife is found nowhere else.',
 'Zimbabwe': 'Shares Victoria Falls with Zambia.', 'Botswana': 'Home of the Okavango Delta.',
 'Namibia': 'Has some of the world’s tallest sand dunes.', 'Rwanda': 'Known as the land of a thousand hills.',
 'Angola': 'One of Africa’s biggest oil producers.', 'Sudan': 'Has more pyramids than Egypt.',
 'Fiji': 'Made up of more than 300 islands.', 'Papua New Guinea': 'More than 800 languages are spoken here.',
 'Samoa': 'Among the first countries to see each new day.'})
SHOW = {'Republic of Ireland': 'Ireland', 'Georgia (country)': 'Georgia', 'Democratic Republic of the Congo': 'DR Congo'}
FIX = {'United States': {'area': 9833520}, 'United Kingdom': {'pop': 69281437}, 'Russia': {'pop': 146028325},
       'India': {'pop': 1480000000}, 'New Zealand': {'pop': 5330000}, 'Bangladesh': {'pop': 179300000}}
# keep the deck at 100: these have complete data but are left out
DROP = {'Slovakia', 'Slovenia', 'Bulgaria', 'Serbia', 'Lithuania', 'Estonia', 'Paraguay', 'Guatemala', 'Dominican Republic', 'Kuwait', 'Oman', 'Angola'}
def num(s):
    if not s: return None
    s = re.sub(r'<ref.*', '', s); s = re.sub(r'<!--.*?-->', '', s)
    m = re.search(r'formatnum:\s*([\d.,]+)', s) or re.search(r'(\d[\d,]*\.?\d*)', re.sub(r'\{\{[^{}|]*\}\}', '', s))
    return float(m.group(1).replace(',', '')) if m else None
strip = lambda s: html.unescape(re.sub('<[^>]+>', '', s or '')).strip()
cred = json.load(open('credits.json')); cards = []; os.makedirs('img', exist_ok=True)
for c, fact in FACT.items():
    if c in DROP: continue
    if c not in raw: print('NOT FETCHED', c); continue
    f = raw[c]; fx = FIX.get(c, {})
    area = fx.get('area') or num(f['area_km2']); pop = fx.get('pop') or num(f['population_estimate']) or num(f['population_census'])
    gdp = num((f['GDP_nominal_per_capita'] or '').replace('$', '')); hdi = num(f['HDI'])
    if not (area and pop and gdp and hdi and f['image_flag']): print('INCOMPLETE', c, area, pop, gdp, hdi); continue
    if pop < 50000 or pop / area > 30000 or gdp < 150: print('SUSPECT', c, area, pop, gdp, hdi)
    cards.append([c, SHOW.get(c, c), round(pop), round(area), round(gdp), hdi, round(pop / area, 1 if pop / area < 100 else 0), fact])
    print(c, cards[-1][2:7])
    if c in cred: continue
    flag = re.sub(r'<!--.*', '', f['image_flag']).strip(); flag = re.sub(r'^\[\[File:|\|.*$|\]\]', '', flag).strip()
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
