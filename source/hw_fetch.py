"""Collect Hollywood deck facts from English Wikipedia: birth name, birth year, marriages,
first year active, and the number of film roles in the person's filmography table."""
import json, re, sys, time, urllib.parse, urllib.request
UA = {'User-Agent': 'CardGameBuilder/1.0 (educational card game; low volume)'}
STARS = ["Tom Hanks", "Meryl Streep", "Leonardo DiCaprio", "Denzel Washington", "Julia Roberts", "Brad Pitt",
         "Angelina Jolie", "Tom Cruise", "Nicole Kidman", "Scarlett Johansson", "Keanu Reeves", "Jennifer Lopez",
         "Morgan Freeman", "Samuel L. Jackson", "Dwayne Johnson", "Sandra Bullock", "Robert De Niro", "Harrison Ford",
         "Halle Berry", "Jackie Chan", "Kate Winslet", "Jennifer Aniston", "George Clooney", "Arnold Schwarzenegger",
         "Michelle Yeoh", "Ryan Reynolds", "Margot Robbie", "Zendaya", "Will Smith", "Viola Davis",
         "Johnny Depp", "Robert Downey Jr.", "Chris Hemsworth", "Chris Evans (actor)", "Chris Pratt", "Mark Ruffalo", "Jeremy Renner",
         "Hugh Jackman", "Christian Bale", "Matt Damon", "Ben Affleck", "Matthew McConaughey", "Joaquin Phoenix", "Anthony Hopkins",
         "Al Pacino", "Jack Nicholson", "Clint Eastwood", "Sylvester Stallone", "Bruce Willis", "Mel Gibson", "Liam Neeson",
         "Daniel Craig", "Idris Elba", "Jamie Foxx", "Eddie Murphy", "Adam Sandler", "Jim Carrey", "Ben Stiller", "Steve Carell",
         "Kevin Hart", "Vin Diesel", "Jason Statham", "Mark Wahlberg", "Ryan Gosling", "Bradley Cooper", "Timothée Chalamet",
         "Tom Holland", "Robert Pattinson", "Daniel Radcliffe", "Emma Watson", "Emma Stone", "Jennifer Lawrence", "Anne Hathaway",
         "Natalie Portman", "Cate Blanchett", "Charlize Theron", "Reese Witherspoon", "Amy Adams", "Jessica Chastain", "Gal Gadot",
         "Zoe Saldaña", "Salma Hayek", "Penélope Cruz", "Lupita Nyong'o", "Octavia Spencer", "Whoopi Goldberg", "Jodie Foster",
         "Sigourney Weaver", "Helen Mirren", "Judi Dench", "Emily Blunt", "Kristen Stewart", "Anya Taylor-Joy", "Florence Pugh",
         "Pedro Pascal", "Oscar Isaac", "Michael B. Jordan"]

def get(u, tries=6):
    for i in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read()
        except urllib.error.HTTPError as e:
            if e.code == 429: time.sleep(int(e.headers.get('Retry-After') or 0) or 10 * (i + 1)); continue
            raise
    raise Exception('gave up ' + u)

def wikitext(title):
    q = json.loads(get('https://en.wikipedia.org/w/api.php?action=query&format=json&redirects=1&prop=revisions&rvprop=content&rvslots=main&titles=' + urllib.parse.quote(title)))['query']
    p = next(iter(q['pages'].values()))
    return (p['title'], p['revisions'][0]['slots']['main']['*']) if 'revisions' in p else (None, '')

def field(t, name):
    m = re.search(r'\|\s*' + name + r'\s*=\s*(.*?)\n\s*\|\s*[a-z_ ]+\s*=', t, re.S | re.I)
    return m.group(1).strip() if m else ''

def films_in(t):
    """count rows of the first table under a Film / Films heading"""
    m = re.search(r'\n==+\s*(Film|Films|Feature films|Filmography)\s*==+\s*\n(.*?)(\n==[^=]|\Z)', t, re.S | re.I)
    if not m: return None, ''
    sec = m.group(2)
    tb = re.search(r'\{\|.*?\n\|\}', sec, re.S)
    if not tb: return None, ''
    rows = [r for r in re.split(r'\n\|-', tb.group(0))[1:] if re.search(r'\[\[|\|\s*\'\'|\{\{', r)]
    return len(rows), m.group(1)

import os
out = json.load(open('hw_raw.json')) if os.path.exists('hw_raw.json') else {}
for s in STARS:
    if s in out: continue
    title, t = wikitext(s)
    born = field(t, 'birth_date'); yr = re.search(r'(1[89]\d\d|20[012]\d)', born)
    bname = field(t, 'birth_name')
    sp = field(t, 'spouse') or field(t, 'spouses')
    marriages = len(re.findall(r'\{\{\s*marriage', sp, re.I))
    ya = field(t, 'years_active') or field(t, 'yearsactive'); y0 = re.search(r'(19\d\d|20[012]\d)', ya)
    nfilm, src = None, ''
    base = re.sub(r' \(.*\)$', '', s)
    for ft in (base + ' filmography', 'List of ' + base + ' performances', base + ' on screen and stage', base + ' on stage and screen', base + ' performances'):
        tt, ftxt = wikitext(ft)
        if tt:
            nfilm, sec = films_in(ftxt)
            if nfilm: src = tt + ' / ' + sec; break
        time.sleep(.5)
    if not nfilm:
        nfilm, sec = films_in(t)
        if nfilm: src = 'main article / ' + sec
    out[s] = {'title': title, 'birth_year': int(yr.group(1)) if yr else None, 'birth_name': re.sub(r'<ref.*?(</ref>|/>)|\{\{.*?\}\}|\[\[|\]\]', '', bname).strip(),
              'marriages': marriages, 'spouse_raw': re.sub(r'\s+', ' ', sp)[:160], 'active_from': int(y0.group(1)) if y0 else None,
              'films': nfilm, 'films_src': src}
    print(s, json.dumps({k: v for k, v in out[s].items() if k != 'spouse_raw'}, ensure_ascii=False))
    json.dump(out, open('hw_raw.json', 'w'), indent=1, ensure_ascii=False)
    time.sleep(1)
