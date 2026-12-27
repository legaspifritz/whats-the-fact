"""Build the Philippines deck (philippines.json) from ph_raw.json: 82 provinces and 18 major cities."""
import json, re, math
raw = json.load(open('ph_raw.json'))
FACT = {
 'Abra (province)': 'Known for its bamboo crafts and the Abra River.', 'Agusan del Norte': 'Ancient balangay boats were found in Butuan, its main city.',
 'Agusan del Sur': 'Home of the Agusan Marsh, one of the country’s largest wetlands.', 'Aklan': 'Home of Boracay and the Ati-Atihan festival.',
 'Albay': 'Home of Mayon Volcano and its near-perfect cone.', 'Antique (province)': 'Known as the place where the mountains meet the sea.',
 'Apayao': 'One of the least crowded provinces in the country.', 'Aurora (province)': 'Baler here is the birthplace of Philippine surfing.',
 'Basilan': 'An island province known for rubber plantations.', 'Bataan': 'Site of the Bataan Death March in the Second World War.',
 'Batanes': 'The northernmost and smallest province.', 'Batangas': 'Home of Taal Volcano and kapeng barako coffee.',
 'Benguet': 'The salad bowl of the Philippines.', 'Biliran': 'One of the smallest provinces, once part of Leyte.',
 'Bohol': 'Home of the Chocolate Hills and the tiny tarsier.', 'Bukidnon': 'Known for its pineapple plantations.',
 'Bulacan': 'The first Philippine Republic was founded here, in Malolos.', 'Cagayan': 'The Cagayan River, the country’s longest, flows through it.',
 'Camarines Norte': 'Known for its sweet Formosa pineapples.', 'Camarines Sur': 'Naga City here hosts the Peñafrancia festival.',
 'Camiguin': 'A small island with more volcanoes than towns.', 'Capiz': 'The seafood capital of the Philippines.',
 'Catanduanes': 'Known as the Land of the Howling Winds.', 'Cavite': 'Philippine independence was declared here in 1898.',
 'Cebu': 'Magellan landed here in 1521; home of the Sinulog festival.', 'Cotabato': 'Mount Apo, the country’s highest peak, rises on its border.',
 'Davao de Oro': 'Named for its gold mines.', 'Davao del Norte': 'One of the world’s big banana-growing areas.',
 'Davao del Sur': 'Shares Mount Apo, the country’s highest peak.', 'Davao Occidental': 'One of the newest provinces, created in 2013.',
 'Davao Oriental': 'The first place in the Philippines to see the sunrise.', 'Dinagat Islands': 'An island province created in 2006.',
 'Eastern Samar': 'Magellan first reached the Philippines here, at Homonhon.', 'Guimaras': 'Famous for some of the world’s sweetest mangoes.',
 'Ifugao': 'Home of the 2,000-year-old Banaue rice terraces.', 'Ilocos Norte': 'Known for the Bangui windmills and Paoay Church.',
 'Ilocos Sur': 'Home of Vigan, a preserved Spanish colonial town.', 'Iloilo': 'Known for the Dinagyang festival and La Paz batchoy.',
 'Isabela (province)': 'The largest province on the island of Luzon.', 'Kalinga (province)': 'Home of the famous tattoo artist Whang-od.',
 'La Union': 'A surfing hotspot in northern Luzon.', 'Laguna (province)': 'The birthplace of national hero José Rizal.',
 'Lanao del Norte': 'Home of Maria Cristina Falls.', 'Lanao del Sur': 'Surrounds Lake Lanao, one of the world’s ancient lakes.',
 'Leyte (province)': 'General MacArthur landed here in 1944.', 'Maguindanao del Norte': 'Created in 2022 when Maguindanao was split in two.',
 'Maguindanao del Sur': 'The southern half of the former Maguindanao province.', 'Marinduque': 'A heart-shaped island, home of the Moriones festival.',
 'Masbate': 'The rodeo capital of the Philippines.', 'Misamis Occidental': 'Named after the old Spanish settlement of Misamis.',
 'Misamis Oriental': 'Its capital, Cagayan de Oro, is known for white-water rafting.', 'Mountain Province': 'Known for the hanging coffins of Sagada.',
 'Negros Occidental': 'The sugar bowl of the Philippines.', 'Negros Oriental': 'Dumaguete here is called the City of Gentle People.',
 'Northern Samar': 'Known for the rock formations of Biri Island.', 'Nueva Ecija': 'The rice granary of the Philippines.',
 'Nueva Vizcaya': 'A gateway to the Cagayan Valley, known for citrus fruit.', 'Occidental Mindoro': 'Home of Apo Reef, the country’s largest coral reef.',
 'Oriental Mindoro': 'Home of Puerto Galera’s beaches and dive sites.', 'Palawan': 'The largest province; home of El Nido and the Underground River.',
 'Pampanga': 'The culinary capital of the Philippines.', 'Pangasinan': 'Home of the Hundred Islands.',
 'Quezon': 'Named after President Manuel L. Quezon; home of the Pahiyas festival.', 'Quirino': 'Named after President Elpidio Quirino.',
 'Rizal (province)': 'Named after national hero José Rizal.', 'Romblon': 'The marble capital of the Philippines.',
 'Samar (province)': 'On the third-largest island in the Philippines.', 'Sarangani': 'The home province of boxer Manny Pacquiao.',
 'Siquijor': 'A small island known for folk healers and legends.', 'Sorsogon': 'You can swim with whale sharks here, in Donsol.',
 'South Cotabato': 'Home of Lake Sebu and the T’boli people.', 'Southern Leyte': 'Limasawa here is the site of the first Mass in the Philippines.',
 'Sultan Kudarat': 'Named after a 17th-century Muslim sultan.', 'Sulu': 'An island province, once the seat of a powerful sultanate.',
 'Surigao del Norte': 'Home of Siargao, the country’s surfing capital.', 'Surigao del Sur': 'Home of the Enchanted River and Tinuy-an Falls.',
 'Tarlac': 'Known as the melting pot of Central Luzon.', 'Tawi-Tawi': 'The southernmost province of the Philippines.',
 'Zambales': 'Home of Mount Pinatubo and sweet mangoes.', 'Zamboanga del Norte': 'José Rizal lived in exile here, in Dapitan.',
 'Zamboanga del Sur': 'Its capital, Pagadian, is known for its steep streets.', 'Zamboanga Sibugay': 'Created in 2001; known for rubber and oysters.',
 'Quezon City': 'The most populous city in the Philippines.', 'Manila': 'The capital, and one of the most crowded cities on Earth.',
 'Davao City': 'One of the largest cities in the world by land area.', 'Caloocan': 'Split into two separate parts, north and south.',
 'Cebu City': 'The oldest city in the Philippines.', 'Zamboanga City': 'Called Asia’s Latin City for its Spanish-based language.',
 'Taguig': 'Home of Bonifacio Global City.', 'Pasig': 'Home of the Ortigas business district.',
 'Cagayan de Oro': 'The City of Golden Friendship.', 'Makati': 'The country’s main financial centre.',
 'Iloilo City': 'The City of Love, known for the Dinagyang festival.', 'Bacolod': 'The City of Smiles, home of the MassKara festival.',
 'General Santos': 'The tuna capital of the Philippines.', 'Baguio': 'The cool summer capital, about 1,500 m above sea level.',
 'Parañaque': 'Sits beside the country’s main international airport.', 'Tacloban': 'Rebuilt after Typhoon Haiyan struck in 2013.',
 'Puerto Princesa': 'Home of an underground river you can travel by boat.', 'Angeles City': 'Grew up beside the former Clark Air Base.'}
HAND = {'Maguindanao del Norte': (3988.82, 258), 'Maguindanao del Sur': (4973.48, 287)}
def num(s):
    m = re.search(r'(\d[\d,]*\.?\d*)', re.sub(r'&#\d+;|<[^>]+>', '', s or ''))
    return float(m.group(1).replace(',', '')) if m else None
MNL = (14.5995, 120.9842)
def km(lat, lon):
    a, b, c, d = map(math.radians, (MNL[0], MNL[1], lat, lon))
    h = math.sin((c - a) / 2) ** 2 + math.cos(a) * math.cos(c) * math.sin((d - b) / 2) ** 2
    return round(6371 * 2 * math.asin(math.sqrt(h)))
cards, skipped = [], []
for t, fact in FACT.items():
    v = raw.get(t)
    if not v: skipped.append((t, 'not fetched')); continue
    pop, area, brgy, pov = num(v['population_total']), num(v['area']), num(v['barangays']), num(v['poverty_incidence'])
    area, brgy = HAND.get(t, (area, brgy))   # Wikipedia had no figures for these two new provinces
    rev = num(v['revenue']); rev = rev * 1e6 if rev and 'million' in v['revenue'] else rev * 1e9 if rev and 'billion' in v['revenue'] else None
    m = re.search(r'params=([\d.]+)_N_([\d.]+)_E', v['coordinates']) or re.search(r'params=(\d+)_(\d+)_(?:[\d.]+_)?N_(\d+)_(\d+)_(?:[\d.]+_)?E', v['coordinates'])
    if m and len(m.groups()) == 4: lat, lon = int(m.group(1)) + int(m.group(2)) / 60, int(m.group(3)) + int(m.group(4)) / 60
    elif m: lat, lon = float(m.group(1)), float(m.group(2))
    else: lat = lon = None
    if t == 'Bohol' and rev < 1e9: rev = 3.813e9   # Wikipedia shows 38.13 million, which looks like a misplaced decimal point
    if not (pop and area and brgy and pov is not None and rev and lat): skipped.append((t, pop, area, brgy, pov, rev, lat)); continue
    name = re.sub(r' \(.*\)$', '', t)
    cards.append([t, name, round(pop), round(area), round(brgy), rev, pov, 0 if t == 'Manila' else km(lat, lon), fact])
    print(name, cards[-1][2:8])
deck = {"name": "Philippines", "color": "#0038a8", "stats": [
    {"k": "Population", "u": ""}, {"k": "Area", "u": "km²"}, {"k": "Barangays", "u": ""}, {"k": "Yearly revenue", "u": "₱"},
    {"k": "Poverty rate", "u": "%"}, {"k": "Distance from Manila", "u": "km"}],
    "note": "All 82 provinces and 18 major cities, from English Wikipedia (which uses official Philippine statistics) as of 2026. Population is from the latest census. Yearly revenue is the local government’s income. Poverty rate is the share of people living below the poverty line. Distance from Manila is measured in a straight line from the centre of each place.",
    "cards": cards}
json.dump(deck, open('philippines.json', 'w'), ensure_ascii=False, indent=1)
print(len(cards), 'cards; skipped', skipped)
