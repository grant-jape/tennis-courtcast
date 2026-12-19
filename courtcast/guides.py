"""The written guides (site/guides/<slug>.html). {{name}} marks a table or number that pages.py fills from data."""

GUIDES = [
    {"slug": "best-time-to-play", "title": "The best time of day to play tennis in Greater Los Angeles",
     "desc": "When courts are calm, by season and area, from a year of hourly forecasts for 18 parts of Southern California.",
     "body": """
<p class="lead">If you only remember one thing: play in the morning. In every area we track, summer mornings are calm far more often than summer afternoons.</p>
<p>We took a year of hourly forecasts for 18 areas, from Santa Monica to Riverside, and scored each hour with the same rules as the CourtCast map. "Playable" below means a score of 7 or more: dry, not too hot or cold, and gusts under 8 mph.</p>
<h2>Why mornings win</h2>
<p>Overnight the land cools and the air settles. After sunrise the ground warms faster than the ocean, warm air rises over the land, and cooler air flows in from the sea to replace it. That is the sea breeze. It usually starts at the coast late in the morning, works its way inland, and fades in the evening.</p>
<p>So the calm window closes at different times in different places. The table shows how often summer hours were playable.</p>
<h2>Summer, area by area</h2>
{{summer}}
<h2>What the table says</h2>
<ul>
<li><strong>Near the coast</strong>, aim to finish by about 11 am. In most places the breeze is up by lunchtime.</li>
<li><strong>In Burbank, Glendale and Pasadena</strong>, evenings work too. The breeze is weaker and dies down while it's still light.</li>
<li><strong>In the Inland Empire</strong>, early mornings are calm almost every day, but evenings are the windiest of all. The breeze peaks there around 5 pm.</li>
</ul>
<h2>Winter is different</h2>
<p>From December to February the sea breeze is weak, so midday becomes a good choice: it's warmer, and in many areas nearly as calm as the early morning. What ruins winter tennis is rain and the occasional day of strong, dry wind.</p>
{{winter}}
<h2>If afternoons are all you have</h2>
<p>A low number doesn't mean you can't play. Most breezy afternoons rate Iffy, not Skip: the wind will move your toss, but it's still tennis. Our <a href="playing-in-wind.html">guide to playing in wind</a> covers what to change. Or pick a more sheltered area from the <a href="../courts/index.html">list of areas</a>.</p>
"""},
    {"slug": "playing-in-wind", "title": "Playing tennis in wind: what it does to the ball and what to change",
     "desc": "How far wind pushes a serve toss, a rally ball and a lob, how much is too much, and simple adjustments that help.",
     "body": """
<p class="lead">A tennis ball is light for its size, so wind moves it more than most players expect. Here is how much, and what you can do about it.</p>
<h2>How far the ball gets pushed</h2>
<p>We ran a simple physics model of a tennis ball in a steady crosswind. These are the sideways distances by the time the ball arrives:</p>
<div class="tw"><table>
<tr><th>Crosswind</th><th>Serve toss</th><th>Rally ball (60 mph)</th><th>Lob</th></tr>
<tr><td>10 mph</td><td>8 in (0.2 m)</td><td>2 ft 4 in (0.7 m)</td><td>8 ft (2.4 m)</td></tr>
<tr><td>15 mph</td><td>1 ft 4 in (0.4 m)</td><td>3 ft 7 in (1.1 m)</td><td>12 ft (3.7 m)</td></tr>
<tr><td>20 mph</td><td>2 ft 4 in (0.7 m)</td><td>5 ft (1.5 m)</td><td>17 ft (5.2 m)</td></tr>
<tr><td>25 mph</td><td>3 ft 3 in (1.0 m)</td><td>6 ft 3 in (1.9 m)</td><td>22 ft (6.8 m)</td></tr>
</table></div>
<p>A doubles alley is 4 ft 6 in wide. At 20 mph, a rally ball aimed at the singles sideline can drift across the whole alley. The longer a ball is in the air, the more it moves, which is why lobs suffer most.</p>
<h2>Gusts are worse than steady wind</h2>
<p>You can aim for a steady 12 mph breeze: after a few games you know where the ball will go. A gust arrives after you've already committed to the shot. That's why gusts count most in the CourtCast score, and why a forecast that only shows average wind can look better than the court feels.</p>
<h2>How much is too much?</h2>
<ul>
<li><span class="band play">Play</span> Gusts up to 7 mph. You'll barely think about it.</li>
<li><span class="band iffy">Iffy</span> Gusts of 8 to 24 mph. The low end is a nuisance, and the high end is a different game.</li>
<li><span class="band skip">Skip</span> Gusts of 25 mph or more. The serve toss moves about a yard.</li>
</ul>
<p>These cut-offs are judgment calls for recreational players. If a breeze doesn't bother you, tell CourtCast in its setup and it will suggest breezier times as well.</p>
<h2>What to change</h2>
<ul>
<li><strong>Toss lower.</strong> Less time in the air means less drift. If the toss gets away, catch it and start again.</li>
<li><strong>Aim farther inside the lines.</strong> In a crosswind, aim toward the side the wind comes from.</li>
<li><strong>Keep your feet moving.</strong> Take small steps right up to contact, because the ball may shift late.</li>
<li><strong>Into the wind, hit higher and harder.</strong> The wind holds the ball up, so you can swing freely. Drop shots work well from this end.</li>
<li><strong>With the wind behind you, add topspin.</strong> Balls carry long, and spin brings them down.</li>
<li><strong>Go easy on lobs.</strong> With the wind behind you they sail, and in a crosswind they're a gamble.</li>
</ul>
<h2>Or go somewhere calmer</h2>
<p>Wind varies a lot over short distances here. On a typical summer afternoon, Pasadena is much calmer than Rancho Cucamonga. Check the Wind layer on the <a href="../#layer=wind">live map</a>, or see <a href="best-time-to-play.html">which hours are usually calm</a>.</p>
"""},
    {"slug": "santa-ana-winds", "title": "Santa Ana winds and tennis: when they come and where it's worst",
     "desc": "What Santa Ana winds are, which months bring the windiest days, and which Southern California areas get hit hardest.",
     "body": """
<p class="lead">Most wind in Southern California is a mild breeze off the ocean. Santa Anas are the opposite: dry, gusty wind from the desert that can make a sunny day unplayable.</p>
<h2>What they are</h2>
<p>When high pressure builds over the inland deserts, air flows downhill toward the coast. It squeezes through mountain passes and canyons, speeding up as it goes, and it warms and dries on the way down. The season runs roughly from fall through early spring.</p>
<p>The result is confusing if you only look at a weather icon. The sky can be blue and the temperature comfortable while gusts top 30 mph.</p>
<h2>Where strong wind is most common</h2>
<p>This table counts days in the past year with at least one daylight hour of gusts at 25 mph or more. Not every one was a Santa Ana, since winter storms bring wind too.</p>
{{windy}}
<p>Fontana stands out. It sits below the Cajon Pass, one of the main gaps the wind pours through. Arcadia and Claremont see far fewer of these days, even though they aren't far away.</p>
<h2>When it happens</h2>
{{months}}
<h2>How to plan around them</h2>
<ul>
<li><strong>Check gusts, not just wind speed.</strong> Average wind hides the problem. CourtCast shows gusts for every court and hour.</li>
<li><strong>Look at another area.</strong> These winds follow canyons and passes, so it can be rough in one city and quiet 15 miles away.</li>
<li><strong>Look at other hours.</strong> Strong wind may ease for part of the day. The hourly strip on each court's card shows when.</li>
<li><strong>Take it seriously.</strong> Strong gusts can bring down branches and knock over windscreens and benches. If there's a high wind or fire warning, skip tennis and follow local advice.</li>
</ul>
"""},
    {"slug": "courts-after-rain", "title": "How long do tennis courts take to dry after rain?",
     "desc": "Why wet hard courts are risky, what speeds up drying, how CourtCast scores the hours after rain, and how to check a court.",
     "body": """
<p class="lead">As a rule of thumb, a hard court needs about an hour of sun or wind after light rain. Shade, cold and puddles can stretch that to several hours.</p>
<h2>Why not just play?</h2>
<p>Hard courts are a thin painted surface over concrete or asphalt. A film of water makes them slippery, and the painted lines can be the slickest part. Tennis is full of sudden stops, so a damp court is an easy way to get hurt. Wet balls also get heavy and wear out quickly.</p>
<h2>What decides how fast a court dries</h2>
<ul>
<li><strong>Sun.</strong> A court in full sun can be ready long before a shaded one at the same park.</li>
<li><strong>Wind.</strong> A light breeze carries moisture away. It's the one time tennis players should be glad of it.</li>
<li><strong>Temperature and humidity.</strong> Cool, damp mornings are slow. Rain that ends overnight can leave courts wet well after sunrise.</li>
<li><strong>The court itself.</strong> Older courts often have low spots that hold puddles.</li>
</ul>
<h2>How CourtCast scores it</h2>
<div class="tw"><table>
<tr><th>When it rained (0.01 in or more)</th><th>Effect on the 0–10 score</th></tr>
<tr><td>This hour</td><td>Score is 0</td></tr>
<tr><td>In the last hour</td><td>5 points off: still wet</td></tr>
<tr><td>2 to 3 hours ago</td><td>2.5 points off: drying, with puddles possible</td></tr>
</table></div>
<p>These are fixed rules, and they don't know about shade or drainage at your court. After heavy rain, give it longer than the score suggests.</p>
<h2>A quick check at the court</h2>
<ol>
<li>Look for dark patches. A damp court is darker than a dry one.</li>
<li>Press your shoe on a line and twist. If it slides, wait.</li>
<li>Check behind the baseline and in the shade, not just the middle of the court.</li>
</ol>
<p>If there are only a few puddles, a squeegee or an old towel can save you a long wait.</p>
<h2>How often does it rain?</h2>
<p>Not often. Over the past year, the areas we track had between {{wetmin}} and {{wetmax}} days with at least a tenth of an inch of rain. Showers can be patchy, so the next town over may be dry. Check the Rain layer on the <a href="../#layer=rain">live map</a>.</p>
"""},
]
