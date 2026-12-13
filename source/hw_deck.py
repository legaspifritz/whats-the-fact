"""Build the Hollywood deck (hollywood.json) from the facts fetched from Wikipedia (hw_raw.json)."""
import json, re, html
NOW = 2026
raw = json.load(open('hw_raw.json'))
NAME_FIX = {'Morgan Freeman': 'Morgan Freeman', 'Harrison Ford': 'Harrison Ford', 'Viola Davis': 'Viola Davis',
            'Will Smith': 'Willard Carroll Smith II', 'Robert Downey Jr.': 'Robert John Downey Jr.', 'Mark Wahlberg': 'Mark Robert Michael Wahlberg',
            'Charlize Theron': 'Charlize Theron', 'Gal Gadot': 'Gal Gadot', 'Florence Pugh': 'Florence Pugh', 'Jason Statham': 'Jason Statham'}
ACTIVE_FIX = {'Arnold Schwarzenegger': 1970, 'Mel Gibson': 1976}   # first film release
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
# the second batch of stars: rough net worth in US$ millions, and a fact line
NET2 = {'Johnny Depp': 150, 'Robert Downey Jr.': 300, 'Chris Hemsworth': 130, 'Chris Evans (actor)': 110, 'Chris Pratt': 100, 'Mark Ruffalo': 35,
 'Jeremy Renner': 80, 'Hugh Jackman': 100, 'Christian Bale': 120, 'Matt Damon': 170, 'Ben Affleck': 150, 'Matthew McConaughey': 200,
 'Joaquin Phoenix': 80, 'Anthony Hopkins': 160, 'Al Pacino': 120, 'Jack Nicholson': 400, 'Clint Eastwood': 375, 'Sylvester Stallone': 400,
 'Bruce Willis': 250, 'Mel Gibson': 425, 'Liam Neeson': 145, 'Daniel Craig': 160, 'Idris Elba': 40, 'Jamie Foxx': 170, 'Eddie Murphy': 200,
 'Adam Sandler': 440, 'Jim Carrey': 180, 'Ben Stiller': 200, 'Steve Carell': 80, 'Kevin Hart': 450, 'Vin Diesel': 225, 'Jason Statham': 90,
 'Mark Wahlberg': 400, 'Ryan Gosling': 70, 'Bradley Cooper': 120, 'Timothée Chalamet': 25, 'Tom Holland': 25, 'Robert Pattinson': 100,
 'Daniel Radcliffe': 110, 'Emma Watson': 85, 'Emma Stone': 40, 'Jennifer Lawrence': 160, 'Anne Hathaway': 80, 'Natalie Portman': 90,
 'Cate Blanchett': 95, 'Charlize Theron': 170, 'Reese Witherspoon': 440, 'Amy Adams': 60, 'Jessica Chastain': 50, 'Gal Gadot': 30,
 'Zoe Saldaña': 40, 'Salma Hayek': 200, 'Penélope Cruz': 85, "Lupita Nyong'o": 10, 'Octavia Spencer': 14, 'Whoopi Goldberg': 60,
 'Jodie Foster': 100, 'Sigourney Weaver': 60, 'Helen Mirren': 100, 'Judi Dench': 45, 'Emily Blunt': 80, 'Kristen Stewart': 70,
 'Anya Taylor-Joy': 7, 'Florence Pugh': 8, 'Pedro Pascal': 10, 'Oscar Isaac': 12, 'Michael B. Jordan': 25}
FACT2 = {
 'Johnny Depp': 'Played Captain Jack Sparrow in Pirates of the Caribbean.', 'Robert Downey Jr.': 'Played Iron Man and won an Oscar for Oppenheimer.',
 'Chris Hemsworth': 'Plays Thor in the Marvel films.', 'Chris Evans (actor)': 'Played Captain America in the Marvel films.',
 'Chris Pratt': 'Plays Star-Lord in Guardians of the Galaxy.', 'Mark Ruffalo': 'Plays Bruce Banner, the Hulk.',
 'Jeremy Renner': 'Plays the archer Hawkeye.', 'Hugh Jackman': 'Has played Wolverine for more than two decades.',
 'Christian Bale': 'Played Batman in the Dark Knight trilogy.', 'Matt Damon': 'Won an Oscar for writing Good Will Hunting.',
 'Ben Affleck': 'Directed and starred in the Best Picture winner Argo.', 'Matthew McConaughey': 'Won the Best Actor Oscar for Dallas Buyers Club.',
 'Joaquin Phoenix': 'Won the Best Actor Oscar for Joker.', 'Anthony Hopkins': 'Won Oscars for The Silence of the Lambs and The Father.',
 'Al Pacino': 'Played Michael Corleone in The Godfather.', 'Jack Nicholson': 'Has won three acting Oscars.',
 'Clint Eastwood': 'A Western star who became an Oscar-winning director.', 'Sylvester Stallone': 'Wrote and starred in Rocky.',
 'Bruce Willis': 'Played John McClane in Die Hard.', 'Mel Gibson': 'Starred in Mad Max and directed Braveheart.',
 'Liam Neeson': 'Starred in Schindler’s List and Taken.', 'Daniel Craig': 'Played James Bond in five films.',
 'Idris Elba': 'Known for Luther and for his work as a DJ.', 'Jamie Foxx': 'Won the Best Actor Oscar for playing Ray Charles.',
 'Eddie Murphy': 'Voices Donkey in the Shrek films.', 'Adam Sandler': 'A comedy star who began on Saturday Night Live.',
 'Jim Carrey': 'Known for The Mask and Ace Ventura.', 'Ben Stiller': 'Starred in Zoolander and Night at the Museum.',
 'Steve Carell': 'Played Michael Scott in The Office.', 'Kevin Hart': 'One of the world’s top-earning stand-up comedians.',
 'Vin Diesel': 'Stars as Dominic Toretto in Fast & Furious.', 'Jason Statham': 'Was a competitive diver before acting.',
 'Mark Wahlberg': 'Started out as the rapper Marky Mark.', 'Ryan Gosling': 'Played Ken in Barbie.',
 'Bradley Cooper': 'Directed and starred in A Star Is Born.', 'Timothée Chalamet': 'Plays Paul Atreides in Dune.',
 'Tom Holland': 'Plays Spider-Man in the Marvel films.', 'Robert Pattinson': 'Went from Twilight to playing Batman.',
 'Daniel Radcliffe': 'Played Harry Potter in all eight films.', 'Emma Watson': 'Played Hermione Granger in Harry Potter.',
 'Emma Stone': 'Won Best Actress Oscars for La La Land and Poor Things.', 'Jennifer Lawrence': 'Played Katniss Everdeen in The Hunger Games.',
 'Anne Hathaway': 'Won an Oscar for Les Misérables.', 'Natalie Portman': 'Won the Best Actress Oscar for Black Swan.',
 'Cate Blanchett': 'Has won two Oscars and played Galadriel.', 'Charlize Theron': 'Won the Best Actress Oscar for Monster.',
 'Reese Witherspoon': 'Starred in Legally Blonde and runs her own production company.', 'Amy Adams': 'Has been nominated for six Oscars.',
 'Jessica Chastain': 'Won the Best Actress Oscar for The Eyes of Tammy Faye.', 'Gal Gadot': 'Plays Wonder Woman.',
 'Zoe Saldaña': 'Stars in both Avatar and Guardians of the Galaxy.', 'Salma Hayek': 'Was Oscar-nominated for playing Frida Kahlo.',
 'Penélope Cruz': 'The first Spanish actress to win an Oscar.', "Lupita Nyong'o": 'Won an Oscar for 12 Years a Slave.',
 'Octavia Spencer': 'Won an Oscar for The Help.', 'Whoopi Goldberg': 'Has won an Emmy, a Grammy, an Oscar and a Tony.',
 'Jodie Foster': 'Won her first Oscar at the age of 26.', 'Sigourney Weaver': 'Played Ripley in the Alien films.',
 'Helen Mirren': 'Won an Oscar for playing Queen Elizabeth II.', 'Judi Dench': 'Played M in eight James Bond films.',
 'Emily Blunt': 'Starred in A Quiet Place and Mary Poppins Returns.', 'Kristen Stewart': 'Played Bella Swan in Twilight.',
 'Anya Taylor-Joy': 'Broke through in The Queen’s Gambit.', 'Florence Pugh': 'Was Oscar-nominated for Little Women.',
 'Pedro Pascal': 'Stars in The Mandalorian and The Last of Us.', 'Oscar Isaac': 'Played Poe Dameron in Star Wars.',
 'Michael B. Jordan': 'Stars as Adonis Creed in the Creed films.'}
NET.update(NET2); FACT.update(FACT2)
def clean(n):
    n = re.sub(r'<!--.*?-->', '', html.unescape(n)).replace('\xa0', ' ')
    return re.sub(r'\s+', ' ', n).strip()
cards, skipped = [], []
for s, v in raw.items():
    name = NAME_FIX.get(s) or clean(v['birth_name'])
    if not name or '=' in name: name = s
    act = ACTIVE_FIX.get(s) or v['active_from']
    if not (v['birth_year'] and v['films'] and act) or s not in NET: skipped.append((s, v['films'], act)); continue
    letters = len(re.findall(r'[^\W\d_]', name))
    cards.append([v['title'] or s, re.sub(r' \(.*\)$', '', s), v['birth_year'], v['films'], NET[s] * 1_000_000, letters, NOW - act, FACT[s]])
deck = {"name": "Hollywood", "color": "#d6457f", "stats": [
    {"k": "Year of birth", "u": ""}, {"k": "Film credits", "u": ""}, {"k": "Net worth (est.)", "u": "$"},
    {"k": "Letters in birth name", "u": ""}, {"k": "Years in showbiz", "u": "yrs"}],
    "note": "From each star’s English Wikipedia page as of 2026. Film credits are the rows in their Wikipedia filmography (acting, voice and producing), so treat them as approximate. Letters count the full birth name without spaces. Net worth is a rough public estimate (from sources like Forbes and Celebrity Net Worth): real figures are private.",
    "cards": cards}
json.dump(deck, open('hollywood.json', 'w'), ensure_ascii=False, indent=1)
for c in cards: print(c[1], c[2:7])
print(len(cards), 'cards; skipped', skipped)
