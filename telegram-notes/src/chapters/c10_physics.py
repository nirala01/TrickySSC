from lib import *

EN = f"""
{box("key","Where it comes in CGL","General Science gives 3–5 questions in every GK section, and Physics is the biggest share. The same facts repeat: <b>SI units, instruments, laws and everyday applications</b>.")}

<h2>1. The 7 SI base units</h2>
{table(["Quantity", "SI unit", "Quantity", "SI unit"], [
  ["Length", "metre (m)", "Electric current", "ampere (A)"],
  ["Mass", "kilogram (kg)", "Temperature", "kelvin (K)"],
  ["Time", "second (s)", "Amount of substance", "mole (mol)"],
  ["Luminous intensity", "candela (cd)", "", ""]])}
{box("trick","Hook","'<b>M</b>y <b>K</b>id <b>S</b>ays <b>A</b>ll <b>K</b>ids <b>M</b>ust <b>C</b>limb' — metre, kilogram, second, ampere, kelvin, mole, candela.")}

<h2>2. Derived units asked most</h2>
{table(["Quantity", "Unit", "Quantity", "Unit"], [
  ["Force", "newton (N)", "Pressure", "pascal (Pa)"],
  ["Work / energy", "joule (J)", "Power", "watt (W)"],
  ["Frequency", "hertz (Hz)", "Electric charge", "coulomb (C)"],
  ["Potential difference", "volt (V)", "Resistance", "ohm (Ω)"],
  ["Magnetic flux", "weber (Wb)", "Magnetic field (flux density)", "tesla (T)"],
  ["Power of a lens", "dioptre (D)", "Loudness of sound", "decibel (dB)"]])}
{box("trap","Units that are not what they sound like","<b>Light year</b> and <b>parsec</b> measure <b>distance</b>, not time. · 1 <b>horsepower</b> = 746 W. · 1 <b>kWh</b> (one 'unit' of electricity) = 3.6 × 10⁶ J. · 1 <b>angstrom</b> = 10⁻¹⁰ m. · 1 nautical mile = 1,852 m.")}

<h2>3. Instruments and what they measure</h2>
{table(["Instrument", "Measures", "Instrument", "Measures"], [
  ["Barometer", "Atmospheric pressure", "Hygrometer", "Humidity"],
  ["Lactometer", "Purity (density) of milk", "Hydrometer", "Density of liquids"],
  ["Ammeter", "Electric current", "Voltmeter", "Potential difference"],
  ["Galvanometer", "Small currents", "Seismograph", "Earthquake waves"],
  ["Anemometer", "Wind speed", "Odometer", "Distance travelled by a vehicle"],
  ["Pyrometer", "Very high temperatures", "Altimeter", "Altitude"],
  ["Sphygmomanometer", "Blood pressure", "Manometer", "Pressure of gases"]])}

<h2>4. Laws and where you see them</h2>
{table(["Law", "Everyday example"], [
  ["Newton's 1st law (inertia)", "Passengers fall forward when a moving bus stops suddenly"],
  ["Newton's 2nd law (F = ma)", "A cricketer pulls his hands back while catching — more time, less force"],
  ["Newton's 3rd law (action–reaction)", "Rocket and jet propulsion, recoil of a gun, swimming"],
  ["Archimedes' principle", "Ships float; we feel lighter in water"],
  ["Pascal's law", "Hydraulic lift, hydraulic brakes, hydraulic press"],
  ["Bernoulli's principle", "Lift on an aeroplane wing; roofs blown off in storms"],
  ["Ohm's law (V = IR)", "Current is proportional to voltage at constant temperature"]])}

<h2>5. Sound and light — favourite facts</h2>
{ul(["Sound needs a medium; it <b>cannot travel in vacuum</b>. It is fastest in <b>solids</b>, then liquids, then gases. Speed in air ≈ <b>343 m/s</b> at 20 °C.",
     "Human hearing: <b>20 Hz to 20,000 Hz</b>. Below = infrasonic (earthquakes, elephants); above = ultrasonic (bats, dolphins, SONAR, ultrasound scans).",
     "Speed of light in vacuum ≈ <b>3 × 10⁸ m/s</b>.",
     "<b>Sky is blue</b> — scattering of light. <b>Danger signals are red</b> — red scatters least.",
     "<b>Rainbow</b> — dispersion, refraction and internal reflection in raindrops.",
     "<b>Diamond sparkles</b> and <b>optical fibre</b> works — total internal reflection.",
     "Concave mirror: shaving mirror, dentist's mirror, torch and headlight reflectors. Convex mirror: rear-view mirror (wider view).",
     "<b>Myopia</b> (near-sightedness) → concave lens. <b>Hypermetropia</b> (far-sightedness) → convex lens."])}

<h2>6. Temperature</h2>
{ul(["<b>F = 9C/5 + 32</b> and <b>K = C + 273</b> (273.15 exactly).",
     "<b>−40°</b> is the same on Celsius and Fahrenheit.",
     "Normal body temperature ≈ 37 °C = 98.6 °F. Absolute zero = 0 K = −273.15 °C."])}
{box("ex","Example","Convert 100 °F to Celsius: C = (F − 32) × 5/9 = 68 × 5/9 ≈ <b>37.8 °C</b>.")}

<h2>7. Practice questions</h2>
{practice([
 "What is the SI unit of power?",
 "Which instrument measures the purity of milk?",
 "Light year is a unit of…?",
 "Which law explains the working of a hydraulic brake?",
 "At what temperature are Celsius and Fahrenheit readings equal?",
 "Which lens corrects myopia?",
 "Why do passengers fall forward when a bus stops suddenly?"],
 "Answers:", ["Watt", "Lactometer", "Distance", "Pascal's law", "−40°", "Concave lens", "Inertia of motion (Newton's 1st law)"])}
"""

HI = f"""
{box("key","CGL में कहाँ आता है","सामान्य विज्ञान से हर GK खंड में 3–5 प्रश्न आते हैं, और उनमें भौतिकी का हिस्सा सबसे बड़ा है। वही तथ्य बार-बार आते हैं: <b>SI इकाइयाँ, उपकरण, नियम और रोज़मर्रा के उपयोग</b>।")}

<h2>1. 7 SI मूल इकाइयाँ</h2>
{table(["राशि", "SI इकाई", "राशि", "SI इकाई"], [
  ["लंबाई", "मीटर (m)", "विद्युत धारा", "ऐम्पियर (A)"],
  ["द्रव्यमान", "किलोग्राम (kg)", "ताप", "केल्विन (K)"],
  ["समय", "सेकंड (s)", "पदार्थ की मात्रा", "मोल (mol)"],
  ["ज्योति तीव्रता", "कैंडेला (cd)", "", ""]])}
{box("trick","ट्रिक","'<b>M</b>y <b>K</b>id <b>S</b>ays <b>A</b>ll <b>K</b>ids <b>M</b>ust <b>C</b>limb' — मीटर, किलोग्राम, सेकंड, ऐम्पियर, केल्विन, मोल, कैंडेला।")}

<h2>2. सबसे ज़्यादा पूछी जाने वाली व्युत्पन्न इकाइयाँ</h2>
{table(["राशि", "इकाई", "राशि", "इकाई"], [
  ["बल", "न्यूटन (N)", "दाब", "पास्कल (Pa)"],
  ["कार्य / ऊर्जा", "जूल (J)", "शक्ति", "वाट (W)"],
  ["आवृत्ति", "हर्ट्ज़ (Hz)", "विद्युत आवेश", "कूलॉम (C)"],
  ["विभवांतर", "वोल्ट (V)", "प्रतिरोध", "ओम (Ω)"],
  ["चुंबकीय फ्लक्स", "वेबर (Wb)", "चुंबकीय क्षेत्र (फ्लक्स घनत्व)", "टेस्ला (T)"],
  ["लेंस की क्षमता", "डायोप्टर (D)", "ध्वनि की प्रबलता", "डेसिबल (dB)"]])}
{box("trap","जो इकाइयाँ जैसी लगती हैं वैसी नहीं हैं","<b>प्रकाश वर्ष</b> और <b>पारसेक</b> <b>दूरी</b> की इकाइयाँ हैं, समय की नहीं। · 1 <b>अश्व शक्ति</b> = 746 W। · 1 <b>kWh</b> (बिजली की एक 'यूनिट') = 3.6 × 10⁶ J। · 1 <b>एंगस्ट्रॉम</b> = 10⁻¹⁰ m। · 1 समुद्री मील = 1,852 m।")}

<h2>3. उपकरण और वे क्या मापते हैं</h2>
{table(["उपकरण", "मापता है", "उपकरण", "मापता है"], [
  ["बैरोमीटर", "वायुमंडलीय दाब", "हाइग्रोमीटर", "आर्द्रता"],
  ["लैक्टोमीटर", "दूध की शुद्धता (घनत्व)", "हाइड्रोमीटर", "द्रवों का घनत्व"],
  ["ऐमीटर", "विद्युत धारा", "वोल्टमीटर", "विभवांतर"],
  ["गैल्वेनोमीटर", "अल्प धारा", "सिस्मोग्राफ", "भूकंप तरंगें"],
  ["एनीमोमीटर", "वायु की गति", "ओडोमीटर", "वाहन द्वारा तय दूरी"],
  ["पाइरोमीटर", "बहुत उच्च ताप", "अल्टीमीटर", "ऊँचाई"],
  ["स्फिग्मोमैनोमीटर", "रक्तचाप", "मैनोमीटर", "गैसों का दाब"]])}

<h2>4. नियम और वे कहाँ दिखते हैं</h2>
{table(["नियम", "रोज़मर्रा का उदाहरण"], [
  ["न्यूटन का पहला नियम (जड़त्व)", "चलती बस अचानक रुके तो यात्री आगे की ओर गिरते हैं"],
  ["न्यूटन का दूसरा नियम (F = ma)", "कैच लेते समय क्रिकेटर हाथ पीछे खींचता है — अधिक समय, कम बल"],
  ["न्यूटन का तीसरा नियम (क्रिया–प्रतिक्रिया)", "रॉकेट और जेट प्रणोदन, बंदूक का पीछे धक्का, तैरना"],
  ["आर्किमिडीज़ का सिद्धांत", "जहाज़ तैरते हैं; पानी में हम हल्के लगते हैं"],
  ["पास्कल का नियम", "हाइड्रोलिक लिफ़्ट, हाइड्रोलिक ब्रेक, हाइड्रोलिक प्रेस"],
  ["बर्नौली का सिद्धांत", "हवाई जहाज़ के पंख पर उत्थापन; तूफ़ान में छतें उड़ना"],
  ["ओम का नियम (V = IR)", "स्थिर ताप पर धारा वोल्टेज के समानुपाती"]])}

<h2>5. ध्वनि और प्रकाश — पसंदीदा तथ्य</h2>
{ul(["ध्वनि को माध्यम चाहिए; यह <b>निर्वात में नहीं चल सकती</b>। <b>ठोस</b> में सबसे तेज़, फिर द्रव, फिर गैस। हवा में गति ≈ <b>343 m/s</b> (20 °C पर)।",
     "मनुष्य की श्रव्य सीमा: <b>20 Hz से 20,000 Hz</b>। इससे कम = अवश्रव्य (भूकंप, हाथी); अधिक = पराश्रव्य (चमगादड़, डॉल्फ़िन, SONAR, अल्ट्रासाउंड)।",
     "निर्वात में प्रकाश की गति ≈ <b>3 × 10⁸ m/s</b>।",
     "<b>आकाश नीला</b> — प्रकाश का प्रकीर्णन। <b>खतरे के संकेत लाल</b> — लाल रंग सबसे कम प्रकीर्णित होता है।",
     "<b>इंद्रधनुष</b> — वर्षा की बूँदों में विक्षेपण, अपवर्तन और आंतरिक परावर्तन।",
     "<b>हीरे की चमक</b> और <b>ऑप्टिकल फ़ाइबर</b> — पूर्ण आंतरिक परावर्तन।",
     "अवतल दर्पण: शेविंग दर्पण, दंत चिकित्सक का दर्पण, टॉर्च और हेडलाइट के परावर्तक। उत्तल दर्पण: पीछे देखने वाला दर्पण (बड़ा दृश्य क्षेत्र)।",
     "<b>निकट दृष्टि दोष (मायोपिया)</b> → अवतल लेंस। <b>दूर दृष्टि दोष (हाइपरमेट्रोपिया)</b> → उत्तल लेंस।"])}

<h2>6. ताप</h2>
{ul(["<b>F = 9C/5 + 32</b> और <b>K = C + 273</b> (सटीक 273.15)।",
     "<b>−40°</b> पर सेल्सियस और फ़ारेनहाइट बराबर होते हैं।",
     "सामान्य शरीर ताप ≈ 37 °C = 98.6 °F। परम शून्य = 0 K = −273.15 °C।"])}
{box("ex","उदाहरण","100 °F को सेल्सियस में बदलिए: C = (F − 32) × 5/9 = 68 × 5/9 ≈ <b>37.8 °C</b>।")}

<h2>7. अभ्यास प्रश्न</h2>
{practice([
 "शक्ति की SI इकाई क्या है?",
 "दूध की शुद्धता किस उपकरण से मापी जाती है?",
 "प्रकाश वर्ष किसकी इकाई है?",
 "हाइड्रोलिक ब्रेक किस नियम पर काम करता है?",
 "किस ताप पर सेल्सियस और फ़ारेनहाइट के पाठ बराबर होते हैं?",
 "निकट दृष्टि दोष किस लेंस से ठीक होता है?",
 "बस अचानक रुकने पर यात्री आगे क्यों गिरते हैं?"],
 "उत्तर:", ["वाट", "लैक्टोमीटर", "दूरी", "पास्कल का नियम", "−40°", "अवतल लेंस", "गति का जड़त्व (न्यूटन का पहला नियम)"])}
"""

CHAPTER = {
  "slug": "physics-units-laws", "subject": "gk",
  "title": {"en": "Physics: Units, Instruments & Laws — Tricky Notes", "hi": "भौतिकी: इकाइयाँ, उपकरण और नियम — ट्रिकी नोट्स"},
  "sub": {"en": "SI units, tricky units, instruments, Newton–Pascal–Bernoulli in daily life, sound, light and temperature",
          "hi": "SI इकाइयाँ, भ्रामक इकाइयाँ, उपकरण, रोज़मर्रा में न्यूटन–पास्कल–बर्नौली, ध्वनि, प्रकाश और ताप"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-physics-questions.html", "notes": "physics-units-laws-notes.html", "hub": {"section": "gk", "name": "Physics: Units, Instruments & Laws", "icon": "⚛️"},
  "caption": {"en": ["Light year & parsec = DISTANCE, not time",
                     "Lactometer → milk · Hygrometer → humidity",
                     "Hydraulic brake → Pascal's law",
                     "−40° is the same in °C and °F"],
              "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "Light year is a unit of…", "hi": "प्रकाश वर्ष किसकी इकाई है?"},
     "o": ["Time", "Distance", "Speed", "Intensity of light"], "a": 1, "e": "It is the distance light travels in one year."},
    {"q": {"en": "Which instrument measures relative humidity?", "hi": "आपेक्षिक आर्द्रता किस उपकरण से मापी जाती है?"},
     "o": ["Hydrometer", "Hygrometer", "Barometer", "Lactometer"], "a": 1, "e": "Hygrometer → humidity; hydrometer → density of liquids."},
    {"q": {"en": "At what temperature do the Celsius and Fahrenheit scales show the same reading?", "hi": "किस ताप पर सेल्सियस और फ़ारेनहाइट समान पाठ दिखाते हैं?"},
     "o": ["0°", "−40°", "40°", "−273°"], "a": 1, "e": "F = 9C/5 + 32 gives C = F at −40."}],
}
