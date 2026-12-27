"""Fetch facts for Philippine provinces and cities (via the PH wikidata template on English Wikipedia) into ph_raw.json,
and volcano info boxes into vol_raw.json."""
import json, re, os, time, urllib.request, urllib.parse
UA = {'User-Agent': 'CardGameBuilder/1.0 (educational card game; low volume)'}
def get(u, tries=14):
    for i in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read()
        except urllib.error.HTTPError as e:
            if e.code == 429: w = int(e.headers.get('Retry-After') or 0) or 10 * (i + 1); time.sleep(w); continue
            raise
        except Exception: time.sleep(5)
    raise Exception('gave up ' + u)
api = lambda p: json.loads(get('https://en.wikipedia.org/w/api.php?' + urllib.parse.urlencode({**p, 'format': 'json', 'formatversion': 2})))
PROV = """Abra (province)|Agusan del Norte|Agusan del Sur|Aklan|Albay|Antique (province)|Apayao|Aurora (province)|Basilan|Bataan|Batanes|Batangas|Benguet|Biliran|Bohol|Bukidnon|Bulacan|Cagayan|Camarines Norte|Camarines Sur|Camiguin|Capiz|Catanduanes|Cavite|Cebu|Cotabato|Davao de Oro|Davao del Norte|Davao del Sur|Davao Occidental|Davao Oriental|Dinagat Islands|Eastern Samar|Guimaras|Ifugao|Ilocos Norte|Ilocos Sur|Iloilo|Isabela (province)|Kalinga (province)|La Union|Laguna (province)|Lanao del Norte|Lanao del Sur|Leyte (province)|Maguindanao del Norte|Maguindanao del Sur|Marinduque|Masbate|Misamis Occidental|Misamis Oriental|Mountain Province|Negros Occidental|Negros Oriental|Northern Samar|Nueva Ecija|Nueva Vizcaya|Occidental Mindoro|Oriental Mindoro|Palawan|Pampanga|Pangasinan|Quezon|Quirino|Rizal (province)|Romblon|Samar (province)|Sarangani|Siquijor|Sorsogon|South Cotabato|Southern Leyte|Sultan Kudarat|Sulu|Surigao del Norte|Surigao del Sur|Tarlac|Tawi-Tawi|Zambales|Zamboanga del Norte|Zamboanga del Sur|Zamboanga Sibugay""".split('|')
CITY = """Quezon City|Manila|Davao City|Caloocan|Cebu City|Zamboanga City|Taguig|Pasig|Cagayan de Oro|Makati|Iloilo City|Bacolod|General Santos|Baguio|Parañaque|Tacloban|Puerto Princesa|Angeles City""".split('|')
KEYS = ['population_total', 'area', 'household', 'electorate', 'coordinates', 'poverty_incidence', 'revenue', 'population_as_of']
out = json.load(open('ph_raw.json')) if os.path.exists('ph_raw.json') else {}
for kind, names in (('province', PROV), ('city', CITY)):
    for t in names:
        if t in out: continue
        txt = '¦'.join('{{PH wikidata|%s}}' % k for k in KEYS) + '¦{{PH barangay count|{{wikidata|label|raw}}}}'
        q = api({'action': 'expandtemplates', 'title': t, 'text': txt, 'prop': 'wikitext'})
        v = q['expandtemplates']['wikitext'].split('¦')
        out[t] = {'kind': kind, **{k: v[i].strip() for i, k in enumerate(KEYS)}, 'barangays': v[len(KEYS)].strip()}
        print(t, '|', out[t]['population_total'], out[t]['area'], out[t]['barangays'], out[t]['poverty_incidence'], re.sub(r'&#\d+;', '', out[t]['revenue'])[:22])
        json.dump(out, open('ph_raw.json', 'w'), ensure_ascii=False, indent=1); time.sleep(1.2)
print(len(out), 'places')
VOL = """Mayon|Taal Volcano|Mount Pinatubo|Kanlaon|Mount Bulusan|Mount Apo|Mount Hibok-Hibok|Mount Fuji|Sakurajima|Mount Aso|Mount Unzen|Mount Ontake|Mount Asama|Krakatoa|Mount Tambora|Mount Merapi|Mount Bromo|Mount Agung|Mount Rinjani|Semeru|Kelud|Mount Sinabung|Mount Vesuvius|Mount Etna|Stromboli|Vulcano (island)|Santorini caldera|Teide|Cumbre Vieja|Eyjafjallajökull|Hekla|Katla (volcano)|Grímsvötn|Askja|Krafla|Fagradalsfjall|Mount Elbrus|Mount Ararat|Mount Damavand|Mount Kilimanjaro|Mount Kenya|Mount Nyiragongo|Nyamuragira|Ol Doinyo Lengai|Mount Cameroon|Erta Ale|Piton de la Fournaise|Mount St. Helens|Mount Rainier|Mount Hood|Mount Shasta|Lassen Peak|Mount Baker|Mount Mazama|Yellowstone Caldera|Mauna Loa|Mauna Kea|Kīlauea|Haleakalā|Mount Redoubt|Novarupta|Mount Katmai|Mount Spurr|Augustine Volcano|Mount Pavlof|Mount Cleveland (Alaska)|Popocatépetl|Pico de Orizaba|Volcán de Colima|Parícutin|El Chichón|Volcán de Fuego|Pacaya|Santa María (volcano)|Arenal Volcano|Poás Volcano|Irazú Volcano|Masaya Volcano|Soufrière Hills Volcano|Mount Pelée|La Soufrière (Saint Vincent)|Cotopaxi|Chimborazo|Tungurahua|Nevado del Ruiz|Galeras|Ojos del Salado|Villarrica (volcano)|Llaima|Osorno (volcano)|Calbuco (volcano)|Chaitén (volcano)|Mount Erebus|Mount Ruapehu|Mount Ngauruhoe|Mount Taranaki|Whakaari / White Island|Mount Tarawera|Klyuchevskaya Sopka|Shiveluch|Bezymianny|Avachinsky|Paektu Mountain|Hallasan|Mount Yasur|Hunga Tonga–Hunga Haʻapai|Tavurvur|Ulawun|Manam|Barren Island (Andaman Islands)|Mount Tongariro|Mount Mayon|Nevado Sajama|Licancabur|Mount Meru (Tanzania)|Mount Karisimbi|Mount Etna""".split('|')
vol = json.load(open('vol_raw.json')) if os.path.exists('vol_raw.json') else {}
for t in dict.fromkeys(VOL):
    if t in vol: continue
    try: q = api({'action': 'parse', 'page': t, 'prop': 'wikitext', 'section': 0, 'redirects': 1})
    except Exception as e: print('FAIL', t, e); continue
    if 'parse' not in q: print('MISSING', t); vol[t] = None; continue
    w = q['parse']['wikitext']; f = {'title': q['parse']['title']}
    for k in ['elevation_m', 'elevation_ft', 'elevation', 'prominence_m', 'prominence_ft', 'prominence', 'last_eruption', 'coordinates', 'type', 'age']:
        m = re.search(r'\n\s*\|\s*' + k + r'\s*=([^\n]*)', w)
        f[k] = m.group(1).strip() if m else ''
    vol[t] = f
    print(t, '|', f['elevation_m'][:10], '|', f['prominence_m'][:10], '|', f['last_eruption'][:50], '|', f['coordinates'][:40])
    json.dump(vol, open('vol_raw.json', 'w'), ensure_ascii=False, indent=1); time.sleep(1.2)
print(len(vol), 'volcanoes')
