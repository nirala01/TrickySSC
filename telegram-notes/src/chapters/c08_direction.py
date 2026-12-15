from lib import *

COMP_EN = svg_compass({"N": "North", "NE": "NE", "E": "East", "SE": "SE", "S": "South", "SW": "SW", "W": "West", "NW": "NW"})
COMP_HI = svg_compass({"N": "उत्तर", "NE": "उ-पू", "E": "पूर्व", "SE": "द-पू", "S": "दक्षिण", "SW": "द-प", "W": "पश्चिम", "NW": "उ-प"})
PATH = svg_path([(0, 0), (0, 10), (5, 10), (5, 6), (8, 6)], ["O", "A", "B", "C", "D"], h=210, scale=16, origin=(190, 192),
                notes=[(146, 116, "10 km"), (214, 26, "5 km"), (280, 66, "4 km"), (290, 88, "3 km")])

EN = f"""
{box("key","Where it comes in CGL","Direction sense gives 1 question in most Tier 1 shifts. Three types: <b>net distance and direction</b> after several walks, <b>turns</b> (right/left, clockwise degrees) and <b>shadow</b> questions.")}

<h2>1. The eight directions</h2>
{COMP_EN}
{ul(["Angle between two main directions (N and E) = 90°. Between a main and the next corner (N and NE) = 45°.",
     "<b>Right turn = clockwise 90°</b>, <b>left turn = anticlockwise 90°</b> — from the direction the person is facing, not from the page.",
     "Opposite pairs: N–S, E–W, NE–SW, NW–SE."])}
{box("trick","Turn table","Facing N → right = E, left = W · Facing E → right = S, left = N · Facing S → right = W, left = E · Facing W → right = N, left = S.")}

<h2>2. Net distance — add North–South and East–West separately</h2>
{steps(["Write every walk as +N / −S and +E / −W.",
        "Add all the North–South parts and all the East–West parts.",
        "If one total is zero, the answer is the other total. If both are non-zero, use Pythagoras: distance = √(x² + y²).",
        "Direction = combine them: e.g. North 6 and East 8 → North-East of the start."])}
{box("trick","Pythagoras triplets (no square roots needed)","3-4-<b>5</b> · 6-8-<b>10</b> · 5-12-<b>13</b> · 8-15-<b>17</b> · 7-24-<b>25</b> · 9-12-<b>15</b> · 12-16-<b>20</b>")}

<div class="keep"><h2>3. Solved example — path</h2>
{box("ex","Question","Starting from O, a man walks 10 km North, turns right and walks 5 km, turns right and walks 4 km, then turns left and walks 3 km. How far and in which direction is he from O?")}
{PATH}
{ul(["North–South: +10 − 4 = <b>6 km North</b>.",
     "East–West: +5 + 3 = <b>8 km East</b>.",
     "Distance = √(6² + 8²) = <b>10 km</b>, towards the <b>North-East</b>."])}</div>

<h2>4. Degree turns</h2>
{ul(["Clockwise turns add degrees; anticlockwise turns subtract.",
     "Take N = 0°, NE = 45°, E = 90°, SE = 135°, S = 180°, SW = 225°, W = 270°, NW = 315°."])}
{box("ex","Example","A man faces North-East. He turns 90° anticlockwise and then 180° clockwise. Final direction? 45° − 90° = −45° = 315° (NW); 315° + 180° = 495° − 360° = 135° → <b>South-East</b>.")}

<h2>5. Shadow questions</h2>
{table(["Time", "Sun is in the", "Shadow falls towards"], [
  ["Morning (sunrise)", "East", "<b>West</b>"], ["Evening (sunset)", "West", "<b>East</b>"],
  ["Around 12 noon", "Overhead", "Almost no shadow — questions avoid this"]])}
{box("ex","Example","One morning, Ravi stands so that his shadow falls exactly to his right. Which direction is he facing? Morning shadow points West → his right is West → he faces <b>South</b>.")}
{box("trap","Traps","Turn from the person's facing direction, not from the top of the page. · 'Towards the starting point' asks for direction from the end point back to the start — the reverse. · In shadow questions find the shadow's direction first, then fix the person.")}

<h2>6. Practice questions</h2>
{practice([
 "Ram walks 4 km East, turns left and walks 3 km. How far is he from the start?",
 "Facing North, a man turns right, then right again, then left. Which direction is he facing now?",
 "A man facing South-East turns 135° anticlockwise. Which direction is he facing now?",
 "In the evening, Sita's shadow falls to her left. Which direction is she facing?",
 "A walks 6 km North and then 8 km West. How far and in which direction is he from the start?",
 "B walks 5 km South, turns left and walks 3 km, turns left again and walks 5 km. Where is he from the start?"],
 "Answers:", ["5 km (North-East)", "East", "North", "South", "10 km, North-West", "3 km East"])}
"""

HI = f"""
{box("key","CGL में कहाँ आता है","दिशा ज्ञान से अधिकांश Tier 1 शिफ़्ट में 1 प्रश्न आता है। तीन प्रकार: कई बार चलने के बाद <b>कुल दूरी और दिशा</b>, <b>मुड़ना</b> (दाएँ/बाएँ, घड़ी की दिशा में डिग्री) और <b>छाया</b> वाले प्रश्न।")}

<h2>1. आठ दिशाएँ</h2>
{COMP_HI}
{ul(["दो मुख्य दिशाओं (उत्तर और पूर्व) के बीच कोण = 90°। मुख्य दिशा और अगले कोने (उत्तर और उत्तर-पूर्व) के बीच = 45°।",
     "<b>दाएँ मुड़ना = दक्षिणावर्त 90°</b>, <b>बाएँ मुड़ना = वामावर्त 90°</b> — व्यक्ति जिस ओर देख रहा है उससे, पन्ने से नहीं।",
     "विपरीत जोड़े: उत्तर–दक्षिण, पूर्व–पश्चिम, उत्तर-पूर्व–दक्षिण-पश्चिम, उत्तर-पश्चिम–दक्षिण-पूर्व।"])}
{box("trick","मुड़ने की तालिका","उत्तर की ओर → दाएँ = पूर्व, बाएँ = पश्चिम · पूर्व की ओर → दाएँ = दक्षिण, बाएँ = उत्तर · दक्षिण की ओर → दाएँ = पश्चिम, बाएँ = पूर्व · पश्चिम की ओर → दाएँ = उत्तर, बाएँ = दक्षिण।")}

<h2>2. कुल दूरी — उत्तर–दक्षिण और पूर्व–पश्चिम अलग-अलग जोड़िए</h2>
{steps(["हर चाल को +उत्तर / −दक्षिण और +पूर्व / −पश्चिम में लिखिए।",
        "सभी उत्तर–दक्षिण भाग और सभी पूर्व–पश्चिम भाग जोड़िए।",
        "एक योग शून्य हो तो उत्तर दूसरा योग है। दोनों शून्य न हों तो पाइथागोरस: दूरी = √(x² + y²)।",
        "दिशा = दोनों को मिलाइए: जैसे उत्तर 6 और पूर्व 8 → प्रारंभ से उत्तर-पूर्व।"])}
{box("trick","पाइथागोरस त्रिक (वर्गमूल की ज़रूरत नहीं)","3-4-<b>5</b> · 6-8-<b>10</b> · 5-12-<b>13</b> · 8-15-<b>17</b> · 7-24-<b>25</b> · 9-12-<b>15</b> · 12-16-<b>20</b>")}

<div class="keep"><h2>3. हल उदाहरण — रास्ता</h2>
{box("ex","प्रश्न","बिंदु O से एक व्यक्ति 10 km उत्तर चलता है, दाएँ मुड़कर 5 km, फिर दाएँ मुड़कर 4 km, फिर बाएँ मुड़कर 3 km चलता है। वह O से कितनी दूर और किस दिशा में है?")}
{PATH}
{ul(["उत्तर–दक्षिण: +10 − 4 = <b>6 km उत्तर</b>।",
     "पूर्व–पश्चिम: +5 + 3 = <b>8 km पूर्व</b>।",
     "दूरी = √(6² + 8²) = <b>10 km</b>, <b>उत्तर-पूर्व</b> दिशा में।"])}</div>

<h2>4. डिग्री में मुड़ना</h2>
{ul(["दक्षिणावर्त मुड़ने पर डिग्री जोड़िए; वामावर्त पर घटाइए।",
     "उत्तर = 0°, उत्तर-पूर्व = 45°, पूर्व = 90°, दक्षिण-पूर्व = 135°, दक्षिण = 180°, दक्षिण-पश्चिम = 225°, पश्चिम = 270°, उत्तर-पश्चिम = 315°।"])}
{box("ex","उदाहरण","एक व्यक्ति उत्तर-पूर्व की ओर है। वह 90° वामावर्त और फिर 180° दक्षिणावर्त मुड़ता है। अंतिम दिशा? 45° − 90° = −45° = 315° (उत्तर-पश्चिम); 315° + 180° = 495° − 360° = 135° → <b>दक्षिण-पूर्व</b>।")}

<h2>5. छाया वाले प्रश्न</h2>
{table(["समय", "सूर्य किस दिशा में", "छाया किस ओर"], [
  ["सुबह (सूर्योदय)", "पूर्व", "<b>पश्चिम</b>"], ["शाम (सूर्यास्त)", "पश्चिम", "<b>पूर्व</b>"],
  ["दोपहर 12 बजे के आसपास", "सिर के ऊपर", "लगभग कोई छाया नहीं — प्रश्न इससे बचते हैं"]])}
{box("ex","उदाहरण","एक सुबह रवि ऐसे खड़ा है कि उसकी छाया ठीक उसके दाएँ पड़ती है। वह किस ओर देख रहा है? सुबह छाया पश्चिम की ओर → उसका दायाँ = पश्चिम → वह <b>दक्षिण</b> की ओर देख रहा है।")}
{box("trap","जाल","व्यक्ति जिस ओर देख रहा है वहाँ से मुड़िए, पन्ने के ऊपर से नहीं। · 'प्रारंभिक बिंदु की ओर' पूछे तो अंतिम बिंदु से प्रारंभ की दिशा बताइए — उल्टी दिशा। · छाया वाले प्रश्न में पहले छाया की दिशा निकालिए, फिर व्यक्ति की।")}

<h2>6. अभ्यास प्रश्न</h2>
{practice([
 "राम 4 km पूर्व चलता है, बाएँ मुड़कर 3 km चलता है। वह प्रारंभ से कितनी दूर है?",
 "उत्तर की ओर देखता व्यक्ति दाएँ, फिर दाएँ, फिर बाएँ मुड़ता है। अब वह किस ओर देख रहा है?",
 "दक्षिण-पूर्व की ओर देखता व्यक्ति 135° वामावर्त मुड़ता है। अब वह किस ओर है?",
 "शाम को सीता की छाया उसके बाएँ पड़ती है। वह किस ओर देख रही है?",
 "A, 6 km उत्तर और फिर 8 km पश्चिम चलता है। वह प्रारंभ से कितनी दूर और किस दिशा में है?",
 "B, 5 km दक्षिण चलता है, बाएँ मुड़कर 3 km, फिर बाएँ मुड़कर 5 km चलता है। वह प्रारंभ से कहाँ है?"],
 "उत्तर:", ["5 km (उत्तर-पूर्व)", "पूर्व", "उत्तर", "दक्षिण", "10 km, उत्तर-पश्चिम", "3 km पूर्व"])}
"""

CHAPTER = {
  "slug": "direction-distance", "subject": "reasoning",
  "title": {"en": "Direction & Distance — Tricky Notes", "hi": "दिशा एवं दूरी — ट्रिकी नोट्स"},
  "sub": {"en": "Eight directions, turn table, net-distance method, Pythagoras triplets, degree turns and shadow questions",
          "hi": "आठ दिशाएँ, मुड़ने की तालिका, कुल दूरी विधि, पाइथागोरस त्रिक, डिग्री में मुड़ना और छाया वाले प्रश्न"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-direction-distance-questions.html", "notes": "direction-distance-notes.html", "hub": {"section": "reasoning", "name": "Direction & Distance", "icon": "🧭"},
  "caption": {"en": ["Right turn = clockwise 90° from where you FACE",
                     "Add N–S and E–W separately, then Pythagoras",
                     "Morning shadow → West · Evening shadow → East",
                     "Triplets: 3-4-5 · 6-8-10 · 5-12-13 · 8-15-17"],
              "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "A man walks 6 km North and then 8 km East. How far is he from the start?", "hi": "एक व्यक्ति 6 km उत्तर और फिर 8 km पूर्व चलता है। वह प्रारंभ से कितनी दूर है?"},
     "o": ["14 km", "10 km", "12 km", "8 km"], "a": 1, "e": "√(6² + 8²) = 10 km (North-East)."},
    {"q": {"en": "One morning, Ravi's shadow falls exactly to his right. Which direction is he facing?", "hi": "एक सुबह रवि की छाया ठीक उसके दाएँ पड़ती है। वह किस ओर देख रहा है?"},
     "o": ["North", "South", "East", "West"], "a": 1, "e": "Morning shadow points West; his right is West → he faces South."},
    {"q": {"en": "Facing North-East, a man turns 90° anticlockwise, then 180° clockwise. He now faces…", "hi": "उत्तर-पूर्व की ओर देखता व्यक्ति 90° वामावर्त, फिर 180° दक्षिणावर्त मुड़ता है। अब वह किस ओर है?"},
     "o": ["North-West", "South-East", "South-West", "East"], "a": 1, "e": "45° − 90° = 315° (NW); + 180° = 135° → South-East."}],
}
