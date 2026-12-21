# Sports, Part 2: asked and likely rows. UP-only questions (kushti, a Raebareli runner, Ekana stadium) are on the UP GK sheet.
A=[
('T20 World Cup 2026|T20 विश्व कप 2026','Won by <b>India</b> (beat New Zealand by 96 runs, Ahmedabad, 8 March 2026)|विजेता <b>भारत</b> (न्यूज़ीलैंड को 96 रन से हराया, अहमदाबाद, 8 मार्च 2026)','C 8 Jun S2 Q56'),
('ISSF World Cup 2026|ISSF विश्व कप 2026','10 m air pistol mixed team gold: <b>Palak Gulia and Mukesh Nelavalli</b>|10 मीटर एयर पिस्टल मिश्रित टीम स्वर्ण: <b>पलक गुलिया और मुकेश नेलावल्ली</b>','C 8 Jun S2 Q57'),
('World Boxing Futures Cup 2026|वर्ल्ड बॉक्सिंग फ़्यूचर्स कप 2026','Held in <b>Bangkok</b>|<b>बैंकॉक</b> में हुआ','C 9 Jun S1 Q4'),
('BCCI|BCCI','HQ <b>Mumbai</b>|मुख्यालय <b>मुंबई</b>','C 8 Jun S2 Q75'),
('BCCI Naman Awards 2026|BCCI नमन पुरस्कार 2026','Best international debut (men), 2024-25: <b>Harshit Rana</b>|सर्वश्रेष्ठ अंतरराष्ट्रीय पदार्पण (पुरुष), 2024-25: <b>हर्षित राणा</b>','C 10 Jun S1 Q103'),
('FIFA|फ़ीफ़ा','Founded <b>1904</b> (Paris); HQ Zurich|स्थापना <b>1904</b> (पेरिस); मुख्यालय ज़्यूरिख़','C 10 Jun S2 Q76'),
]
B=[
('Nehru Trophy boat race|नेहरू ट्रॉफ़ी नौका दौड़','<b>Kerala</b> (Punnamada lake, Alappuzha)|<b>केरल</b> (पुन्नमदा झील, अलप्पुझा)','23 Nov S2 Q45'),
]
C1=[
('Basketball|बास्केटबॉल','“Invented” by <b>Dr James Naismith</b> (1891)|<b>डॉ. जेम्स नाइस्मिथ</b> ने "आविष्कार" किया (1891)','*'),
('Asian Games 2018|एशियाई खेल 2018','China topped the table with <b>132</b> golds · the 2022 Games went to <b>China</b> (Hangzhou; held in 2023)|चीन <b>132</b> स्वर्ण के साथ शीर्ष पर · 2022 के खेल <b>चीन</b> को (हांगझोउ; 2023 में हुए)','*'),
('Carrom World Cup 2018|कैरम विश्व कप 2018','Women’s team title: <b>India</b> (held in South Korea)|महिला टीम ख़िताब: <b>भारत</b> (दक्षिण कोरिया में)','*'),
('First T20I century by an Indian woman|T20I में पहला शतक (भारतीय महिला)','<b>Harmanpreet Kaur</b>, 103 runs (2018)|<b>हरमनप्रीत कौर</b>, 103 रन (2018)','*'),
]
C3=[
('Asian Games 2026|एशियाई खेल 2026','Aichi-Nagoya, Japan: India <b>4th, 85 medals</b> (21 gold, 27 silver, 37 bronze)|आइची-नागोया, जापान: भारत <b>चौथा, 85 पदक</b> (21 स्वर्ण, 27 रजत, 37 कांस्य)','*'),
('Commonwealth Games 2026|राष्ट्रमंडल खेल 2026','Glasgow: India <b>4th, 39 medals</b>, 13 gold; next Games <b>Ahmedabad 2030</b>|ग्लासगो: भारत <b>चौथा, 39 पदक</b>, 13 स्वर्ण; अगले खेल <b>अहमदाबाद 2030</b>','*'),
('FIFA World Cup 2026|फ़ीफ़ा विश्व कप 2026','<b>Spain</b> beat Argentina 1-0 (extra time), 19 July 2026|<b>स्पेन</b> ने अर्जेंटीना को 1-0 से हराया (अतिरिक्त समय), 19 जुलाई 2026','*'),
('Hockey World Cup 2026 (men)|हॉकी विश्व कप 2026 (पुरुष)','<b>Germany</b> beat Spain 1-0; India 8th|<b>जर्मनी</b> ने स्पेन को 1-0 से हराया; भारत 8वें स्थान पर','*'),
('Women’s T20 World Cup 2026|महिला T20 विश्व कप 2026','<b>Australia</b> beat England at Lord’s (5 July 2026), 7th title|<b>ऑस्ट्रेलिया</b> ने लॉर्ड्स में इंग्लैंड को हराया (5 जुलाई 2026), 7वाँ ख़िताब','*'),
]
TRICK=('Trick: count the players with “5-6-7, then 11”|ट्रिक: खिलाड़ी गिनें "5-6-7, फिर 11"','Basketball <b>5</b> · volleyball <b>6</b> · kabaddi, netball, handball, water polo <b>7</b> · kho-kho <b>9</b> · cricket, football, hockey <b>11</b> · rugby union <b>15</b>. Polo is the odd one out with <b>4</b>.|बास्केटबॉल <b>5</b> · वॉलीबॉल <b>6</b> · कबड्डी, नेटबॉल, हैंडबॉल, वाटर पोलो <b>7</b> · खो-खो <b>9</b> · क्रिकेट, फ़ुटबॉल, हॉकी <b>11</b> · रग्बी यूनियन <b>15</b>। पोलो अलग है: <b>4</b>।')
TRAP=('Where people go wrong|यहाँ ग़लती होती है','FIFA was founded in <b>Paris</b>; its HQ is <b>Zurich</b>. · Davis Cup is <b>tennis</b>; Thomas Cup is <b>badminton</b>. · Wimbledon is on <b>grass</b>; the French Open on <b>clay</b>. · India’s first Olympic medals came in <b>1900</b> (Pritchard), the first hockey gold in <b>1928</b>. · The 2022 Asian Games were held in <b>2023</b>. · Durand Cup (1888) is football, Beighton Cup (1895) is hockey.|फ़ीफ़ा की स्थापना <b>पेरिस</b> में, मुख्यालय <b>ज़्यूरिख़</b> में। · डेविस कप <b>टेनिस</b> का, थॉमस कप <b>बैडमिंटन</b> का। · विंबलडन <b>घास</b> पर, फ़्रेंच ओपन <b>क्ले</b> पर। · भारत के पहले ओलंपिक पदक <b>1900</b> में (प्रिचर्ड), पहला हॉकी स्वर्ण <b>1928</b> में। · 2022 के एशियाई खेल <b>2023</b> में हुए। · डूरंड कप (1888) फ़ुटबॉल का, बेटन कप (1895) हॉकी का।')
