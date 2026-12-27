import json
A=json.load(open('animals.json'))
decks={
"animals":{"name":"Animals","color":"#2f8f4e","stats":[
  {"k":"Top speed","u":"km/h"},{"k":"Weight","u":"kg"},{"k":"Length / height","u":"m"},{"k":"Lifespan","u":"yrs"},{"k":"Pregnancy / egg time","u":"days"}],
 "note":"Typical adult figures, rounded. Top speeds are short bursts; birds of prey are timed in a dive, sea animals swimming.",
 "cards":A},
"cars":{"name":"Cars","color":"#d23b2f","stats":[
  {"k":"Top speed","u":"km/h"},{"k":"0–100 km/h","u":"s"},{"k":"Power","u":"hp"},{"k":"Weight","u":"kg"},{"k":"Year launched","u":""}],
 "note":"Manufacturer or widely reported figures for the standard version, rounded.",
 "cards":[
 ["Bugatti Chiron","Bugatti Chiron",420,2.4,1500,1995,2016,"Its top speed is electronically limited to 420 km/h for road tyres."],
 ["Bugatti Veyron","Bugatti Veyron",407,2.5,1001,1888,2005,"The first production car with over 1,000 horsepower."],
 ["Rimac Nevera","Rimac Nevera",412,1.97,1914,2300,2021,"An all-electric hypercar with one motor for each wheel."],
 ["McLaren F1","McLaren F1",386,3.2,627,1138,1992,"The driver sits in the middle, with a passenger on each side."],
 ["LaFerrari","Ferrari LaFerrari",350,2.6,963,1585,2013,"A hybrid: a V12 engine helped by an electric motor."],
 ["Porsche 918 Spyder","Porsche 918 Spyder",345,2.6,887,1674,2013,"Can drive about 19 km on electric power alone."],
 ["Lamborghini Aventador","Lamborghini Aventador",350,2.9,700,1575,2011,"Its doors open upwards, scissor-style."],
 ["Tesla Model S","Tesla Model S Plaid",322,2.1,1020,2162,2021,"A family saloon quicker off the line than most supercars."],
 ["Ford GT","Ford GT (2017)",348,3.0,656,1385,2017,"Named after the race car that won Le Mans four years running."],
 ["Nissan GT-R","Nissan GT-R",315,2.9,565,1740,2007,"Each engine is hand-built by a single technician."],
 ["Chevrolet Corvette (C8)","Corvette C8",312,2.9,495,1530,2020,"The first Corvette with its engine behind the driver."],
 ["Toyota Supra","Toyota GR Supra",250,4.3,340,1500,2019,"Developed together with BMW, sharing parts with the Z4."],
 ["Mazda MX-5","Mazda MX-5",214,6.5,181,1060,2015,"The best-selling two-seat sports car in history."],
 ["Volkswagen Golf GTI","VW Golf GTI",250,6.3,245,1460,2020,"The original 1976 GTI helped invent the hot hatch."],
 ["Fiat 500 (2007)","Fiat 500",160,12.9,69,865,2007,"A modern remake of the tiny 1957 Italian classic."],
 ["Formula One car","Formula One car",360,2.6,1000,798,2024,"Makes so much downforce it could in theory drive upside down."],
 ["Koenigsegg Agera","Koenigsegg Agera RS",447,2.8,1360,1395,2015,"Set a production-car record averaging 447 km/h in 2017."],
 ["Land Rover Defender","Land Rover Defender",191,6.1,400,2300,2020,"Can wade through water 90 cm deep."]
]},
"jets":{"name":"Aircraft","color":"#2d6fd2","stats":[
  {"k":"Top speed","u":"km/h"},{"k":"Range","u":"km"},{"k":"Max take-off weight","u":"t"},{"k":"Length","u":"m"},{"k":"First flight","u":""}],
 "note":"Published figures for the main version, rounded. Military ranges are ferry ranges.",
 "cards":[
 ["Concorde","Concorde",2180,7250,185,61.7,1969,"Flew London to New York in about 3.5 hours."],
 ["Boeing 747","Boeing 747",988,13450,397,70.7,1969,"The original jumbo jet, built for over 50 years."],
 ["Airbus A380","Airbus A380",945,15200,575,72.7,2005,"The largest passenger airliner, with two full decks."],
 ["Boeing 787 Dreamliner","Boeing 787",954,14010,254,62.8,2009,"Half of it is made from carbon-fibre composites."],
 ["Lockheed SR-71 Blackbird","SR-71 Blackbird",3540,5400,78,32.7,1964,"Still the fastest air-breathing jet ever flown."],
 ["Lockheed Martin F-22 Raptor","F-22 Raptor",2410,3000,38,18.9,1997,"Can cruise faster than sound without afterburners."],
 ["Lockheed Martin F-35 Lightning II","F-35 Lightning II",1930,2200,31.8,15.7,2006,"The B version can land straight down like a helicopter."],
 ["General Dynamics F-16 Fighting Falcon","F-16 Fighting Falcon",2120,4220,19.2,15.1,1974,"Over 4,600 have been built for 25 air forces."],
 ["Eurofighter Typhoon","Eurofighter Typhoon",2495,3790,23.5,16.0,1994,"Built by a team of four European countries."],
 ["Mikoyan-Gurevich MiG-25","MiG-25 Foxbat",3000,1730,37,19.8,1964,"Built largely of steel to survive the heat of Mach 3."],
 ["North American X-15","X-15 rocket plane",7274,450,15.4,15.5,1959,"Flew to the edge of space; still the fastest crewed aircraft."],
 ["Antonov An-225 Mriya","Antonov An-225",850,15400,640,84,1988,"The heaviest aircraft ever built; destroyed in 2022."],
 ["Northrop B-2 Spirit","B-2 Spirit",1010,11000,170,21,1989,"A flying wing designed to be nearly invisible to radar."],
 ["Lockheed C-130 Hercules","C-130 Hercules",592,3800,70,29.8,1954,"In production for over 65 years, the longest of any military plane."],
 ["Supermarine Spitfire","Supermarine Spitfire",582,760,3.0,9.1,1936,"Its curved elliptical wing gave it superb handling."],
 ["Wright Flyer","Wright Flyer",48,0.26,0.34,6.4,1903,"The first powered flight lasted 12 seconds."],
 ["Cessna 172","Cessna 172",302,1290,1.1,8.3,1955,"The most produced aircraft in history, over 45,000 built."],
 ["Gulfstream G650","Gulfstream G650",982,13000,45,30.4,2009,"A business jet that can fly New York to Tokyo non-stop."]
]},
"elements":{"name":"Elements","color":"#8a3fc2","stats":[
  {"k":"Atomic number","u":""},{"k":"Atomic mass","u":"u"},{"k":"Melting point","u":"°C"},{"k":"Density","u":"g/cm³"},{"k":"Boiling point","u":"°C"}],
 "note":"Standard values, rounded. Densities of gases are at 0 °C. Carbon turns straight into gas, so its sublimation point is shown as its boiling point.",
 "cards":[
 ["Hydrogen","Hydrogen",1,1.008,-259,0.00009,-253,"Makes up about 74% of all normal matter in the universe."],
 ["Helium","Helium",2,4.003,-272,0.00018,-269,"Found on the Sun before it was found on Earth."],
 ["Lithium","Lithium",3,6.94,181,0.534,1330,"So light it floats on oil; powers phone batteries."],
 ["Carbon","Carbon",6,12.011,3550,2.27,3642,"Diamond and pencil graphite are both pure carbon."],
 ["Nitrogen","Nitrogen",7,14.007,-210,0.00125,-196,"Makes up about 78% of the air we breathe."],
 ["Oxygen","Oxygen",8,15.999,-218,0.00143,-183,"Liquid oxygen is pale blue and magnetic."],
 ["Neon","Neon",10,20.18,-249,0.0009,-246,"Glows red-orange in signs when electricity passes through it."],
 ["Sodium","Sodium",11,22.99,98,0.97,883,"A soft metal that fizzes violently in water."],
 ["Magnesium","Magnesium",12,24.305,650,1.74,1090,"Burns with a blinding white flame, used in fireworks."],
 ["Aluminium","Aluminium",13,26.98,660,2.70,2470,"Once worth more than gold; now in every drinks can."],
 ["Silicon","Silicon",14,28.085,1414,2.33,3265,"The heart of every computer chip."],
 ["Sulfur","Sulfur",16,32.06,115,2.07,445,"Gives rotten eggs and volcanoes their smell."],
 ["Chlorine","Chlorine",17,35.45,-102,0.0032,-34,"A green gas used to keep swimming pools clean."],
 ["Potassium","Potassium",19,39.10,63,0.89,759,"Bananas are a good source; it melts below 64 °C."],
 ["Calcium","Calcium",20,40.08,842,1.55,1484,"The main mineral in your bones and teeth."],
 ["Titanium","Titanium",22,47.87,1668,4.51,3287,"As strong as steel but about 45% lighter."],
 ["Iron","Iron",26,55.85,1538,7.87,2862,"Earth's core is mostly iron."],
 ["Copper","Copper",29,63.55,1085,8.96,2562,"Turns green over time, like the Statue of Liberty."],
 ["Silver","Silver",47,107.87,962,10.49,2162,"The best conductor of electricity of any element."],
 ["Tin","Tin",50,118.71,232,7.29,2602,"Mixed with copper it makes bronze, giving the Bronze Age its name."],
 ["Iodine","Iodine",53,126.90,114,4.93,184,"A dark solid that turns straight into purple vapour."],
 ["Tungsten","Tungsten",74,183.84,3422,19.25,5930,"Has the highest melting point of any metal."],
 ["Osmium","Osmium",76,190.23,3033,22.59,5012,"The densest naturally occurring element."],
 ["Platinum","Platinum",78,195.08,1768,21.45,3825,"Used in car exhausts to clean up fumes."],
 ["Gold","Gold",79,196.97,1064,19.3,2970,"One gram can be beaten into a sheet of about 1 m²."],
 ["Mercury (element)","Mercury",80,200.59,-39,13.53,357,"The only metal that is liquid at room temperature."],
 ["Lead","Lead",82,207.2,327,11.34,1749,"The Romans used it for water pipes; it is toxic."],
 ["Uranium","Uranium",92,238.03,1132,19.1,4131,"A fuel for nuclear power stations."]
]},
"space":{"name":"Space","color":"#e0812b","stats":[
  {"k":"Diameter","u":"km"},{"k":"Mass","u":"× Earth"},{"k":"Distance from Sun","u":"km"},{"k":"Age","u":"years"}],
 "note":"Best current estimates, rounded; star, planet and galaxy figures carry wide margins. Distances to the Moon and moons use their planet's distance. Spacecraft show their widest part, their distance from the Sun in 2026 and their age since launch.",
 "cards":[
 ["Sun","Sun",1392700,333000,0,4.6e9,"Holds 99.8% of all the mass in our solar system."],
 ["Mercury (planet)","Mercury",4879,0.055,5.79e7,4.5e9,"A year on Mercury is only 88 Earth days."],
 ["Venus","Venus",12104,0.815,1.082e8,4.5e9,"The hottest planet, at about 465 °C, thanks to its thick clouds."],
 ["Earth","Earth",12742,1,1.496e8,4.54e9,"The only place known to have life."],
 ["Moon","The Moon",3475,0.0123,1.496e8,4.51e9,"Drifts about 3.8 cm further from Earth every year."],
 ["Mars","Mars",6779,0.107,2.279e8,4.5e9,"Home to Olympus Mons, the tallest volcano in the solar system."],
 ["Jupiter","Jupiter",139820,317.8,7.785e8,4.5e9,"Its Great Red Spot is a storm wider than Earth."],
 ["Saturn","Saturn",116460,95.2,1.434e9,4.5e9,"So light for its size that it would float in a giant bathtub."],
 ["Uranus","Uranus",50724,14.5,2.871e9,4.5e9,"Spins on its side, like a rolling ball."],
 ["Neptune","Neptune",49244,17.1,4.495e9,4.5e9,"Has the fastest winds in the solar system, over 2,000 km/h."],
 ["Pluto","Pluto",2377,0.0022,5.906e9,4.5e9,"A dwarf planet with a heart-shaped plain of nitrogen ice."],
 ["Ceres (dwarf planet)","Ceres",939,0.00016,4.14e8,4.5e9,"The largest object in the asteroid belt."],
 ["Titan (moon)","Titan",5150,0.0225,1.434e9,4.5e9,"A moon of Saturn with lakes of liquid methane."],
 ["Ganymede (moon)","Ganymede",5268,0.025,7.785e8,4.5e9,"The largest moon in the solar system, bigger than Mercury."],
 ["Io (moon)","Io",3643,0.015,7.785e8,4.5e9,"The most volcanic place in the solar system."],
 ["Halley's Comet","Halley's Comet",11,3.7e-11,2.67e9,4.6e9,"Visible from Earth every 76 years; next in 2061."],
 ["Sirius","Sirius",2380000,686000,8.14e13,2.4e8,"The brightest star in the night sky."],
 ["Betelgeuse","Betelgeuse",1.06e9,5.7e6,5.2e15,1e7,"A red supergiant that will one day explode as a supernova."],
 ["Proxima Centauri","Proxima Centauri",214000,40600,4.01e13,4.85e9,"The closest star to the Sun, 4.2 light-years away."],
 ["Polaris","Polaris",5.2e7,1.8e6,4.1e15,7e7,"The North Star, which barely moves in the night sky."],
 ["Vega","Vega",3.3e6,700000,2.37e14,4.55e8,"Spins so fast it bulges at its equator."],
 ["Orion Nebula","Orion Nebula",2.27e14,6.7e8,1.27e16,2e6,"A star nursery you can see with the naked eye."],
 ["Milky Way","Milky Way",9.5e17,5e17,2.46e17,1.36e10,"Our home galaxy, with 100 to 400 billion stars."],
 ["Andromeda Galaxy","Andromeda Galaxy",2.08e18,3.3e17,2.37e19,1e10,"Will collide with the Milky Way in about 4.5 billion years."]
]}}
from more_cards import EXTRA
CAP={'elements':100,'space':100}
PICK={}
for k,rows in EXTRA.items():
    have={c[0] for c in decks[k]['cards']}
    pick=PICK.get(k)
    rows=[r for r in rows if r[0] not in have and (not pick or r[0] in pick)]
    decks[k]['cards']+=rows[:max(0,CAP.get(k,32)-len(decks[k]['cards']))]  # about 32 cards per deck, like a classic pack
import os
if os.path.exists('volcanoes.json'): decks['volcano']=json.load(open('volcanoes.json'))  # built by vol_deck.py from Wikipedia
if os.path.exists('philippines.json'): decks['ph']=json.load(open('philippines.json'))  # built by ph_deck.py from Wikipedia
decks['countries']=json.load(open('countries.json'))  # built by ct_deck.py from Wikipedia
decks['history']=json.load(open('history.json'))  # built by hist_deck.py
decks['stars']=json.load(open('hollywood.json'))  # built by hw_deck.py from Wikipedia
decks['naruto']=json.load(open('naruto.json'))  # built by nar_deck.py from Narutopedia
decks['potter']=json.load(open('potter.json'))  # built by hp_deck.py from the Harry Potter Wiki
json.dump(decks,open('decks.json','w'),ensure_ascii=False)
print({k:len(v['cards']) for k,v in decks.items()})
