"""Build the History deck (history.json). Birth year and age are entered by hand from standard references;
Wikipedia language count and article size come from the English Wikipedia API (cached in hist_raw.json)."""
import json, re, time, os, urllib.request, urllib.parse
UA = {'User-Agent': 'CardGameBuilder/1.0 (educational card game; low volume)'}
def get(u, tries=6):
    for i in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read()
        except urllib.error.HTTPError as e:
            if e.code == 429: w = int(e.headers.get('Retry-After') or 0) or 10 * (i + 1); print('  429, waiting', w); time.sleep(w); continue
            raise
    raise Exception('gave up ' + u)
# Wikipedia title, card name, year born (negative = BC), age at death, fact
P = [
 ["Ramesses II","Ramesses II",-1303,90,"Egyptian pharaoh who ruled for 66 years."],
 ["Tutankhamun","Tutankhamun",-1341,18,"The boy pharaoh whose tomb was found almost untouched in 1922."],
 ["Hammurabi","Hammurabi",-1810,60,"Babylonian king famous for one of the first written law codes."],
 ["Confucius","Confucius",-551,72,"Chinese teacher whose ideas shaped East Asia for 2,500 years."],
 ["Pericles","Pericles",-495,66,"Led Athens in its golden age and built the Parthenon."],
 ["Socrates","Socrates",-470,71,"Greek philosopher who taught by asking questions."],
 ["Plato","Plato",-428,80,"Founded the Academy in Athens, one of the first universities."],
 ["Aristotle","Aristotle",-384,62,"Studied almost everything and tutored Alexander the Great."],
 ["Alexander the Great","Alexander the Great",-356,32,"Built an empire from Greece to India and never lost a battle."],
 ["Ashoka","Ashoka",-304,72,"Indian emperor who turned from war to peace."],
 ["Archimedes","Archimedes",-287,75,"Greek inventor who shouted Eureka! in the bath."],
 ["Qin Shi Huang","Qin Shi Huang",-259,49,"First emperor of China; buried with the Terracotta Army."],
 ["Hannibal","Hannibal",-247,64,"Crossed the Alps with war elephants to attack Rome."],
 ["Cicero","Cicero",-106,63,"Rome’s greatest public speaker."],
 ["Julius Caesar","Julius Caesar",-100,55,"Roman general who was stabbed on the Ides of March."],
 ["Cleopatra","Cleopatra",-69,39,"The last active pharaoh of Egypt."],
 ["Augustus","Augustus",-63,75,"The first Roman emperor; August is named after him."],
 ["Nero","Nero",37,30,"Roman emperor blamed for the Great Fire of Rome."],
 ["Marcus Aurelius","Marcus Aurelius",121,58,"Roman emperor and philosopher who wrote Meditations."],
 ["Constantine the Great","Constantine the Great",272,65,"First Roman emperor to become Christian."],
 ["Attila","Attila the Hun",406,47,"Ruler of the Huns, feared across the Roman Empire."],
 ["Justinian I","Justinian I",482,83,"Byzantine emperor who built the Hagia Sophia."],
 ["Charlemagne","Charlemagne",748,65,"King of the Franks, crowned emperor in 800."],
 ["Alfred the Great","Alfred the Great",849,50,"English king who held off the Vikings."],
 ["Avicenna","Ibn Sina (Avicenna)",980,57,"Persian doctor whose medical book was used for 600 years."],
 ["William the Conqueror","William the Conqueror",1028,59,"Won the Battle of Hastings in 1066."],
 ["Eleanor of Aquitaine","Eleanor of Aquitaine",1124,80,"Queen of France, then queen of England."],
 ["Saladin","Saladin",1137,55,"Sultan who retook Jerusalem in 1187."],
 ["Richard I of England","Richard the Lionheart",1157,41,"Crusader king of England."],
 ["Genghis Khan","Genghis Khan",1162,65,"Founded the Mongol Empire, the largest land empire ever."],
 ["Kublai Khan","Kublai Khan",1215,78,"Mongol ruler who founded China’s Yuan dynasty."],
 ["Thomas Aquinas","Thomas Aquinas",1225,49,"One of the most influential thinkers of the Middle Ages."],
 ["Marco Polo","Marco Polo",1254,69,"Venetian merchant who travelled to China."],
 ["Dante Alighieri","Dante",1265,56,"Italian poet who wrote the Divine Comedy."],
 ["Mansa Musa","Mansa Musa",1280,57,"Emperor of Mali, often called the richest person in history."],
 ["Ibn Battuta","Ibn Battuta",1304,64,"Travelled about 117,000 km across the medieval world."],
 ["Zheng He","Zheng He",1371,62,"Chinese admiral who led huge treasure fleets to Africa."],
 ["Johannes Gutenberg","Johannes Gutenberg",1400,68,"Invented the printing press with movable type in Europe."],
 ["Joan of Arc","Joan of Arc",1412,19,"A teenage farm girl who led French armies."],
 ["Christopher Columbus","Christopher Columbus",1451,54,"Sailed across the Atlantic in 1492."],
 ["Leonardo da Vinci","Leonardo da Vinci",1452,67,"Painted the Mona Lisa and sketched flying machines."],
 ["Nicolaus Copernicus","Copernicus",1473,70,"Showed that the Earth goes around the Sun."],
 ["Michelangelo","Michelangelo",1475,88,"Painted the Sistine Chapel ceiling."],
 ["Ferdinand Magellan","Ferdinand Magellan",1480,41,"Led the first voyage around the world; died in the Philippines."],
 ["Martin Luther","Martin Luther",1483,62,"Started the Protestant Reformation in 1517."],
 ["Henry VIII","Henry VIII",1491,55,"English king who married six times."],
 ["Suleiman the Magnificent","Suleiman the Magnificent",1494,71,"Longest-reigning sultan of the Ottoman Empire."],
 ["Elizabeth I","Elizabeth I",1533,69,"Queen of England when the Spanish Armada was defeated."],
 ["Akbar","Akbar the Great",1542,63,"Mughal emperor known for religious tolerance."],
 ["Tokugawa Ieyasu","Tokugawa Ieyasu",1543,73,"Shogun who united Japan."],
 ["William Shakespeare","William Shakespeare",1564,52,"Wrote Hamlet, Macbeth and Romeo and Juliet."],
 ["Galileo Galilei","Galileo",1564,77,"Discovered Jupiter’s moons with his telescope."],
 ["Louis XIV","Louis XIV",1638,76,"The Sun King; ruled France for 72 years."],
 ["Isaac Newton","Isaac Newton",1643,84,"Worked out the laws of motion and gravity."],
 ["Peter the Great","Peter the Great",1672,52,"Modernised Russia and founded Saint Petersburg."],
 ["Johann Sebastian Bach","J. S. Bach",1685,65,"German composer who had 20 children."],
 ["Benjamin Franklin","Benjamin Franklin",1706,84,"Flew a kite in a storm to study lightning."],
 ["Catherine the Great","Catherine the Great",1729,67,"Russia’s longest-ruling empress."],
 ["George Washington","George Washington",1732,67,"The first president of the United States."],
 ["Marie Antoinette","Marie Antoinette",1755,37,"The last queen of France before the revolution."],
 ["Wolfgang Amadeus Mozart","Mozart",1756,35,"Was composing music by the age of five."],
 ["Napoleon","Napoleon",1769,51,"French emperor who conquered much of Europe."],
 ["Ludwig van Beethoven","Beethoven",1770,56,"Composed some of his greatest music while deaf."],
 ["Simón Bolívar","Simón Bolívar",1783,47,"Led six South American countries to independence."],
 ["Abraham Lincoln","Abraham Lincoln",1809,56,"US president who ended slavery."],
 ["Charles Darwin","Charles Darwin",1809,73,"Explained evolution by natural selection."],
 ["Karl Marx","Karl Marx",1818,64,"Wrote The Communist Manifesto."],
 ["Queen Victoria","Queen Victoria",1819,81,"Reigned over the British Empire for 63 years."],
 ["Florence Nightingale","Florence Nightingale",1820,90,"Founded modern nursing."],
 ["Thomas Edison","Thomas Edison",1847,84,"Held over 1,000 patents, including the practical light bulb."],
 ["Emperor Meiji","Emperor Meiji",1852,59,"Oversaw Japan’s rapid modernisation."],
 ["Vincent van Gogh","Vincent van Gogh",1853,37,"Sold very few paintings in his lifetime."],
 ["Nikola Tesla","Nikola Tesla",1856,86,"Pioneer of the AC electricity we use today."],
 ["José Rizal","José Rizal",1861,35,"National hero of the Philippines; a writer and doctor."],
 ["Sun Yat-sen","Sun Yat-sen",1866,58,"First president of the Republic of China."],
 ["Marie Curie","Marie Curie",1867,66,"The first person to win two Nobel Prizes."],
 ["Mahatma Gandhi","Mahatma Gandhi",1869,78,"Led India to independence through non-violence."],
 ["Winston Churchill","Winston Churchill",1874,90,"Britain’s prime minister during the Second World War."],
 ["Albert Einstein","Albert Einstein",1879,76,"Came up with the theory of relativity."],
 ["Pablo Picasso","Pablo Picasso",1881,91,"Co-founded Cubism and made about 50,000 artworks."],
 ["Charlie Chaplin","Charlie Chaplin",1889,88,"Silent film star known for the Little Tramp."],
 ["Amelia Earhart","Amelia Earhart",1897,39,"The first woman to fly solo across the Atlantic."],
 ["Walt Disney","Walt Disney",1901,65,"Created Mickey Mouse and built Disneyland."],
 ["Frida Kahlo","Frida Kahlo",1907,47,"Mexican painter famous for her self-portraits."],
 ["Mother Teresa","Mother Teresa",1910,87,"Nun who cared for the poor in Kolkata."],
 ["Alan Turing","Alan Turing",1912,41,"Codebreaker and a father of computer science."],
 ["Rosa Parks","Rosa Parks",1913,92,"Refused to give up her bus seat in 1955."],
 ["John F. Kennedy","John F. Kennedy",1917,46,"US president who set the goal of landing on the Moon."],
 ["Nelson Mandela","Nelson Mandela",1918,95,"Spent 27 years in prison, then became South Africa’s president."],
 ["Martin Luther King Jr.","Martin Luther King Jr.",1929,39,"Civil rights leader who gave the I Have a Dream speech."],
 ["Anne Frank","Anne Frank",1929,15,"Wrote her famous diary while hiding during the Second World War."],
 ["Neil Armstrong","Neil Armstrong",1930,82,"The first person to walk on the Moon."],
 ["Elvis Presley","Elvis Presley",1935,42,"The King of Rock and Roll."],
 ["Bruce Lee","Bruce Lee",1940,32,"Martial artist who made kung fu films world famous."],
 ["Muhammad Ali","Muhammad Ali",1942,74,"Three-time world heavyweight boxing champion."],
 ["Stephen Hawking","Stephen Hawking",1942,76,"Physicist who explained black holes to the world."],
 ["Steve Jobs","Steve Jobs",1955,56,"Co-founded Apple and launched the iPhone."],
 ["Diana, Princess of Wales","Princess Diana",1961,36,"Known as the People’s Princess."],
]
KEEP = {"Ramesses II","Tutankhamun","Confucius","Socrates","Aristotle","Alexander the Great","Qin Shi Huang","Julius Caesar","Cleopatra",
 "Charlemagne","Saladin","Genghis Khan","Marco Polo","Mansa Musa","Joan of Arc",
 "Leonardo da Vinci","Ferdinand Magellan","Elizabeth I","William Shakespeare","Galileo Galilei","Isaac Newton","George Washington","Wolfgang Amadeus Mozart","Napoleon",
 "Abraham Lincoln","Charles Darwin","José Rizal","Marie Curie","Mahatma Gandhi","Albert Einstein","Nelson Mandela","Martin Luther King Jr."}
P = [p for p in P if p[0] in KEEP]; assert len(P) == 32
raw = json.load(open('hist_raw.json')) if os.path.exists('hist_raw.json') else {}
for p in P:
    t = p[0]
    if t in raw: continue
    q = json.loads(get('https://en.wikipedia.org/w/api.php?' + urllib.parse.urlencode({'action': 'query', 'titles': t, 'prop': 'langlinks|info', 'lllimit': 500, 'format': 'json', 'formatversion': 2, 'redirects': 1})))
    pg = q['query']['pages'][0]
    raw[t] = {'langs': len(pg.get('langlinks', [])) + 1, 'bytes': pg.get('length'), 'title': pg['title']}
    print(t, raw[t]); json.dump(raw, open('hist_raw.json', 'w'), ensure_ascii=False, indent=1); time.sleep(1.2)
cards = []
for t, name, born, age, fact in P:
    r = raw[t]
    cards.append([t, name, born, age, r['langs'], round(r['bytes'] / 1000), len(re.findall(r'[^\W\d_]', name)), fact])
deck = {"name": "History", "color": "#8a6d3b", "stats": [
    {"k": "Year born", "u": ""}, {"k": "Age at death", "u": "yrs"}, {"k": "Fame: Wikipedia languages", "u": ""},
    {"k": "Wikipedia article size", "u": "KB"}, {"k": "Letters in name", "u": ""}],
    "note": "Famous people from ancient times to the modern age. Birth years and ages are the commonly accepted ones; for ancient and medieval people they are often estimates. Fame counts how many language editions of Wikipedia have an article about the person, and article size is the length of the English one (both checked in 2026). Letters count the name shown on the card.",
    "cards": cards}
json.dump(deck, open('history.json', 'w'), ensure_ascii=False, indent=1)
print(len(cards), 'cards')
