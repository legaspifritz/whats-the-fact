import json,urllib.parse,sys
sys.argv=['x'];exec(open('fetch2.py').read().split('strip=')[0])
for q in ["Sirius A and B Hubble","Betelgeuse star","Polaris alpha ursae minoris","Formula One car racing 2022"]:
    r=json.loads(get('https://commons.wikimedia.org/w/api.php?action=query&format=json&list=search&srnamespace=6&srlimit=8&srsearch='+urllib.parse.quote(q)))
    print('==',q);[print('  ',x['title']) for x in r['query']['search']]
    time.sleep(3)
