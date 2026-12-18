"""The areas that get their own page (site/courts/<slug>.html), each with a hand-written introduction.

Keep this list short and each introduction specific: near-identical pages for every court would be
filler. To add an area: add it here, then run scripts/build_climate.py.
"""

# (slug, city as written in courts.csv, part of the region, nearby areas, introduction)
_A = [
    ("santa-monica", "Santa Monica", "Coast and Westside", ["culver-city", "beverly-hills", "torrance"],
     "Santa Monica's courts sit close to the ocean, so the sea breeze sets the schedule. Summer mornings are calm on almost every day, and by mid-afternoon the breeze is nearly always up. Winter is different: late morning is the calmest part of the day, and the afternoon wind is weaker. Temperatures stay mild all year, so wind matters far more than heat."),
    ("beverly-hills", "Beverly Hills", "Coast and Westside", ["santa-monica", "culver-city", "burbank"],
     "Beverly Hills is several miles inland, but the sea breeze still gets here on spring and summer afternoons. It is a little weaker than in Santa Monica, and it fades sooner, though summer evenings are still hit and miss. For a sure thing, start before about 10 am. Strong, match-stopping wind is uncommon here."),
    ("culver-city", "Culver City", "Coast and Westside", ["santa-monica", "beverly-hills", "torrance"],
     "Culver City lies in the path of the afternoon sea breeze. Spring and summer afternoons are reliably breezy, more so than in Beverly Hills a few miles north. The hours before mid-morning are a different story: in summer they're calm on nearly every day."),
    ("torrance", "Torrance", "Coast and Westside", ["long-beach", "culver-city", "santa-monica"],
     "Torrance has the most persistent afternoon breeze of the coastal areas we track. In spring and summer it builds before noon and is often still blowing at 7 pm, so waiting for evening doesn't help much. Mornings are the answer, and in fall and winter they stay calm longer."),
    ("long-beach", "Long Beach", "Coast and Westside", ["torrance", "huntington-beach", "anaheim"],
     "Long Beach is by the water but gets a gentler afternoon breeze than Torrance. Late mornings hold up well even in summer, when many other coastal courts have already turned breezy. It also has one of the biggest choices of public courts in the region, from El Dorado Park West in the east to Silverado Park in the west."),
    ("burbank", "Burbank", "Valleys and foothills", ["glendale", "pasadena", "beverly-hills"],
     "Burbank is sheltered from the worst of the sea breeze, so its summer afternoons are calmer than those on the coast or in the Inland Empire. The trade-off is heat: summer middays are often in the upper 80s or higher. Early evening is a real option here, because the wind usually drops while there's still light."),
    ("glendale", "Glendale", "Valleys and foothills", ["burbank", "pasadena", "arcadia"],
     "Glendale's courts are spread from the middle of the city up into the foothills around Montrose. The area is sheltered, and its summer evenings stand out: by 7 pm the wind has usually gone, which is rare on the coast and in the Inland Empire. The breeziest stretch is mid-afternoon."),
    ("pasadena", "Pasadena", "Valleys and foothills", ["glendale", "arcadia", "burbank"],
     "Pasadena is the calmest place in this guide for afternoon tennis. The sea breeze is weak by the time it gets here, and even at 3 pm in summer more than half of days are calm enough to rate Play. Heat is the thing to plan around, so in July and August the most comfortable tennis is still before lunch or close to sunset."),
    ("arcadia", "Arcadia", "Valleys and foothills", ["pasadena", "glendale", "claremont"],
     "Arcadia has remarkably still mornings, with typical gusts of only 2 to 4 mph through 11 am in spring and summer. Pasadena is next door, but the afternoons differ: a breeze fills in here from mid-afternoon and lasts into the evening. Days when the wind is strong enough to call off a match are rare."),
    ("huntington-beach", "Huntington Beach", "Orange County", ["newport-beach", "long-beach", "anaheim"],
     "Huntington Beach follows the classic beach pattern: calm early, breezy from about noon. The breeze is moderate more often than fierce, so afternoons are usually playable if you don't mind adjusting your toss. The strong, gusty days come between October and March, not in summer."),
    ("newport-beach", "Newport Beach", "Orange County", ["huntington-beach", "irvine", "anaheim"],
     "Newport Beach rarely gets hot and doesn't often get very windy, which makes it one of the more forgiving places to play all year. The breeze picks up around midday but stays moderate, and about half of summer evenings settle down again. Winter afternoons are calmer than at the other coastal areas in this guide."),
    ("irvine", "Irvine", "Orange County", ["newport-beach", "anaheim", "huntington-beach"],
     "Irvine has more public tennis sites than any other city on our map, many of them pairs of courts in neighborhood parks. It is far enough inland for the sea breeze to fade early. Late mornings are usually calm in every season, and summer evenings are the best of the four Orange County areas we track."),
    ("anaheim", "Anaheim", "Orange County", ["irvine", "long-beach", "huntington-beach"],
     "Anaheim has excellent summer mornings: calm until about 11 am on most days. The sea breeze then takes over, and it tends to hang on into the evening. Fall and winter bring a second pattern, with occasional days of strong gusts, so check the forecast before a winter match."),
    ("claremont", "Claremont", "Inland Empire", ["rancho-cucamonga", "fontana", "arcadia"],
     "Claremont is a small city with a lot of tennis courts, thanks to Cahuilla Park and the Claremont Colleges. Mornings are very calm. In spring and summer the wind climbs all afternoon and is strongest around 5 to 7 pm, so an after-work match is the hardest one to plan."),
    ("rancho-cucamonga", "Rancho Cucamonga", "Inland Empire", ["fontana", "claremont", "riverside"],
     "Rancho Cucamonga gets some of the strongest summer evening wind in the region. The sea breeze has the whole Los Angeles basin to cross and peaks here late, around 5 pm. If you can play before 11 am you will usually have calm air. If you can only play after work, winter is kinder."),
    ("fontana", "Fontana", "Inland Empire", ["rancho-cucamonga", "riverside", "claremont"],
     "Fontana is the windiest area we track, by a wide margin. It had more than twice as many days with 25 mph gusts as any other area in this guide, nearly all of them between October and April. Summer is more predictable: calm mornings, then a strong breeze from early afternoon into the evening. This is the place where checking the hourly forecast pays off most."),
    ("riverside", "Riverside", "Inland Empire", ["corona", "fontana", "rancho-cucamonga"],
     "In Riverside you plan around two things, heat and the late-afternoon wind. It had more 95-degree days than any other area in this guide, and in summer the breeze arrives just as the heat peaks. Early mornings are superb, though: in summer, 7 to 9 am is calm almost without exception."),
    ("corona", "Corona", "Inland Empire", ["riverside", "fontana", "anaheim"],
     "Corona sits near Santa Ana Canyon, a natural gap for wind between Orange County and the Inland Empire. In summer the breeze shows up earlier than in Riverside, often by 11 am, so the calm window is shorter. Start at 7 or 8 am and you will almost always beat it."),
]
AREAS = [dict(zip(("slug", "city", "part", "near", "intro"), a)) for a in _A]

# Left off the area pages because the map data looks doubtful or private (still on the map for players to rate).
UNSURE = {"Virginia Robinson Gardens", "Greystone Mansion & Gardens", "Gateway Triangle", "The Maltz Park",
          "330", "Boeing Fitness Center bldg2019"}


def courts_in(area, courts):
    """Public (park and college) courts in the area, by name. School access varies, so they're left out."""
    return sorted((c for c in courts if c["city"] == area["city"] and c["type"] != "school"
                   and c["name"] not in UNSURE and c.get("status") != "closed"), key=lambda c: c["name"])
