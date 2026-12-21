from lib import *

EN = f"""
{box("key","Where it comes in CGL","Computer Knowledge is a qualifying module in CGL Tier 2 and also appears in GK of other SSC exams. Fundamentals (history, generations, hardware, memory units, number systems) give the easiest marks.")}

<h2>1. History in one table</h2>
{table(["Name / machine", "Remember it as"], [
  ["Abacus", "Earliest calculating device"],
  ["Charles Babbage", "<b>Father of the computer</b> — designed the Difference Engine and the Analytical Engine"],
  ["Ada Lovelace", "<b>First computer programmer</b> (wrote programs for the Analytical Engine)"],
  ["ENIAC (1946)", "First general-purpose <b>electronic digital</b> computer — used vacuum tubes"],
  ["Intel 4004 (1971)", "First commercial microprocessor"],
  ["PARAM 8000 (1991)", "India's first supercomputer, built by <b>C-DAC</b>"]])}

<h2>2. Five generations</h2>
{table(["Generation", "Period", "Main technology"], [
  ["1st", "1940–1956", "<b>Vacuum tubes</b>; machine language; huge, hot, costly (ENIAC, UNIVAC)"],
  ["2nd", "1956–1963", "<b>Transistors</b>; assembly language; smaller and faster"],
  ["3rd", "1964–1971", "<b>Integrated Circuits (ICs)</b>; keyboards, monitors and operating systems"],
  ["4th", "1971–present", "<b>Microprocessors</b> (VLSI); personal computers"],
  ["5th", "Present and beyond", "<b>Artificial Intelligence</b> (ULSI); natural-language processing"]])}
{box("trick","Memory hook — 'V T I M A'","<b>V</b>acuum tube → <b>T</b>ransistor → <b>I</b>C → <b>M</b>icroprocessor → <b>A</b>I. 'Very Tired Indians Make Apps.'")}

<h2>3. Parts of a computer</h2>
{ul(["<b>CPU</b> (the 'brain') = <b>ALU</b> (Arithmetic Logic Unit — calculations and comparisons) + <b>CU</b> (Control Unit — directs all operations) + <b>registers</b> (tiny, fastest storage).",
     "<b>Input devices</b>: keyboard, mouse, scanner, joystick, light pen, microphone, barcode reader, <b>MICR</b> (cheques in banks), <b>OCR</b> (reads printed text), <b>OMR</b> (reads marked answer sheets).",
     "<b>Output devices</b>: monitor (VDU), printer, plotter (large drawings), speaker, projector.",
     "A <b>touch screen</b> works as both input and output."])}

<h2>4. Memory</h2>
{table(["Type", "Key facts"], [
  ["Registers", "Inside the CPU — the <b>fastest</b> memory"],
  ["Cache", "Between CPU and RAM; made of <b>SRAM</b>; stores frequently used data"],
  ["RAM", "Main memory; <b>volatile</b> (data lost when power goes off). DRAM must be refreshed; SRAM need not be"],
  ["ROM", "<b>Non-volatile</b>; holds start-up instructions (BIOS). PROM (write once), EPROM (erased by <b>UV light</b>), EEPROM (erased <b>electrically</b>)"],
  ["Secondary", "Hard disk, SSD, pen drive, CD/DVD — permanent, slower, larger"]])}
{box("trick","Speed order","Registers &gt; Cache &gt; RAM &gt; Secondary storage. Cost per byte falls in the same order; capacity rises.")}

<h2>5. Memory units</h2>
{table(["Unit", "Equals"], [
  ["1 Nibble", "4 bits"], ["1 Byte", "8 bits"], ["1 KB (Kilobyte)", "1024 bytes"], ["1 MB (Megabyte)", "1024 KB"],
  ["1 GB (Gigabyte)", "1024 MB"], ["1 TB (Terabyte)", "1024 GB"], ["1 PB (Petabyte)", "1024 TB"],
  ["Then", "EB (Exa) → ZB (Zetta) → YB (Yotta)"]])}
{box("trick","Order hook","<b>K M G T P E Z Y</b> — 'King Mohan Gives Tea; Prince Eats Zero Yoghurt.'")}

<h2>6. Number systems</h2>
{table(["System", "Base", "Digits"], [
  ["Binary", "2", "0, 1"], ["Octal", "8", "0–7"], ["Decimal", "10", "0–9"], ["Hexadecimal", "16", "0–9 and A–F (A = 10 … F = 15)"]])}
{ul(["Decimal → binary: keep dividing by 2 and read the remainders from bottom to top.",
     "Binary → decimal: add place values 1, 2, 4, 8, 16 … for every 1.",
     "1 octal digit = 3 binary bits; 1 hex digit = 4 binary bits."])}
{box("ex","Conversions","(25)₁₀ = 16 + 8 + 1 → <b>(11001)₂</b> · (1011)₂ = 8 + 2 + 1 = <b>11</b> · (2F)₁₆ = 2 × 16 + 15 = <b>47</b> · (17)₈ = 8 + 7 = <b>15</b>")}

<h2>7. Software and languages</h2>
{ul(["<b>System software</b>: operating system, device drivers, utilities. <b>Application software</b>: MS Word, browsers, Tally, games.",
     "<b>Compiler</b> translates the whole program at once; <b>interpreter</b> translates line by line; <b>assembler</b> converts assembly language to machine code.",
     "Low-level languages: machine language (0s and 1s), assembly (mnemonics like ADD, MOV). High-level: C, C++, Java, Python."])}

<h2>8. Expansions asked again and again</h2>
{table(["Short", "Full form", "Short", "Full form"], [
  ["ALU", "Arithmetic Logic Unit", "BIOS", "Basic Input Output System"],
  ["MICR", "Magnetic Ink Character Recognition", "OCR", "Optical Character Recognition"],
  ["OMR", "Optical Mark Recognition", "USB", "Universal Serial Bus"],
  ["VDU", "Visual Display Unit", "CD-ROM", "Compact Disc Read-Only Memory"],
  ["DVD", "Digital Versatile Disc", "GUI", "Graphical User Interface"]])}

<h2>Practice questions</h2>
{practice([
 "Who is known as the father of the computer?",
 "How many bits make a nibble?",
 "What is the binary form of 13?",
 "Which device is used to read answer sheets in competitive exams?",
 "Which memory loses its data when power is switched off?",
 "Which translator converts the whole program at once?",
 "What is (1A)₁₆ in decimal?"],
 "Answers:", ["Charles Babbage", "4", "1101", "OMR", "RAM", "Compiler", "26"])}
"""

HI = f"""
{box("key","CGL में कहाँ आता है","कंप्यूटर ज्ञान CGL Tier 2 में क्वालिफ़ाइंग मॉड्यूल है और दूसरी SSC परीक्षाओं के GK में भी आता है। मूल बातें (इतिहास, पीढ़ियाँ, हार्डवेयर, मेमोरी इकाइयाँ, संख्या पद्धतियाँ) सबसे आसान अंक देती हैं।")}

<h2>1. इतिहास एक तालिका में</h2>
{table(["नाम / मशीन", "ऐसे याद रखें"], [
  ["अबेकस", "सबसे पुराना गणना यंत्र"],
  ["चार्ल्स बैबेज", "<b>कंप्यूटर के जनक</b> — डिफ़रेंस इंजन और एनालिटिकल इंजन की रूपरेखा बनाई"],
  ["एडा लवलेस", "<b>पहली कंप्यूटर प्रोग्रामर</b> (एनालिटिकल इंजन के लिए प्रोग्राम लिखे)"],
  ["ENIAC (1946)", "पहला सामान्य-उद्देश्य <b>इलेक्ट्रॉनिक डिजिटल</b> कंप्यूटर — वैक्यूम ट्यूब से बना"],
  ["Intel 4004 (1971)", "पहला व्यावसायिक माइक्रोप्रोसेसर"],
  ["PARAM 8000 (1991)", "भारत का पहला सुपरकंप्यूटर, <b>C-DAC</b> द्वारा निर्मित"]])}

<h2>2. पाँच पीढ़ियाँ</h2>
{table(["पीढ़ी", "अवधि", "मुख्य तकनीक"], [
  ["पहली", "1940–1956", "<b>वैक्यूम ट्यूब</b>; मशीन भाषा; बहुत बड़े, गर्म, महँगे (ENIAC, UNIVAC)"],
  ["दूसरी", "1956–1963", "<b>ट्रांज़िस्टर</b>; असेंबली भाषा; छोटे और तेज़"],
  ["तीसरी", "1964–1971", "<b>इंटीग्रेटेड सर्किट (IC)</b>; कीबोर्ड, मॉनिटर और ऑपरेटिंग सिस्टम"],
  ["चौथी", "1971–वर्तमान", "<b>माइक्रोप्रोसेसर</b> (VLSI); पर्सनल कंप्यूटर"],
  ["पाँचवीं", "वर्तमान और आगे", "<b>कृत्रिम बुद्धिमत्ता (AI)</b> (ULSI); प्राकृतिक भाषा प्रसंस्करण"]])}
{box("trick","याद रखने की ट्रिक — 'V T I M A'","<b>V</b>acuum tube → <b>T</b>ransistor → <b>I</b>C → <b>M</b>icroprocessor → <b>A</b>I। 'Very Tired Indians Make Apps.'")}

<h2>3. कंप्यूटर के भाग</h2>
{ul(["<b>CPU</b> ('मस्तिष्क') = <b>ALU</b> (अंकगणितीय तर्क इकाई — गणना और तुलना) + <b>CU</b> (नियंत्रण इकाई — सभी कार्यों का संचालन) + <b>रजिस्टर</b> (छोटी, सबसे तेज़ मेमोरी)।",
     "<b>इनपुट डिवाइस</b>: कीबोर्ड, माउस, स्कैनर, जॉयस्टिक, लाइट पेन, माइक्रोफ़ोन, बारकोड रीडर, <b>MICR</b> (बैंक के चेक), <b>OCR</b> (छपा पाठ पढ़ता है), <b>OMR</b> (चिह्नित उत्तर-पत्रक पढ़ता है)।",
     "<b>आउटपुट डिवाइस</b>: मॉनिटर (VDU), प्रिंटर, प्लॉटर (बड़े चित्र), स्पीकर, प्रोजेक्टर।",
     "<b>टच स्क्रीन</b> इनपुट और आउटपुट दोनों का काम करती है।"])}

<h2>4. मेमोरी</h2>
{table(["प्रकार", "मुख्य तथ्य"], [
  ["रजिस्टर", "CPU के अंदर — <b>सबसे तेज़</b> मेमोरी"],
  ["कैश", "CPU और RAM के बीच; <b>SRAM</b> से बनी; बार-बार उपयोग होने वाला डेटा रखती है"],
  ["RAM", "मुख्य मेमोरी; <b>अस्थायी (volatile)</b> — बिजली जाते ही डेटा मिट जाता है। DRAM को रिफ़्रेश करना पड़ता है, SRAM को नहीं"],
  ["ROM", "<b>स्थायी (non-volatile)</b>; स्टार्ट-अप निर्देश (BIOS) रखती है। PROM (एक बार लिखें), EPROM (<b>UV प्रकाश</b> से मिटती है), EEPROM (<b>विद्युत</b> से मिटती है)"],
  ["द्वितीयक", "हार्ड डिस्क, SSD, पेन ड्राइव, CD/DVD — स्थायी, धीमी, अधिक क्षमता"]])}
{box("trick","गति का क्रम","रजिस्टर &gt; कैश &gt; RAM &gt; द्वितीयक मेमोरी। प्रति बाइट लागत इसी क्रम में घटती है; क्षमता बढ़ती है।")}

<h2>5. मेमोरी इकाइयाँ</h2>
{table(["इकाई", "बराबर"], [
  ["1 निबल", "4 बिट"], ["1 बाइट", "8 बिट"], ["1 KB (किलोबाइट)", "1024 बाइट"], ["1 MB (मेगाबाइट)", "1024 KB"],
  ["1 GB (गीगाबाइट)", "1024 MB"], ["1 TB (टेराबाइट)", "1024 GB"], ["1 PB (पेटाबाइट)", "1024 TB"],
  ["इसके बाद", "EB (एक्सा) → ZB (ज़ेटा) → YB (योटा)"]])}
{box("trick","क्रम याद रखें","<b>K M G T P E Z Y</b> — 'King Mohan Gives Tea; Prince Eats Zero Yoghurt.'")}

<h2>6. संख्या पद्धतियाँ</h2>
{table(["पद्धति", "आधार", "अंक"], [
  ["बाइनरी (द्विआधारी)", "2", "0, 1"], ["ऑक्टल", "8", "0–7"], ["डेसिमल (दशमलव)", "10", "0–9"], ["हेक्साडेसिमल", "16", "0–9 और A–F (A = 10 … F = 15)"]])}
{ul(["दशमलव → बाइनरी: 2 से भाग देते रहिए और शेषफल नीचे से ऊपर पढ़िए।",
     "बाइनरी → दशमलव: हर 1 के लिए स्थानीय मान 1, 2, 4, 8, 16 … जोड़िए।",
     "1 ऑक्टल अंक = 3 बाइनरी बिट; 1 हेक्स अंक = 4 बाइनरी बिट।"])}
{box("ex","रूपांतरण","(25)₁₀ = 16 + 8 + 1 → <b>(11001)₂</b> · (1011)₂ = 8 + 2 + 1 = <b>11</b> · (2F)₁₆ = 2 × 16 + 15 = <b>47</b> · (17)₈ = 8 + 7 = <b>15</b>")}

<h2>7. सॉफ़्टवेयर और भाषाएँ</h2>
{ul(["<b>सिस्टम सॉफ़्टवेयर</b>: ऑपरेटिंग सिस्टम, डिवाइस ड्राइवर, यूटिलिटी। <b>एप्लिकेशन सॉफ़्टवेयर</b>: MS Word, ब्राउज़र, Tally, गेम।",
     "<b>कंपाइलर</b> पूरा प्रोग्राम एक साथ अनुवाद करता है; <b>इंटरप्रेटर</b> पंक्ति-दर-पंक्ति; <b>असेंबलर</b> असेंबली भाषा को मशीन कोड में बदलता है।",
     "निम्न-स्तरीय भाषाएँ: मशीन भाषा (0 और 1), असेंबली (ADD, MOV जैसे संक्षिप्त शब्द)। उच्च-स्तरीय: C, C++, Java, Python।"])}

<h2>8. बार-बार पूछे जाने वाले पूर्ण रूप</h2>
{table(["संक्षिप्त", "पूर्ण रूप", "संक्षिप्त", "पूर्ण रूप"], [
  ["ALU", "Arithmetic Logic Unit", "BIOS", "Basic Input Output System"],
  ["MICR", "Magnetic Ink Character Recognition", "OCR", "Optical Character Recognition"],
  ["OMR", "Optical Mark Recognition", "USB", "Universal Serial Bus"],
  ["VDU", "Visual Display Unit", "CD-ROM", "Compact Disc Read-Only Memory"],
  ["DVD", "Digital Versatile Disc", "GUI", "Graphical User Interface"]])}

<h2>अभ्यास प्रश्न</h2>
{practice([
 "कंप्यूटर के जनक किसे कहा जाता है?",
 "एक निबल में कितने बिट होते हैं?",
 "13 का बाइनरी रूप क्या है?",
 "प्रतियोगी परीक्षाओं की उत्तर-पुस्तिकाएँ पढ़ने के लिए कौन-सा डिवाइस प्रयोग होता है?",
 "बिजली बंद होने पर कौन-सी मेमोरी अपना डेटा खो देती है?",
 "कौन-सा अनुवादक पूरा प्रोग्राम एक साथ बदलता है?",
 "(1A)₁₆ का दशमलव मान क्या है?"],
 "उत्तर:", ["चार्ल्स बैबेज", "4", "1101", "OMR", "RAM", "कंपाइलर", "26"])}
"""

CHAPTER = {
  "dense": ("hi",),
  "slug": "computer-fundamentals", "subject": "computer",
  "title": {"en": "Computer Fundamentals — Tricky Notes", "hi": "कंप्यूटर की मूल बातें — ट्रिकी नोट्स"},
  "sub": {"en": "History, five generations, CPU and devices, memory and units, number systems, software and expansions",
          "hi": "इतिहास, पाँच पीढ़ियाँ, CPU और डिवाइस, मेमोरी और इकाइयाँ, संख्या पद्धतियाँ, सॉफ़्टवेयर और पूर्ण रूप"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-computer-fundamentals-questions.html", "notes": "computer-fundamentals-notes.html", "hub": None,  # TSSC-PDFNOTES-V1: Computer on the hub = the 23-chapter notes only
  "caption": {"en": ["Generations: Vacuum tube → Transistor → IC → Microprocessor → AI",
                     "RAM = volatile · ROM = non-volatile",
                     "1 nibble = 4 bits · 1 byte = 8 bits",
                     "Registers > Cache > RAM > Hard disk (speed)"],
              "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "Which technology was used in third-generation computers?", "hi": "तीसरी पीढ़ी के कंप्यूटरों में कौन-सी तकनीक प्रयोग हुई?"},
     "o": ["Vacuum tubes", "Transistors", "Integrated circuits", "Microprocessors"], "a": 2, "e": "3rd generation (1964–71) used integrated circuits."},
    {"q": {"en": "What is the binary form of 25?", "hi": "25 का बाइनरी रूप क्या है?"},
     "o": ["11001", "10101", "11010", "10011"], "a": 0, "e": "25 = 16 + 8 + 1 → 11001."},
    {"q": {"en": "Which ROM can be erased using ultraviolet light?", "hi": "कौन-सी ROM पराबैंगनी (UV) प्रकाश से मिटाई जा सकती है?"},
     "o": ["PROM", "EPROM", "EEPROM", "Mask ROM"], "a": 1, "e": "EPROM is erased by UV light; EEPROM electrically."}],
}
