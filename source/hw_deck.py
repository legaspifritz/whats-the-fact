"""Build the Hollywood deck (hollywood.json) from the facts fetched from Wikipedia (hw_raw.json)."""
import json, re, html
NOW = 2026
raw = json.load(open('hw_raw.json'))
NAME_FIX = {'Morgan Freeman': 'Morgan Freeman', 'Harrison Ford': 'Harrison Ford', 'Viola Davis': 'Viola Davis',
            'Will Smith': 'Willard Carroll Smith II'}
ACTIVE_FIX = {'Arnold Schwarzenegger': 1970}   # first film release
FACT = {
 'Tom Hanks': 'Won back-to-back Best Actor Oscars, for Philadelphia and Forrest Gump.',
 'Meryl Streep': 'Holds the record for the most Oscar acting nominations.',
 'Leonardo DiCaprio': 'Won his first acting Oscar for The Revenant in 2016.',
 'Denzel Washington': 'Has won two Oscars, for Glory and Training Day.',
 'Julia Roberts': 'Won the Best Actress Oscar for Erin Brockovich.',
 'Brad Pitt': 'Won an acting Oscar for Once Upon a Time in Hollywood.',
 'Angelina Jolie': 'Won an Oscar for Girl, Interrupted and is known for humanitarian work.',
 'Tom Cruise': 'Famous for doing his own stunts, like climbing the Burj Khalifa.',
 'Nicole Kidman': 'Won the Best Actress Oscar for playing Virginia Woolf in The Hours.',
 'Scarlett Johansson': 'Played Black Widow across the Marvel films.',
 'Keanu Reeves': 'Starred as Neo in The Matrix and as John Wick.',
 'Jennifer Lopez': 'A singer and actor who co-headlined the 2020 Super Bowl halftime show.',
 'Morgan Freeman': 'Won an Oscar for Million Dollar Baby and is famous for his narrating voice.',
 'Samuel L. Jackson': 'One of the highest-grossing film actors of all time.',
 'Dwayne Johnson': 'Was a pro wrestler known as The Rock before acting.',
 'Sandra Bullock': 'Won the Best Actress Oscar for The Blind Side.',
 'Robert De Niro': 'Won Oscars for The Godfather Part II and Raging Bull.',
 'Harrison Ford': 'Played both Han Solo and Indiana Jones.',
 'Halle Berry': 'The first Black woman to win the Best Actress Oscar, for Monster’s Ball.',
 'Jackie Chan': 'Known for doing his own death-defying stunts in action comedies.',
 'Kate Winslet': 'Starred in Titanic and won an Oscar for The Reader.',
 'Jennifer Aniston': 'Played Rachel Green in the sitcom Friends.',
 'George Clooney': 'Won an acting Oscar for Syriana.',
 'Arnold Schwarzenegger': 'A bodybuilding champion who became Governor of California.',
 'Michelle Yeoh': 'The first Asian woman to win the Best Actress Oscar, for Everything Everywhere All at Once.',
 'Ryan Reynolds': 'Plays the wisecracking antihero Deadpool.',
 'Margot Robbie': 'Starred as Barbie in the 2023 hit film.',
 'Zendaya': 'Started on Disney Channel before Euphoria and Dune.',
 'Will Smith': 'Started as a rapper and starred in The Fresh Prince of Bel-Air.',
 'Viola Davis': 'Has won an Emmy, an Oscar, a Tony and a Grammy.'}
# rough public net-worth estimates in US$ millions (Forbes / Celebrity Net Worth style figures, rounded)
NET = {'Tom Hanks': 400, 'Meryl Streep': 160, 'Leonardo DiCaprio': 300, 'Denzel Washington': 280,
 'Julia Roberts': 250, 'Brad Pitt': 400, 'Angelina Jolie': 120, 'Tom Cruise': 600, 'Nicole Kidman': 250,
 'Scarlett Johansson': 165, 'Keanu Reeves': 380, 'Jennifer Lopez': 400, 'Morgan Freeman': 250,
 'Samuel L. Jackson': 250, 'Dwayne Johnson': 800, 'Sandra Bullock': 250, 'Robert De Niro': 500,
 'Harrison Ford': 300, 'Halle Berry': 90, 'Jackie Chan': 400, 'Kate Winslet': 65, 'Jennifer Aniston': 320,
 'George Clooney': 500, 'Arnold Schwarzenegger': 1100, 'Michelle Yeoh': 40, 'Ryan Reynolds': 350,
 'Margot Robbie': 60, 'Zendaya': 25, 'Will Smith': 350, 'Viola Davis': 25}
def clean(n):
    n = re.sub(r'<!--.*?-->', '', html.unescape(n)).replace('\xa0', ' ')
    return re.sub(r'\s+', ' ', n).strip()
cards, skipped = [], []
for s, v in raw.items():
    name = NAME_FIX.get(s) or clean(v['birth_name'])
    if not name or '=' in name: name = s
    act = ACTIVE_FIX.get(s) or v['active_from']
    if not (v['birth_year'] and v['films'] and act): skipped.append((s, v['films'], act)); continue
    letters = len(re.findall(r'[^\W\d_]', name))
    cards.append([v['title'] or s, s, v['birth_year'], v['films'], NET[s] * 1_000_000, letters, NOW - act, FACT[s]])
deck = {"name": "Hollywood", "color": "#d6457f", "stats": [
    {"k": "Year of birth", "u": ""}, {"k": "Film credits", "u": ""}, {"k": "Net worth (est.)", "u": "$"},
    {"k": "Letters in birth name", "u": ""}, {"k": "Years in showbiz", "u": "yrs"}],
    "note": "From each star’s English Wikipedia page as of 2026. Film credits are the rows in their Wikipedia filmography (acting, voice and producing), so treat them as approximate. Letters count the full birth name without spaces. Net worth is a rough public estimate (from sources like Forbes and Celebrity Net Worth): real figures are private.",
    "cards": cards}
json.dump(deck, open('hollywood.json', 'w'), ensure_ascii=False, indent=1)
for c in cards: print(c[1], c[2:7])
print(len(cards), 'cards; skipped', skipped)
